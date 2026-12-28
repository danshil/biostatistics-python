# Biostatistics code companion

Python, TypeScript and Rust versions of the calculations in *Introductory Statistics for the Life and Biomedical Sciences* (Vu and Harrington). File names start with the chapter number and match the code boxes in the book.

Run Python first, because `get_data.py` downloads the datasets all three languages use.

```bash
cd python && python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt && python get_data.py
python c07_multiple_regression.py

cd ../typescript && npm install          # needs Node 22.18 or later
node c07_multiple_regression.ts

cd ../rust
cargo run --example c07_multiple_regression
```

Run each command from inside its language folder. The datasets come from github.com/OI-Biostat/oi_biostat_data and are not included here.
