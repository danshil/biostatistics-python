# Lab Notes: Distributions of Random Variables

[← Lab 4: Extended Practice](2-4_extended_practice.md) · [All labs](labs.md) · [Lab 1: Introduction to Random Variables →](3-1_intro_to_random_variables.md)

*Chapter 3: Distributions of random variables*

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

A short reference for the Python used in the Chapter 3 labs.

### One naming pattern for every distribution

Every distribution in `scipy.stats` has the same methods.

| Method | Result |
| :-- | :-- |
| `.pmf(k, ...)` | $P(X = k)$, for a discrete distribution |
| `.cdf(k, ...)` | $P(X \leq k)$ |
| `.sf(k, ...)` | $P(X > k)$ |
| `.ppf(q, ...)` | the value with area $q$ to its left |

For a discrete distribution, $P(X \geq k)$ is `.sf(k - 1, ...)`, because `.sf(k, ...)` leaves out $k$ itself.

## Lab 1: Introduction to Random Variables

### Binomial: `stats.binom.pmf(k, n, p)`

```python
print(stats.binom.pmf(5, 10, 0.35))  # P(X = 5)
print(stats.binom.cdf(5, 10, 0.35))  # P(X <= 5)
print(stats.binom.sf(4, 10, 0.35))  # P(X >= 5)
```

Output:

```text
0.15357041070820313
0.9050659198267579
0.24850449088144527
```

## Lab 2: Normal and Poisson

### Normal: `stats.norm.cdf(x, mean, sd)`

Without a mean and standard deviation, the standard normal distribution is used.

```python
print(stats.norm.cdf(105, 100, 5))  # P(X < 105)
print(stats.norm.ppf(0.90, 100, 5))  # the 90th percentile
print(stats.norm.ppf(0.975))  # the familiar 1.96
```

Output:

```text
0.8413447460685429
106.407757827723
1.959963984540054
```

### Poisson: `stats.poisson.pmf(k, rate)`

```python
print(stats.poisson.pmf(3, 2.5))
print(stats.poisson.sf(3, 2.5))
```

Output:

```text
0.21376301724973648
0.2424238668669339
```

## Lab 3: Distributions Related to Bernoulli Trials

These three functions define $X$ differently, so check what each one counts.

| Distribution | What the first argument counts | Call |
| :-- | :-- | :-- |
| Geometric | trials, including the success | `stats.geom.pmf(k, p)` |
| Negative binomial | **failures** before the $r$th success | `stats.nbinom.pmf(k - r, r, p)` |
| Hypergeometric | successes in the sample | `stats.hypergeom.pmf(k, N, m, n)` |

The hypergeometric arguments are the population size $N$, the number of successes in the population $m$, and the sample size $n$.

```python
print(stats.geom.pmf(5, 0.35))  # first success on the 5th trial
print(stats.nbinom.pmf(5 - 4, 4, 0.8))  # 4th success on the 5th trial
print(stats.hypergeom.pmf(5, 25, 10, 8))  # 5 successes in a sample of 8
```

Output:

```text
0.06247718750000001
0.32768000000000014
0.10601206573746619
```

### `if` and `else`

```python
x = 7

if x % 2 == 0:
    print("even")
else:
    print("odd")
```

Output:

```text
odd
```

### `while` loops

A `for` loop runs a set number of times. A `while` loop runs until its condition becomes false. `while True` runs until it reaches `break`.

```python
rng = book_rng(2018)
trials = 0

while True:
    trials += 1
    if rng.choice([0, 1], p=[0.8, 0.2]) == 1:
        break

trials
```

Output:

```text
9
```

## Lab 4: Pairs of Random Variables

Store a joint distribution as a table, with one row per value of $X$. Row sums give the marginal distribution of $X$, and column sums give that of $Y$.

```python
joint = pd.DataFrame([[0.10, 0.00, 0.35], [0.00, 0.10, 0.10], [0.15, 0.10, 0.10]],
                     index=[-1, 0, 1], columns=[-1, 0, 1])

print(joint.sum(axis=1))  # marginal distribution of X
print(joint.sum(axis=0))  # marginal distribution of Y
```

Output:

```text
-1    0.45
 0    0.20
 1    0.35
dtype: float64
-1    0.25
 0    0.20
 1    0.55
dtype: float64
```

```python
p_x = joint.sum(axis=1)
mean_x = (p_x.index * p_x).sum()
var_x = ((p_x.index - mean_x) ** 2 * p_x).sum()
print(mean_x, var_x)
```

Output:

```text
-0.09999999999999998 0.79
```

---

[← Lab 4: Extended Practice](2-4_extended_practice.md) · [All labs](labs.md) · [Lab 1: Introduction to Random Variables →](3-1_intro_to_random_variables.md)
