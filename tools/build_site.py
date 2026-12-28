"""Build the website in _site: the web edition, plus the labs as runnable notebooks under /run."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"
WORK = ROOT / "_browser"

for folder in (SITE, WORK):
    shutil.rmtree(folder, ignore_errors=True)
shutil.copytree(ROOT / "web", SITE)
(WORK / "labs").mkdir(parents=True)

for path in sorted((ROOT / "labs").glob("*.ipynb")):
    notebook = json.loads(path.read_text(encoding="utf-8"))
    # the browser's Python has every library except rdata, so install it first
    install = {"cell_type": "code", "id": "install", "execution_count": None, "metadata": {}, "outputs": [],
               "source": "# this first run downloads Python and its libraries, so it can take a minute\n%pip install -q rdata"}
    first_code = next(i for i, cell in enumerate(notebook["cells"]) if cell["cell_type"] == "code")
    notebook["cells"].insert(first_code, install)
    # the browser version shows stray commas unless saved output is stored as single strings
    for cell in notebook["cells"]:
        for output in cell.get("outputs", []):
            for values, key in [(output, "text"), *((output.get("data", {}), kind) for kind in output.get("data", {}))]:
                if isinstance(values.get(key), list):
                    values[key] = "".join(values[key])
    (WORK / "labs" / path.name).write_text(json.dumps(notebook), encoding="utf-8")

shutil.copy(ROOT / "labs" / "labkit.py", WORK / "labs")
shutil.copytree(ROOT / "labs" / "images", WORK / "labs" / "images")

subprocess.run(
    [sys.executable, "-m", "jupyter", "lite", "build", "--contents", "labs", "--output-dir", str(SITE / "run"), *sys.argv[1:]],
    cwd=WORK, check=True,
)
shutil.rmtree(WORK)
