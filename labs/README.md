# OpenIntro Biostatistics labs in Python

The 33 labs that accompany *Introductory Statistics for the Life and Biomedical Sciences*, converted from R to Jupyter notebooks, with lab notes and two introductions.

## Setup

You need Python 3.11 or later.

```bash
python3 -m venv .venv
source .venv/bin/activate      # in PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter lab
```

Start with `0-1_intro_to_python.ipynb`. Keep all the files in one folder, because every notebook imports `labkit.py`.

## Files

| File | Contents |
| --- | --- |
| `1-2_dds.ipynb` | Chapter 1, Lab 2: questions, starter code, and empty cells for your work |
| `1-2_dds_solutions.ipynb` | The same lab with written answers, code, and output |
| `1-0_lab_notes.ipynb` | A short reference for the Python used in the Chapter 1 labs |
| `labkit.py` | Loads the datasets and provides a few helper functions |

In the starter code, `...` marks a part for you to fill in. Those cells give an error until you do.

## Differences from the R version

- **Datasets** are downloaded the first time you use them, then kept in `data/`. Dots in column names become underscores: `egg.size` is `egg_size`.
- **Random numbers.** `book_rng(seed)` reproduces R's random numbers, so simulated results match the written answers. In your own work, use `np.random.default_rng(seed)`.
- **Two labs give slightly different simulated results** because the R versions relied on extra R packages: 3-4 (pairs of random variables) and 5-4 (multiple testing). Their written answers are updated to match.
- **Positions count from 0**, and answers that mention positions are updated.
- **Lab notes** are rewritten for Python rather than translated line by line.

## Credit

Adapted from the [OpenIntro Biostatistics labs](https://github.com/OI-Biostat/oi_biostat_labs) by Julie Vu and David Harrington. Licensed under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), like the book. The datasets are downloaded from the authors and are not included.
