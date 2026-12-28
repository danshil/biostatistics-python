# Lab Notes: Logistic Regression

[← Lab 2: Inference for Two-Way Tables](8-2_tables.md) · [All labs](labs.md) · [Lab 1: Simple Logistic Regression →](9-1_simple.md)

*Chapter 9: Logistic regression*

> [!example]- Setup code
> Run this first. `labkit.py` comes with the notebooks.
>
> ```python
> import matplotlib.pyplot as plt
> import numpy as np
> import pandas as pd
> import statsmodels.formula.api as smf
> from scipy import stats
>
> from labkit import book_rng, load_data, plot_style
>
> plot_style()
> ```

A short reference for the Python used in the Chapter 9 labs.

## Lab 1: Simple Logistic Regression

### Preparing the outcome

`smf.logit()` needs an outcome of 0 or 1. The model predicts the probability of 1, so choose the direction on purpose.

```python
icu = load_data("icu")
icu["lived"] = (icu["sta"] == "Lived").astype(int)

pd.crosstab(icu["sta"], icu["lived"])
```

Output:

```text
lived   0    1
sta           
Lived   0  160
Died   40    0
```

### Fitting a model

`disp=False` turns off the message about the fitting steps.

```python
model = smf.logit("lived ~ cpr", data=icu).fit(disp=False)
model.summary().tables[1]
```

Output:

```text
               coef  std err       z  P>|z|  [0.025  0.975]
Intercept    1.5404    0.192   8.031  0.000   1.164   1.916
cpr[T.Yes]  -1.6946    0.588  -2.880  0.004  -2.848  -0.541
```

The coefficients are on the log odds scale. Exponentiate a slope to get an odds ratio, with its confidence interval:

```python
print(np.exp(model.params))
print(np.exp(model.conf_int()))
```

Output:

```text
Intercept     4.666667
cpr[T.Yes]    0.183673
dtype: float64
                   0         1
Intercept   3.204245  6.796540
cpr[T.Yes]  0.057959  0.582063
```

### Predicted probabilities

`.predict()` returns a probability, not log odds.

```python
model.predict(pd.DataFrame({"cpr": ["No", "Yes"]}))
```

Output:

```text
0    0.823529
1    0.461538
dtype: float64
```

By hand, odds become a probability with $p = \text{odds} / (1 + \text{odds})$.

## Lab 2: Multiple Logistic Regression

### Several predictors and AIC

Add predictors with `+`. Lower AIC is better, and only models fitted to the same rows can be compared.

```python
age_model = smf.logit("lived ~ cpr + age", data=icu).fit(disp=False)
print(model.aic, age_model.aic)
```

Output:

```text
196.22854967991884 189.95268034540624
```

### A variable named `inf`

In a formula, `inf` means infinity. The lab therefore copies that column to `infection` and uses the new name.

### When a group has only one outcome

If everyone in a category had the same outcome, the odds ratio has no finite estimate. The fit then gives a warning, and that category shows a very large coefficient with a huge standard error. The other coefficients are still usable. The usual solution is to combine categories, as the lab does with level of consciousness.

```python
pd.crosstab(icu["loc"], icu["sta"])
```

Output:

```text
sta      Lived  Died
loc                 
Nothing    158    27
Stupor       0     5
Coma         2     8
```

---

[← Lab 2: Inference for Two-Way Tables](8-2_tables.md) · [All labs](labs.md) · [Lab 1: Simple Logistic Regression →](9-1_simple.md)
