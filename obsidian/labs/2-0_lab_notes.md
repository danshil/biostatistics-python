# Lab Notes: Probability

[← Lab 4: Exploratory Data Analysis: Arenosa Case Study](1-4_arenosa.md) · [All labs](labs.md) · [Lab 1: Introduction to Probability →](2-1_intro_to_probability.md)

*Chapter 2: Probability*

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

A short reference for the Python used in the Chapter 2 labs.

## Lab 1: Introduction to Probability

### Random sampling

`rng.choice()` takes the values to choose from, how many to draw, and the probability of each value.

```python
rng = book_rng(2018)
rng.choice([0, 1], size=10, p=[0.4, 0.6])
```

Output:

```text
array([1, 1, 1, 1, 1, 1, 0, 1, 0, 1])
```

- Without `p`, every value is equally likely.
- Sampling is with replacement by default. Use `replace=False` to draw each value at most once.
- Without `size`, the result is a single value rather than an array.

### Counting outcomes

If successes are recorded as 1, the sum counts them. For other values, test for the one you want first.

```python
coins = rng.choice(["H", "T"], size=10)
(coins == "H").sum()
```

Output:

```text
np.int64(3)
```

### `for` loops

A simulation usually has four parts: set the parameters, create an empty array for the results, set the seed, then loop.

```python
# define parameters
number_tosses = 5
replicates = 1000

# create an empty array to store results
heads = np.empty(replicates, dtype=int)

# set the seed
rng = book_rng(2018)

# simulate the tosses
for k in range(replicates):
    heads[k] = rng.choice([0, 1], size=number_tosses).sum()

# view the results
pd.Series(heads).value_counts().sort_index()
```

Output:

```text
0     22
1    170
2    295
3    300
4    178
5     35
Name: count, dtype: int64
```

`range(replicates)` counts from 0 to `replicates - 1`, which matches the array's positions.

For a large simulation, it is much faster to draw everything at once. NumPy's own generator can fill a table, with one row per replicate:

```python
fast = np.random.default_rng(2018)
heads = fast.choice([0, 1], size=(100_000, number_tosses)).sum(axis=1)
(heads == 3).mean()
```

Output:

```text
np.float64(0.31031)
```

## Lab 2: Conditional Probability

### Repeating values

```python
["R"] * 3 + ["W"] * 2
```

Output:

```text
['R', 'R', 'R', 'W', 'W']
```

### `if` statements

Join conditions with `and` and `or` when each side is a single `True` or `False`. Use `&` and `|` when each side is an array.

```python
draw = np.array(["R", "W"])

if draw[0] == "R" and draw[1] == "W":
    print("red, then white")
```

Output:

```text
red, then white
```

### Simulating a population

Assign the first characteristic to everyone, then loop to assign the second one, using a probability that depends on the first.

`np.where(condition, a, b)` chooses between two values for each element, so the loop can be left out. The names here are the ones used in Question 3 of the lab.

```python
rng = np.random.default_rng(2018)
sex = rng.choice([0, 1], size=10_000)
p_tall = np.where(sex == 1, 0.03, 0.20)
tall = rng.random(10_000) < p_tall

pd.crosstab(sex, tall, rownames=["sex"], colnames=["tall"])
```

Output:

```text
tall  False  True 
sex               
0      4025    956
1      4888    131
```

A conditional probability restricts the denominator to one group:

```python
tall[sex == 1].mean()  # P(tall | female)
```

Output:

```text
np.float64(0.026100816895795974)
```

## Lab 3: Positive Predictive Value

Name each quantity, then write the formula with the names. It is easier to check, and one change updates the result.

```python
prevalence = 0.01
sensitivity = 0.90
specificity = 0.95

ppv = prevalence * sensitivity / (prevalence * sensitivity + (1 - prevalence) * (1 - specificity))
npv = (1 - prevalence) * specificity / ((1 - prevalence) * specificity + prevalence * (1 - sensitivity))
print(ppv, npv)
```

Output:

```text
0.15384615384615374 0.9989378651088688
```

## Lab 4: Extended Practice

This lab has no new Python. It uses `rng.choice()`, `for`, and `if` as shown above.

---

[← Lab 4: Exploratory Data Analysis: Arenosa Case Study](1-4_arenosa.md) · [All labs](labs.md) · [Lab 1: Introduction to Probability →](2-1_intro_to_probability.md)
