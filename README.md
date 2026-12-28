# Biostatistics in Python

Python labs and a web edition of the free textbook *Introductory Statistics for the Life and Biomedical Sciences* by Julie Vu and David Harrington. The original labs use R. I converted them because I am learning Python.

**[Open the website](https://danshil.github.io/biostatistics-python/)**. The labs run in your browser, with nothing to install.

> [!WARNING]
> **No guarantees.** This is an unofficial personal project, converted with the help of AI. It may contain errors and comes with no warranty of accuracy, quality or fitness for any purpose. Check anything important against the [original book](https://www.openintro.org/book/biostat). It is for learning statistics, not for clinical decisions.

## What's here

| Folder | Contents |
| --- | --- |
| [`labs`](labs) | 33 labs as Jupyter notebooks, each with a practice version and a solved version, plus lab notes and two introductions |
| [`code`](code) | Worked examples from the book in Python, TypeScript and Rust |
| [`web`](web) | The web edition: the whole book and the labs, with search and tap-to-open answers |
| [`obsidian`](obsidian) | The same content as Markdown notes for Obsidian |
| [`tools`](tools) | The script that builds the website |

## Run the labs

**In a browser:** open a lab on [the website](https://danshil.github.io/biostatistics-python/) and choose **Run this notebook**. The first run downloads Python and its libraries, so it can take a minute. Your changes are saved only in that browser, so download any notebook you want to keep.

**On your computer** (Python 3.11 or later):

```bash
git clone https://github.com/danshil/biostatistics-python.git
cd biostatistics-python/labs
python3 -m venv .venv
source .venv/bin/activate      # in PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter lab
```

The [labs README](labs/README.md) explains how the Python versions differ from the R originals.

## Original sources

- **Book:** Julie Vu and David Harrington, *Introductory Statistics for the Life and Biomedical Sciences*, first edition, version of August 8, 2021. [Free download](https://www.openintro.org/book/biostat), [LaTeX source](https://github.com/OI-Biostat/oi_biostat_text). It is a derivative of *OpenIntro Statistics*, 3rd edition, by David Diez, Christopher Barr and Mine Çetinkaya-Rundel.
- **Labs:** [OpenIntro Biostatistics labs](https://github.com/OI-Biostat/oi_biostat_labs), by the same authors.
- **Datasets:** not included here. The notebooks download them from the authors' [data repository](https://github.com/OI-Biostat/oi_biostat_data) and, for a few, from the `NHANES`, `openintro`, `aplore3` and `Rdatasets` repositories.

This project is not affiliated with or endorsed by the authors or OpenIntro.

## What was changed

The book was converted from LaTeX to web pages and Markdown. Answers became foldable, the index was replaced by search, and code was added. The labs were converted from R to Python, their text was edited to match, and the lab notes were rewritten.

## Licence

[CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), the licence of the original book. You may share and adapt this work if you credit the original authors, note your changes and use the same licence. The full text, including its disclaimer of warranties, is in [`LICENSE`](LICENSE).
