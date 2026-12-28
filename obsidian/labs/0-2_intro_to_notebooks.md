# Introduction to Jupyter Notebooks

[← Introduction to Python](0-1_intro_to_python.md) · [All labs](labs.md) · [Lab notes →](1-0_lab_notes.md)

*Getting started*

> [!example]- Setup code
> Run this first. `labkit.py` comes with the notebooks.
>
> ```python
> import matplotlib.pyplot as plt
> import numpy as np
> import pandas as pd
> from scipy import stats
>
> from labkit import book_rng, load_data, plot_style
>
> plot_style()
> ```

This replaces the original "Intro to R Markdown" tutorial. A notebook combines text, code, and the output of the code in one file.

### Cells

A notebook is a list of **cells**. A cell contains either code or Markdown text.

- **Shift + Enter** runs a cell and moves to the next one.
- **Esc** leaves the text of a cell. Then **A** adds a cell above, **B** adds one below, **M** turns the cell into text, and **Y** turns it into code.

**1.** Add a text cell below this one and write a sentence about why you want to learn statistics with Python.

### Writing text

Text cells use Markdown, the same as Obsidian: `*italic*`, `**bold**`, `- ` for a list, and `$\mu = 0$` for a formula.

**2.** Add a text cell with a short bulleted list, and include the formula $\overline{x} \pm 1.96 \times \text{SE}$.

### Running code

**3.** The first cell of every lab loads the libraries and the helper file `labkit.py`. Run it before anything else. Then load a dataset:

```python
frog = load_data("frog")
frog["egg_size"].mean()
```

Output:

```text
np.float64(2.1142159822998248)
```

`load_data()` downloads the dataset the first time and keeps a copy in the `data` folder. Dots in the original names become underscores, so R's `egg.size` is `egg_size`.

**4.** Make a histogram and calculate the median:

```python
plt.hist(frog["egg_size"], bins=10)
plt.xlabel("Egg size (mm)")
plt.show()

frog["egg_size"].median()
```

![Egg size (mm)](images/lab-0-2-2.webp)

Output:

```text
np.float64(2.0892961308540396)
```

### Loading your own data

**5.** Create a small dataset, save it, and load it again. For an Excel file, use `pd.read_excel()`.

```python
sample_data = pd.DataFrame([[1, 2, 3], [4, 5, 6], [7, 8, 9]], columns=["a", "b", "c"])
sample_data.to_csv("sample_data.csv", index=False)

pd.read_csv("sample_data.csv")
```

Output:

```text
   a  b  c
0  1  2  3
1  4  5  6
2  7  8  9
```

```python
sample_data.boxplot(grid=False)
plt.show()
```

![output of the code above](images/lab-0-2-3.webp)

### Order matters

**6.** A notebook remembers everything you have run, in the order you ran it, even if you later delete the cell. This causes the most common notebook error: code that works now but fails tomorrow.

Before you trust a result, choose **Kernel > Restart Kernel and Run All Cells**. That runs the notebook from top to bottom with nothing left over.

### Notebook or script?

Use a notebook to explore data and to combine results with explanation. Use a `.py` file for code that you want to reuse or test. `labkit.py` is an example: each lab imports functions from it.

### Random numbers in the labs

Many answers quote simulated results. `book_rng(seed)` draws the same random numbers as the original R code, so your output can match the written answers. In your own work, use NumPy's generator, `np.random.default_rng(seed)`. The methods in the labs have the same names there.

```python
print(book_rng(2018).choice([0, 1], size=10))
print(np.random.default_rng(2018).choice([0, 1], size=10))
```

Output:

```text
[0 0 0 1 0 1 0 0 0 0]
[0 0 0 0 0 1 0 1 0 0]
```

---

[← Introduction to Python](0-1_intro_to_python.md) · [All labs](labs.md) · [Lab notes →](1-0_lab_notes.md)
