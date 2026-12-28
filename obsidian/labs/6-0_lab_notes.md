# Lab Notes: Simple Linear Regression

[← Lab 5: A Closer Look at the P-Value](5-5_p_values.md) · [All labs](labs.md) · [Lab 1: Introduction to Least Squares Regression →](6-1_least_squares.md)

*Chapter 6: Simple linear regression*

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

A short reference for the Python used in the Chapter 6 labs.

## Lab 1: Least Squares Regression

### Fitting and plotting

The formula is `"response ~ predictor"`. Column names go inside the string.

```python
prevend_samp = load_data("prevend.samp")
model = smf.ols("RFFT ~ Age", data=prevend_samp).fit()
model.params
```

Output:

```text
Intercept    137.549716
Age           -1.261359
dtype: float64
```

`plt.axline()` draws a line from a point and a slope. The intercept is where the line crosses $x = 0$.

```python
plt.scatter(prevend_samp["Age"], prevend_samp["RFFT"], s=12, alpha=0.6)
plt.axline((0, model.params["Intercept"]), slope=model.params["Age"], color="red")
plt.xlim(35, 85)
plt.xlabel("Age (years)")
plt.ylabel("RFFT score")
plt.show()
```

![Age (years)](images/lab-6-0-54.webp)

### What the fitted model contains

| Quantity | Code |
| :-- | :-- |
| Coefficients | `model.params` |
| Predicted values | `model.fittedvalues` |
| Residuals | `model.resid` |
| $R^2$ | `model.rsquared` |
| $p$-values | `model.pvalues` |
| 95% confidence intervals | `model.conf_int()` |
| Everything | `model.summary()` |

### Checking residuals

```python
fig, axes = plt.subplots(1, 2, figsize=(9, 3.6))
axes[0].scatter(model.fittedvalues, model.resid, s=12, alpha=0.6)
axes[0].axhline(0, color="red")
axes[0].set(xlabel="Predicted value", ylabel="Residual")
stats.probplot(model.resid, plot=axes[1])
plt.tight_layout()
plt.show()
```

![Predicted value](images/lab-6-0-55.webp)

## Lab 2: Understanding $R^2$

A straight-line model can miss a curved relationship. Add a quadratic term inside `I()`, which tells the formula to do arithmetic: `"y ~ x + I(x**2)"`.

## Lab 3: Categorical Predictors and Inference

### Categorical variables

Data often store categories as numbers. `pd.Categorical.from_codes()` attaches the names, in order, to 0, 1, 2, and so on.

```python
prevend_samp["DM_factor"] = pd.Categorical.from_codes(prevend_samp["DM"].astype(int), ["No", "Yes"])
prevend_samp["DM_factor"].value_counts()
```

Output:

```text
DM_factor
No     467
Yes     33
Name: count, dtype: int64
```

The first category becomes the **reference** in a model. Here the slope is the mean BMI with diabetes minus the mean without.

```python
bmi_model = smf.ols("BMI ~ DM_factor", data=prevend_samp).fit()
print(bmi_model.params)
print(bmi_model.pvalues)
```

Output:

```text
Intercept           26.685800
DM_factor[T.Yes]     3.232923
dtype: float64
Intercept           0.000000
DM_factor[T.Yes]    0.000085
dtype: float64
```

### Predictions

Pass a DataFrame with the same column names.

```python
model.predict(pd.DataFrame({"Age": [50, 65]}))
```

Output:

```text
0    74.481752
1    55.561362
dtype: float64
```

---

[← Lab 5: A Closer Look at the P-Value](5-5_p_values.md) · [All labs](labs.md) · [Lab 1: Introduction to Least Squares Regression →](6-1_least_squares.md)
