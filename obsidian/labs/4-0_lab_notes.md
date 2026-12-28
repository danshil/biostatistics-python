# Lab Notes: Foundations for Inference

[← Lab 4: Distributions for Pairs of Random Variables](3-4_distributions_pairs.md) · [All labs](labs.md) · [Lab 1: Sampling Variability →](4-1_sampling_variability.md)

*Chapter 4: Foundations for inference*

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

A short reference for the Python used in the Chapter 4 labs.

## Lab 1: Sampling Variability

Repeated sampling uses the same loop as the probability labs. Each pass draws a sample and stores its mean.

```python
yrbss = load_data("yrbss")
weight = yrbss["weight"].dropna().to_numpy()

rng = book_rng(5011)
sample_means = np.empty(1000)
for k in range(1000):
    sample_means[k] = rng.choice(weight, size=30, replace=False).mean()

plt.hist(sample_means, bins=25)
plt.axvline(weight.mean(), color="red")
plt.xlabel("Sample mean weight (kg)")
plt.show()
```

![Sample mean weight (kg)](images/lab-4-0-36.webp)

### Missing values

pandas skips missing values (`NaN`) in `.mean()`, `.std()`, and similar methods. NumPy and SciPy do not: one missing value makes the whole result `nan`. Remove them first with `.dropna()`.

## Lab 2: Confidence Intervals

```python
x = weight[:100]
n = len(x)
se = x.std(ddof=1) / np.sqrt(n)

z_star = stats.norm.ppf(0.975)
print(x.mean() - z_star * se, x.mean() + z_star * se)
```

Output:

```text
70.46839821389058 77.78580178610942
```

## Lab 3: Hypothesis Testing

### The $t$ distribution

The degrees of freedom come after the value: `stats.t.cdf(t, df)`. For a two-sided $p$-value, double the area in one tail.

```python
t = 2.1
df = n - 1
print(2 * stats.t.sf(abs(t), df))  # two-sided p-value
print(stats.t.ppf(0.975, df))  # critical value for a 95% interval
```

Output:

```text
0.03827085131257126
1.9842169515864174
```

### One-sample $t$-test: `stats.ttest_1samp()`

```python
result = stats.ttest_1samp(x, popmean=65)
print(result)
print(result.confidence_interval(0.95))
```

Output:

```text
TtestResult(statistic=np.float64(4.8893810780676), pvalue=np.float64(3.911348551666701e-06), df=np.int64(99))
ConfidenceInterval(low=np.float64(70.42312474226003), high=np.float64(77.83107525773997))
```

- `popmean` is $\mu_0$, the mean under the null hypothesis.
- For a one-sided test, add `alternative="greater"` or `alternative="less"`. The confidence interval then becomes one-sided too, so run a two-sided test for an ordinary interval.

## Lab 4: Concept Check

This lab has no new Python.

---

[← Lab 4: Distributions for Pairs of Random Variables](3-4_distributions_pairs.md) · [All labs](labs.md) · [Lab 1: Sampling Variability →](4-1_sampling_variability.md)
