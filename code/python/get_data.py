"""Download the book's datasets (published as R files) and save them as CSV."""
from pathlib import Path
import urllib.request
import pyreadr

BASE = "https://raw.githubusercontent.com/OI-Biostat/oi_biostat_data/master/data"
NAMES = ["dds.discr", "famuss", "nhanes.samp.adult.500", "prevend.samp", "wdi.2011"]

out = Path(__file__).resolve().parent.parent / "data"
out.mkdir(exist_ok=True)
for name in NAMES:
    rda = out / f"{name}.rda"
    urllib.request.urlretrieve(f"{BASE}/{name}.rda", rda)
    frame = pyreadr.read_r(rda)[name]
    frame.to_csv(out / f"{name}.csv", index=False)
    rda.unlink()
    print(f"{name}: {len(frame)} rows")
