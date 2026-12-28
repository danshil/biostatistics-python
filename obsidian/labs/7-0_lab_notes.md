# Lab Notes: Multiple Linear Regression

[← Lab 3: Categorical Predictors with Two Levels and Inference in Regression](6-3_categorical_inference.md) · [All labs](labs.md) · [Lab 1: Introduction to Multiple Regression →](7-1_intro_multiple.md)

*Chapter 7: Multiple linear regression*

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
>
> from labkit import book_rng, load_data, plot_style
>
> plot_style()
> ```

A short reference for the Python used in the Chapter 7 labs.

## Lab 1: Introduction to Multiple Regression

### Several predictors

Join predictors with `+`.

```python
prevend_samp = load_data("prevend.samp")
prevend_samp["Statin"] = pd.Categorical.from_codes(prevend_samp["Statin"].astype(int), ["NonUser", "User"])

model = smf.ols("RFFT ~ Statin + Age", data=prevend_samp).fit()
model.params
```

Output:

```text
Intercept         137.882219
Statin[T.User]      0.850870
Age                -1.270995
dtype: float64
```

### Coloring points by group

Draw one scatterplot per group. `label` fills in the legend.

```python
for name, group in prevend_samp.groupby("Statin", observed=True):
    plt.scatter(group["Age"], group["RFFT"], s=14, alpha=0.6, label=name)
plt.xlabel("Age (years)")
plt.ylabel("RFFT score")
plt.legend()
plt.show()
```

![Age (years)](images/lab-7-0-76.webp)

## Lab 2: Evaluating Model Fit

```python
print(model.rsquared)
print(model.rsquared_adj)
```

Output:

```text
0.2851628601352041
0.2822862519264926
```

`model.summary().tables[1]` shows the coefficients without the rest of the summary.

## Lab 3: Categorical Predictors with Several Levels

A variable with four categories gets three slopes, each comparing one category with the reference. Statsmodels names them `variable[T.category]`.

```python
levels = ["Primary", "LowerSecond", "HigherSecond", "Univ"]
prevend_samp["Education"] = pd.Categorical.from_codes(prevend_samp["Education"].astype(int), levels)

education_model = smf.ols("RFFT ~ Education", data=prevend_samp).fit()
education_model.params
```

Output:

```text
Intercept                    40.941176
Education[T.LowerSecond]     14.778569
Education[T.HigherSecond]    32.133450
Education[T.Univ]            44.963887
dtype: float64
```

The $p$-values in `.summary()` test one category at a time. To test the variable as a whole, use the $F$ statistic.

```python
sm.stats.anova_lm(education_model)
```

Output:

```text
              df      sum_sq       mean_sq          F        PR(>F)
Education    3.0  115040.876  38346.958667  73.303816  2.953468e-39
Residual   496.0  259469.322    523.123633        NaN           NaN
```

## Lab 4: Interaction

`a * b` includes both variables and their interaction. `a:b` is the interaction term alone.

```python
interaction = smf.ols("RFFT ~ Statin * Age", data=prevend_samp).fit()
interaction.params
```

Output:

```text
Intercept             140.203111
Statin[T.User]        -13.972022
Age                    -1.314912
Statin[T.User]:Age      0.247447
dtype: float64
```

## Lab 5: Explanatory Models

### Scatterplot and correlation matrices

```python
columns = ["RFFT", "Age", "BMI", "SBP"]
pd.plotting.scatter_matrix(prevend_samp[columns], figsize=(7, 7), s=12)
plt.show()

prevend_samp[columns].corr()
```

![output of the code above](images/lab-7-0-77.webp)

Output:

```text
          RFFT       Age       BMI       SBP
RFFT  1.000000 -0.533862 -0.186980 -0.258127
Age  -0.533862  1.000000  0.150618  0.430477
BMI  -0.186980  0.150618  1.000000  0.275957
SBP  -0.258127  0.430477  0.275957  1.000000
```

### Transformations

Functions can be used inside a formula, so no new column is needed:

```python
smf.ols("np.log(BMI) ~ Age", data=prevend_samp).fit().params
```

Output:

```text
Intercept    3.151064
Age          0.002337
dtype: float64
```

### Combining categories

Map the old names to new ones. Categories left out of the map become missing, so include them all.

```python
combined = prevend_samp["Education"].map({
    "Primary": "No university",
    "LowerSecond": "No university",
    "HigherSecond": "No university",
    "Univ": "University",
})
combined.value_counts()
```

Output:

```text
Education
No university    342
University       158
Name: count, dtype: int64
```

---

[← Lab 3: Categorical Predictors with Two Levels and Inference in Regression](6-3_categorical_inference.md) · [All labs](labs.md) · [Lab 1: Introduction to Multiple Regression →](7-1_intro_multiple.md)
