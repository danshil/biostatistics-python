# Introduction to Python

[All labs](labs.md) · [Introduction to Jupyter Notebooks →](0-2_intro_to_notebooks.md)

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

This replaces the original "Intro to R" tutorial. Run each cell with **Shift + Enter**. You already know programming, so the notes point out where Python differs from TypeScript.

### Setting up

You need Python 3.11 or later. In the folder that contains these notebooks, run:

```text
python -m venv .venv
source .venv/bin/activate        # in PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter lab
```

VS Code also opens these notebooks directly if you install its Python and Jupyter extensions. On a computer where you can't install anything, use [Google Colab](https://colab.research.google.com): upload a notebook together with `labkit.py`, then run `!pip install rdata` first.

### Python as a calculator

**1.** Powers use `**`. In Python, `^` means something else (bitwise exclusive or), so `6^3` gives a wrong answer without an error.

```python
print(8 + 3)
print(np.log(2))  # natural logarithm
print((121 / 3) * 6**3 / np.pi)
```

Output:

```text
11
0.6931471805599453
2773.1157284331844
```

**2.** A name on the left of `=` stores a value. There is no `const` or `let`. A notebook displays the value of the last line in a cell, so `print()` is only needed for earlier lines.

```python
x = 8 + 3
y = np.log(2)
z = x * y
z
```

Output:

```text
np.float64(7.6246189861593985)
```

**3.** Python is case-sensitive, so `x` and `X` are different names. Assigning to an existing name replaces its value.

```python
x = 21
x
```

Output:

```text
21
```

### Arrays

**4.** A plain Python list does not do arithmetic: `2 * [1, 2]` gives `[1, 2, 1, 2]`. A NumPy **array** does arithmetic on every element at once.

```python
a = np.array([4.1, 6.7, 8.2, 1.8])
b = 2 * a
b
```

Output:

```text
array([ 8.2, 13.4, 16.4,  3.6])
```

**5.** Calculate the mean and standard deviation of `a`. NumPy divides by $n$ by default, while the book's sample standard deviation divides by $n - 1$. Pass `ddof=1` to get the book's version.

```python
print(a.mean())
print(a.std())  # divides by n
print(a.std(ddof=1))  # divides by n - 1, as in the book
```

Output:

```text
5.2
2.450510150968569
2.829605390627228
```

**6.** Positions count from 0, as in TypeScript. A range `start:end` leaves out the end, like `slice(start, end)`. Negative positions count back from the end.

```python
print(a[0], a[-1])
print(a[1:3])
print(a[a > 4])  # keep the elements where the condition is true
```

Output:

```text
4.1 1.8
[6.7 8.2]
[4.1 6.7 8.2]
```

### Tables

**7.** A pandas **DataFrame** is a table with named columns. One column is a **Series**. Unlike NumPy, pandas already divides by $n - 1$ in `.std()`.

```python
patients = pd.DataFrame({"age": [34, 71, 58], "temp": [38.2, 36.9, 39.1], "admitted": [False, True, True]})
print(patients["temp"].std())
patients
```

Output:

```text
1.1060440015358055
```

Output:

```text
   age  temp  admitted
0   34  38.2     False
1   71  36.9      True
2   58  39.1      True
```

```python
patients[patients["temp"] > 38]
```

Output:

```text
   age  temp  admitted
0   34  38.2     False
2   58  39.1      True
```

### Plots

**8.** Plot `a` against `b`:

```python
plt.scatter(a, b)
plt.xlabel("a")
plt.ylabel("b")
plt.show()
```

![a](images/lab-0-1-1.webp)

### Loops, conditions, and functions

**9.** Indentation marks a block, instead of curly braces. `and`, `or`, and `not` replace `&&`, `||`, and `!`.

```python
def describe_temperature(temp):
    if temp >= 38:
        return "fever"
    else:
        return "no fever"

for temp in patients["temp"]:
    print(f"{temp} °C: {describe_temperature(temp)}")
```

Output:

```text
38.2 °C: fever
36.9 °C: no fever
39.1 °C: fever
```

### Finding help

**10.** In a notebook, put `?` after a name to see its documentation, for example `np.mean?`. The online documentation for [pandas](https://pandas.pydata.org/docs/), [NumPy](https://numpy.org/doc/stable/), [SciPy](https://docs.scipy.org/doc/scipy/), and [statsmodels](https://www.statsmodels.org/stable/) has more examples.

### Three habits from TypeScript to unlearn

- Compare with `==`. There is no `===`, and Python does not convert types when comparing: `1 == "1"` is `False`.
- `patients["age"]` is a column, not a value. Conditions on a column produce one `True` or `False` per row, and are combined with `&` and `|`, each condition in parentheses.
- Numbers divide as you would expect: `7 / 2` is `3.5`. Use `7 // 2` for whole-number division.

---

[All labs](labs.md) · [Introduction to Jupyter Notebooks →](0-2_intro_to_notebooks.md)
