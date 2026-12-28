# Lab Notes: Inference for Numerical Data

[← Lab 4: Inference Concept Check](4-4_concept_check.md) · [All labs](labs.md) · [Lab 1: Two-Sample Tests →](5-1_two_sample.md)

*Chapter 5: Inference for numerical data*

> [!example]- Setup code
> Run this first. `labkit.py` comes with the notebooks.
>
> ```python
> import matplotlib.pyplot as plt
> import numpy as np
> import pandas as pd
> import statsmodels.api as sm
> import statsmodels.formula.api as smf
> from scipy import stats
> from statsmodels.stats.power import TTestIndPower
>
> from labkit import book_rng, load_data, plot_style
>
> plot_style()
> ```

A short reference for the Python used in the Chapter 5 labs.

## Lab 1: Two-Sample Tests

### Paired data

`stats.ttest_rel(a, b)` tests the differences $a - b$. It is the same as a one-sample test on the differences.

```python
swim = load_data("swim")

print(stats.ttest_rel(swim["wet_suit_velocity"], swim["swim_suit_velocity"]))
print(stats.ttest_1samp(swim["wet_suit_velocity"] - swim["swim_suit_velocity"], 0))
```

Output:

```text
TtestResult(statistic=np.float64(12.318150920704902), pvalue=np.float64(8.885413709277588e-08), df=np.int64(11))
TtestResult(statistic=np.float64(12.318150920704902), pvalue=np.float64(8.885413709277588e-08), df=np.int64(11))
```

### Independent groups

Split the data into two groups first. `equal_var=False` is needed to get the test used in the book, because SciPy assumes equal variances by default.

```python
famuss = load_data("famuss")
female = famuss.loc[famuss["sex"] == "Female", "ndrm_ch"]
male = famuss.loc[famuss["sex"] == "Male", "ndrm_ch"]

result = stats.ttest_ind(female, male, equal_var=False)
print(result)
print(result.confidence_interval(0.95))
```

Output:

```text
TtestResult(statistic=np.float64(10.072941053532144), pvalue=np.float64(4.381204016025222e-22), df=np.float64(574.0122121890768))
ConfidenceInterval(low=np.float64(19.072395458187255), high=np.float64(28.311747542772654))
```

The sign follows the order of the groups: this is female minus male.

## Lab 2: Statistical Power

### Random values from a normal distribution

```python
rng = book_rng(2018)
rng.normal(0, 1, size=5)
```

Output:

```text
array([-0.42298398, -1.54987816, -0.06442932,  0.27088135,  1.73528367])
```

### Power and sample size

Give `TTestIndPower().solve_power()` all but one of the four quantities, and it calculates the missing one. `effect_size` is the difference in means divided by the standard deviation, and `nobs1` is the number of people in **each** group.

```python
power = TTestIndPower()

print(power.solve_power(effect_size=3 / 12, nobs1=100, alpha=0.05))  # power
print(power.solve_power(effect_size=3 / 12, power=0.80, alpha=0.05))  # sample size per group
```

Output:

```text
0.42053825462684924
252.12750122682712
```

Round a sample size up to the next whole number.

## Lab 3: Analysis of Variance (ANOVA)

### Fitting the model

The formula reads "response explained by group". `C()` marks a variable as categorical, which matters if its values are numbers.

```python
model = smf.ols("ndrm_ch ~ C(actn3_r577x)", data=famuss).fit()
sm.stats.anova_lm(model)
```

Output:

```text
                   df         sum_sq      mean_sq        F    PR(>F)
C(actn3_r577x)    2.0    7043.238297  3521.619149  3.23078  0.040225
Residual        592.0  645292.564493  1090.021224      NaN       NaN
```

### Pairwise comparisons

The adjusted $p$-values in the last column are already multiplied by the number of comparisons, so compare them to $\alpha$ itself. The tests use the standard deviation pooled across all groups.

```python
pairs = model.t_test_pairwise("C(actn3_r577x)", method="bonferroni")
pairs.result_frame[["coef", "P>|t|", "pvalue-bonferroni"]]
```

Output:

```text
           coef     P>|t|  pvalue-bonferroni
CT-CC  4.354822  0.179011           0.537034
TT-CC  9.189631  0.011282           0.033845
TT-CT  4.834809  0.144464           0.433393
```

### Q-Q plots

```python
stats.probplot(famuss["ndrm_ch"], plot=plt)
plt.show()
```

![output of the code above](images/lab-5-0-43.webp)

## Lab 4: Multiple Testing

A loop inside another loop runs a whole set of tests in each replicate. Because the test functions accept a table, the inner loop can be left out: each column is tested separately.

```python
rng = np.random.default_rng(2018)
experiments = 2000
rejected = np.empty(experiments, dtype=bool)

for k in range(experiments):
    values = rng.normal(size=(100, 10))  # 100 observations for each of 10 tests
    rejected[k] = (stats.ttest_1samp(values, 0).pvalue < 0.05).any()

print(rejected.mean())  # simulated chance of at least one false positive
print(1 - 0.95**10)  # exact value
```

Output:

```text
0.405
0.4012630607616213
```

## Lab 5: A Closer Look at the $P$-Value

This lab has no new Python.

---

[← Lab 4: Inference Concept Check](4-4_concept_check.md) · [All labs](labs.md) · [Lab 1: Two-Sample Tests →](5-1_two_sample.md)
