# Lab Notes: Introduction to Data

[← Introduction to Jupyter Notebooks](0-2_intro_to_notebooks.md) · [All labs](labs.md) · [Lab 1: Introduction to Data →](1-1_intro_to_data.md)

*Chapter 1: Introduction to data*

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

A short reference for the Python used in the Chapter 1 labs.

## Lab 1: Introduction to Data

### Looking at a dataset

```python
cdc = load_data("cdc")

print(len(cdc))  # number of rows
print(cdc.shape)  # rows and columns
print(list(cdc.columns))
cdc.head()
```

Output:

```text
20000
(20000, 9)
['genhlth', 'exerany', 'hlthplan', 'smoke100', 'height', 'weight', 'wtdesire', 'age', 'gender']
```

Output:

```text
     genhlth  exerany  hlthplan  smoke100  height  weight  wtdesire  age gender
1       good      0.0       1.0       0.0    70.0     175       175   77      m
2       good      0.0       1.0       1.0    64.0     125       115   33      f
3       good      1.0       1.0       1.0    60.0     105       105   49      f
4       good      1.0       1.0       0.0    66.0     132       124   42      f
5  very good      0.0       1.0       0.0    61.0     150       130   55      f
```

### Selecting rows and columns

Use a column name in square brackets for one variable. Use `.iloc[rows, columns]` for positions, which start at 0. A range leaves out its end.

```python
print(cdc["weight"].iloc[0])
print(cdc.iloc[0:3, 5])  # first three rows, sixth column
```

Output:

```text
175
1    175
2    125
3    105
Name: weight, dtype: int32
```

A condition keeps only the rows where it is true. Combine conditions with `&` (and) and `|` (or), and put each one in parentheses.

```python
older_smokers = cdc[(cdc["age"] > 60) & (cdc["smoke100"] == 1)]
len(older_smokers)
```

Output:

```text
2228
```

### Numerical summaries

| Summary | Code |
| :-- | :-- |
| Mean, median | `x.mean()`, `x.median()` |
| Standard deviation, variance | `x.std()`, `x.var()` |
| Quartiles, any percentile | `x.quantile(0.25)` |
| Interquartile range | `x.quantile(0.75) - x.quantile(0.25)` |
| Five-number summary with mean | `x.describe()` |
| Correlation | `x.corr(y)` |

Here `x` is a DataFrame column. A NumPy array's `.std()` divides by $n$ rather than $n - 1$, so use `.std(ddof=1)` there.

```python
cdc["weight"].describe()
```

Output:

```text
count    20000.00000
mean       169.68295
std         40.08097
min         68.00000
25%        140.00000
50%        165.00000
75%        190.00000
max        500.00000
Name: weight, dtype: float64
```

### Graphical summaries

`plt.subplots(1, 2)` makes one row of two plots. Each is drawn using its own `ax`.

```python
fig, axes = plt.subplots(1, 2, figsize=(8, 3.5))
axes[0].hist(cdc["weight"], bins=30)
axes[0].set(title="Histogram", xlabel="Weight (lb)")
axes[1].boxplot(cdc["weight"])
axes[1].set(title="Boxplot")
plt.show()
```

![Histogram](images/lab-1-0-4.webp)

### Random samples

A seed makes a random sample repeatable. `replace=False` means that no row can be chosen twice.

```python
rng = book_rng(5011)
rows = rng.choice(len(cdc), size=5, replace=False)
cdc.iloc[rows]
```

Output:

```text
         genhlth  exerany  hlthplan  smoke100  height  weight  wtdesire  age gender
3495        fair      1.0       1.0       1.0    65.0     204       155   21      f
19011  very good      0.0       1.0       0.0    60.0     143       130   61      f
17088  very good      1.0       1.0       0.0    62.0     125       118   38      f
17454  very good      0.0       1.0       0.0    66.0     215       135   40      f
17686  excellent      1.0       1.0       0.0    67.0     241       185   50      m
```

### Tables

```python
print(cdc["genhlth"].value_counts())
pd.crosstab(cdc["gender"], cdc["smoke100"], margins=True)
```

Output:

```text
genhlth
very good    6972
good         5675
excellent    4657
fair         2019
poor          677
Name: count, dtype: int64
```

Output:

```text
smoke100    0.0   1.0    All
gender                      
m          4547  5022   9569
f          6012  4419  10431
All       10559  9441  20000
```

## Lab 2: DDS Case Study

### Summaries by group

`.groupby()` splits the rows by a categorical variable, then calculates a summary for each group. `observed=True` leaves out categories that have no rows.

```python
dds_discr = load_data("dds.discr")

dds_discr.groupby("ethnicity", observed=True)["expenditures"].median()
```

Output:

```text
ethnicity
American Indian       41817.5
Asian                  9369.0
Black                  8687.0
Hispanic               3952.0
Multi Race             2622.0
Native Hawaiian       40727.0
Other                  3316.5
White not Hispanic    15718.0
Name: expenditures, dtype: float64
```

A boxplot can also be split by group:

```python
dds_discr.boxplot(column="expenditures", by="age_cohort", figsize=(8, 4), grid=False)
plt.suptitle("")  # remove the default heading
plt.show()
```

![output of the code above](images/lab-1-0-5.webp)

### Proportions and barplots

`normalize="index"` turns counts into row proportions.

```python
table = pd.crosstab(dds_discr["ethnicity"], dds_discr["gender"], normalize="index")
table.plot.bar(stacked=True, rot=40, figsize=(7, 4))
plt.show()
```

![output of the code above](images/lab-1-0-6.webp)

## Lab 3: Golub Case Study

### Logical values

`True` counts as 1 and `False` as 0. The sum of a logical array is therefore the number of `True` values, and its mean is the proportion.

```python
x = np.array([3, 8, 12, 5])
print(x > 4)
print((x > 4).sum(), (x > 4).mean())
```

Output:

```text
[False  True  True  True]
3 0.75
```

### Rows and columns

`.mean()` on a DataFrame gives the mean of each column. `.mean(axis=1)` gives the mean of each row.

```python
m = pd.DataFrame({"a": [1, 2], "b": [10, 20]})
print(m.mean())
print(m.mean(axis=1))
```

Output:

```text
a     1.5
b    15.0
dtype: float64
0     5.5
1    11.0
dtype: float64
```

### Finding positions

| Task | Code |
| :-- | :-- |
| Positions where a condition is true | `np.flatnonzero(x > 4)` |
| Positions that would sort `x`, smallest first | `np.argsort(x)` |
| Positions, largest first | `np.argsort(-x)` |

## Lab 4: Arenosa Case Study

### Logarithms

`np.log()` is the natural logarithm. `np.log2()` and `np.log10()` use the other common bases, and `np.exp()` reverses `np.log()`.

A log2 fold change of 1 means that expression doubled: $\log_2(2) = 1$.

### Sets

Sets answer questions such as "which genes are in both lists?".

```python
first = {"gene1", "gene2", "gene3"}
second = {"gene2", "gene3", "gene4"}

print(sorted(first & second))  # in both
print(sorted(first | second))  # in either
print(sorted(first - second))  # only in the first
```

Output:

```text
['gene2', 'gene3']
['gene1', 'gene2', 'gene3', 'gene4']
['gene1']
```

---

[← Introduction to Jupyter Notebooks](0-2_intro_to_notebooks.md) · [All labs](labs.md) · [Lab 1: Introduction to Data →](1-1_intro_to_data.md)
