# Lab Notes: Inference for Categorical Data

[← Lab 5: Model Selection for Explanatory Models](7-5_explanatory_selection.md) · [All labs](labs.md) · [Lab 1: Inference for Binomial Proportions →](8-1_proportions.md)

*Chapter 8: Inference for categorical data*

> [!example]- Setup code
> Run this first. `labkit.py` comes with the notebooks.
>
> ```python
> import matplotlib.pyplot as plt
> import numpy as np
> import pandas as pd
> import statsmodels.api as sm
> from scipy import stats
>
> from labkit import book_rng, load_data, plot_style, prop_test
>
> plot_style()
> ```

A short reference for the Python used in the Chapter 8 labs.

## Lab 1: Binomial Proportions

### Normal approximation: `prop_test()`

SciPy has no direct equivalent of the test used in the book, so `labkit.py` provides `prop_test()`. It includes the same continuity correction.

```python
prop_test(80, 120, p=0.60)  # one group: 80 of 120, against p = 0.60
```

Output:

```text
PropTest(estimate=(0.6666666666666666,), statistic=1.953125, pvalue=0.1622504998472278, ci=(0.5740261814168216, 0.7484655704237716))
```

For two groups, pass the successes, then the group sizes. The interval is for the first proportion minus the second.

```python
prop_test([500, 505], [44925, 44910])
```

Output:

```text
PropTest(estimate=(0.011129660545353366, 0.011244711645513248), statistic=0.01747974910755361, pvalue=0.8948173990038597, ci=(-0.0015128531129794064, 0.0012827509126596428))
```

### Exact test: `stats.binomtest()`

Use this when the expected counts are too small for the normal approximation.

```python
result = stats.binomtest(3, 62, p=0.10, alternative="less")
print(result.pvalue)
print(stats.binomtest(3, 62).proportion_ci(0.95))
```

Output:

```text
0.12097872674646175
ConfidenceInterval(low=np.float64(0.010091946310975767), high=np.float64(0.13496194771506995))
```

## Lab 2: Two-Way Tables

### Entering a table

```python
table = pd.DataFrame([[13, 3], [4, 9]], index=["Fecal Infusion", "Vancomycin"], columns=["Cured", "Uncured"])
table
```

Output:

```text
                Cured  Uncured
Fecal Infusion     13        3
Vancomycin          4        9
```

To count from data instead, use `pd.crosstab()`.

### Chi-square test

`.expected_freq` contains the expected counts. A table with two rows and two columns gets a continuity correction, which `correction=False` turns off.

```python
result = stats.chi2_contingency(table)
print(result.statistic, result.pvalue, result.dof)
print(result.expected_freq)
```

Output:

```text
5.597597332202112 0.017985126152536605 1
[[9.37931034 6.62068966]
 [7.62068966 5.37931034]]
```

A residual shows which cells differ most from what was expected:

```python
(table - result.expected_freq) / np.sqrt(result.expected_freq)
```

Output:

```text
                   Cured   Uncured
Fecal Infusion  1.182241 -1.407148
Vancomycin     -1.311578  1.561090
```

`stats.chi2.sf(statistic, df)` gives the $p$-value for a statistic calculated by hand.

### Fisher's exact test

```python
print(stats.fisher_exact(table).pvalue)
print(stats.fisher_exact(table, alternative="greater").pvalue)
```

Output:

```text
0.009530322558019238
0.008401062626581447
```

SciPy reports the odds ratio calculated from the table, $(13 \times 9) / (3 \times 4)$. R reports a slightly different conditional estimate, but the $p$-values agree.

### Relative risk and odds ratio

`Table2x2` puts the exposed group in the first row and the outcome of interest in the first column.

```python
two_way = sm.stats.Table2x2(table.to_numpy())
print(two_way.riskratio, two_way.riskratio_confint())
print(two_way.oddsratio, two_way.oddsratio_confint())
```

Output:

```text
2.640625 (np.float64(1.1301228357345823), np.float64(6.170037601348529))
9.75 (np.float64(1.743473360243878), np.float64(54.524779195193815))
```

---

[← Lab 5: Model Selection for Explanatory Models](7-5_explanatory_selection.md) · [All labs](labs.md) · [Lab 1: Inference for Binomial Proportions →](8-1_proportions.md)
