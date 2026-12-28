# Understanding R²

[← Lab 1: Introduction to Least Squares Regression](6-1_least_squares.md) · [All labs](labs.md) · [Lab 3: Categorical Predictors with Two Levels and Inference in Regression →](6-3_categorical_inference.md)

*Chapter 6: Simple linear regression*

**Topics:** R² with simulated data; R² with the PREVEND data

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

The correlation coefficient $r$ measures the strength of the linear relationship between two variables. However, it is more common to measure the strength of a linear fit using $r^2$, which is usually written as $R^2$ in the context of regression.

This lab first uses simulated data to explore the idea behind the quantity $R^2$, then provides an example of using $R^2$ to assess the strength of the linear fit of a regression model.

The material in this lab corresponds to Section 6.3.2 of *OpenIntro Biostatistics*.

### Introduction

The quantity $R^2$ describes the amount of variation in the response variable that is explained by the least squares line:

$$R^2 = \dfrac{\text{variance of predicted }y\text{-values}}{\text{variance of observed }y\text{-values}} = \dfrac{\text{Var}(\hat{y}_i)}{\text{Var}(y_i)}$$

$R^2$ can also be calculated using the following formula:

$$R^2 = \dfrac{\text{variance of observed }y\text{-values} - \text{variance of residuals} }{\text{variance of observed }y\text{-values}} = \dfrac{\text{Var}(y_i) - \text{Var}(e_i)}{\text{Var}(y_i)}$$

### $R^2$ with simulated data

A simulation can be conducted in which $y$-values are sampled according to a population regression model $y = \beta_0 + \beta_1x + \epsilon$, where the parameters $\beta_0$, $\beta_1$, and the standard deviation of $\epsilon$ are known. Recall that $\epsilon$ is a normally distributed error term with mean 0 and standard deviation $\sigma$.

**1.** Run the following code to simulate 100 $(x, y)$ values, where the values for $x$ are 100 numbers randomly sampled from a standard normal distribution and the values for $y$ are determined by the population model $y_i = 100 + 25x_i + \epsilon_i$, where $\epsilon_i \sim N(0, 5)$.

```python
# simulate the values
rng = book_rng(2017)
x = rng.normal(size=100)
error = rng.normal(0, 5, size=100)
y = 100 + 25 * x + error
```

> [!success]- Code
> ```python
> # simulate the values
> rng = book_rng(2017)
> x = rng.normal(size=100)
> error = rng.normal(0, 5, size=100)
> y = 100 + 25 * x + error
>
> # fit the model
> model = smf.ols("y ~ x", data={"x": x, "y": y}).fit()
>
> # plot the data and the least squares line
> plt.scatter(x, y, s=14)
> plt.axline((0, model.params["Intercept"]), slope=model.params["x"], color="red")
> plt.show()
>
> model.params
> ```
>
> ![output of the code above](images/lab-6-2-66.webp)
>
> Output:
>
> ```text
> Intercept    100.170460
> x             24.649548
> dtype: float64
> ```

**a)** Create a scatterplot of `y` versus `x` and add the line of best fit to the plot. 
    
**i.** Does the line appear to be a good fit to the data?

> [!success]- Answer
> Yes, the line appears to be a good fit to the data. The line passes through the center of the spread of points, without areas where it seems the line is either overestimating or underestimating the data.

**ii.** Why do the data points not fall exactly on a line, even though the data are simulated according to a known linear relationship between $x$ and $y$?

> [!success]- Answer
> The $y$-values are not completely determined by the linear relationship; the error term adds some noise to the $y$-value, where the noise is normally distributed with mean 0 and standard deviation 5. The points would only fall exactly on the line if the error term were not included (or equivalently, the error term had standard deviation of 0).

**iii.** How well does the regression line estimate the population parameters $\beta_0$ and $\beta_1$?

> [!success]- Answer
> The regression line has coefficients $b_0 = 100.17$ and $b_1 = 24.65$, which are very close to the population parameters, $\beta_0 = 100$ and $\beta_1 = 25$.

**b)** From a visual inspection, does it seem that the $R^2$ for this linear fit is relatively high or relatively low?

> [!success]- Answer
> From a visual inspection, the two variables look to have a very strong linear association; this suggests a relatively high $R^2$.

**c)** Run the code shown below to create two histograms, one of the predicted $y$-values and one of the observed (i.e., simulated) $y$-values. Visually compare the variances of the two sets of values; do the predicted and observed $y$-values seem to have similar spread?

> [!success]- Answer
> The predicted and observed $y$-values have similar spread; no one set of values looks more variable than the other.

```python
predicted = model.fittedvalues

fig, axes = plt.subplots(1, 2, figsize=(8, 3.5), sharex=True)
axes[0].hist(predicted)
axes[0].set_title("predicted")
axes[1].hist(y)
axes[1].set_title("y")
plt.xlim(20, 190)
plt.show()
```

![predicted](images/lab-6-2-67.webp)

**d)** Run the code shown below to calculate $R^2$ from the following formula. What is the $R^2$ for this model?

$$R^2 = \dfrac{\text{variance of predicted }y\text{-values}}{\text{variance of observed }y\text{-values}} = \dfrac{\text{Var}(\hat{y}_i)}{\text{Var}(y_i)}$$

> [!success]- Answer
> The $R^2$ for this model is 0.975.

```python
predicted = model.fittedvalues
observed = y
R_squared = np.var(predicted) / np.var(observed)
R_squared
```

Output:

```text
np.float64(0.9753582757114853)
```

**e)** Calculate the $R^2$ for the model using the following formula. Confirm that the value is the same as from using the formula in part d).

$$R^2 = \dfrac{\text{variance of observed }y\text{-values} - \text{variance of residuals} }{\text{variance of observed }y\text{-values}} = \dfrac{\text{Var}(y_i) - \text{Var}(e_i)}{\text{Var}(y_i)}$$

```python
# store the residuals
residuals = model.resid

# calculate R-squared
R_squared = ...
```

> [!success]- Answer
> Using this formula results in $R^2 = 0.975$, which is the same as the answer from part d).
>
> ```python
> residuals = model.resid
> R_squared = (np.var(observed) - np.var(residuals)) / np.var(observed)
> R_squared
> ```
>
> Output:
>
> ```text
> np.float64(0.9753582757114841)
> ```

**f)** To get the $R^2$ of a linear model directly, use the model's `rsquared` attribute. Confirm that this value matches the ones from the previous calculations.

> [!success]- Answer
> This value matches the answers from parts d) and e).

```python
model.rsquared
```

Output:

```text
np.float64(0.9753582757114841)
```

**2.** Simulate 100 new $(x, y)$ values. Like before, the $x$ values are 100 numbers randomly sampled from a standard normal distribution and the $y$ values are determined by the population model $y_i = 100 + 25x_i + \epsilon_i$. For these data, however, the error term is distributed $N(0, 50)$.

```python
# simulate the values
rng = book_rng(2017)

# create a scatterplot with the line of best fit

# print the coefficients of the regression line
```

> [!success]- Code
> ```python
> # simulate the values
> rng = book_rng(2017)
> x = rng.normal(size=100)
> error = rng.normal(0, 50, size=100)
> y = 100 + 25 * x + error
>
> # fit the model
> model = smf.ols("y ~ x", data={"x": x, "y": y}).fit()
>
> # plot the data and the least squares line
> plt.scatter(x, y, s=14)
> plt.axline((0, model.params["Intercept"]), slope=model.params["x"], color="red")
> plt.show()
>
> model.params
> ```
>
> ![output of the code above](images/lab-6-2-68.webp)
>
> Output:
>
> ```text
> Intercept    101.704601
> x             21.495477
> dtype: float64
> ```

**a)** Create a scatterplot of `y` versus `x` and add the line of best fit to the plot. Does the line appear to be a good fit to the data? How well does the regression line estimate the population parameters $\beta_0$ and $\beta_1$?

> [!success]- Answer
> Even though these data exhibit more spread, the line seems like a reasonable fit. A positive trend is visible in the upward slope of the cloud of points, with larger values of $x$ generally corresponding to larger values of $y$. The line goes through the center of the cloud of points.
>
> The regression line has coefficients $b_0 = 101.70$ and $b_1 = 21.50$, which are close estimates of $\beta_0 = 100$ and $\beta_1 = 25$, but not as close as in Problem 1 when the error term had a smaller $\sigma$.

**b)** Run the code shown below to create two histograms, one of the predicted $y$-values and one of the observed (i.e., simulated) $y$-values. Visually compare the variances of the two sets of values; do the predicted and observed $y$-values seem to have similar spread?

> [!success]- Answer
> The predicted and observed $y$-values do not have similar spread. The predicted $y$-values are much less variable than the observed $y$-values.

```python
predicted = model.fittedvalues

fig, axes = plt.subplots(1, 2, figsize=(8, 3.5), sharex=True)
axes[0].hist(predicted)
axes[0].set_title("predicted")
axes[1].hist(y)
axes[1].set_title("y")
plt.xlim(0, 250)
plt.show()
```

![predicted](images/lab-6-2-69.webp)

**c)** Based on the answers to parts a) and b), does it seem that the $R^2$ for this linear model is relatively high or relatively low?

> [!success]- Answer
> The $R^2$ for this linear model should be relatively low. The plot shows that the data do not closely follow the line of best fit; mathematically, since the numerator will be much smaller than the denominator, $R^2$ will not be close to 1.

**d)** Use any method to calculate $R^2$ for the linear model.

> [!success]- Answer
> The $R^2$ for the linear model is 0.232.
>
> ```python
> # from the model
> print(model.rsquared)
>
> # from the variances
> print(np.var(predicted) / np.var(y))
> print((np.var(y) - np.var(model.resid)) / np.var(y))
> ```
>
> Output:
>
> ```text
> 0.2313616638209015
> 0.23136166382090154
> 0.23136166382090154
> ```

**3.** Run the code shown below to simulate 100 new $(x, y)$ values.

```python
# simulate the values
rng = book_rng(2017)
x = rng.normal(size=100)
error = rng.normal(0, 5, size=100)
y = 100 + 25 * x + 5 * x**2 + error

# calculate R-squared
```

> [!success]- Code
> ```python
> # simulate the values
> rng = book_rng(2017)
> x = rng.normal(size=100)
> error = rng.normal(0, 5, size=100)
> y = 100 + 25 * x + 5 * x**2 + error
>
> # fit the model
> model = smf.ols("y ~ x", data={"x": x, "y": y}).fit()
> model.rsquared
> ```
>
> Output:
>
> ```text
> np.float64(0.9050361642360174)
> ```

**a)** Fit a linear model predicting $y$ from $x$ to the data and calculate the $R^2$ for the model. Based on $R^2$, does the model seem to fit the data well?

> [!success]- Answer
> The $R^2$ is relatively high, at 0.905. Based on $R^2$, the model seems to fit the data well.

**b)** Plot the data and add the line of best fit. Evaluate whether the linear model is a good fit to the data; how does viewing the data change the conclusion from part a)?

> [!success]- Answer
> Plotting the data reveals that the linear model is not a good fit to the data. The data show curvature and cannot be modeled well with a straight line relationship; the best fit line systematically underpredicts data in the center of the range and overpredicts data at the extremes. The curvature is more obvious in a residual plot.
>
> It is important to always visualize the data and not rely solely on a single metric like $R^2$ to determine whether a model has a good fit. As seen from this problem, only examining $R^2$ can be misleading; high $R^2$ values are not necessarily indicative of a good fit!
>
> ```python
> fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
>
> axes[0].scatter(x, y, s=14)
> axes[0].axline((0, model.params["Intercept"]), slope=model.params["x"], color="red")
>
> axes[1].scatter(model.fittedvalues, model.resid, s=14)
> axes[1].axhline(0, color="red", linestyle="--")
> axes[1].set(xlabel="Predicted Values", ylabel="Residual Values")
> plt.show()
> ```
>
> ![Predicted Values](images/lab-6-2-70.webp)

*FOR INTERESTED READERS*: Polynomial regression is not covered in *Openintro Biostatistics* and is a topic for courses specializing in regression. 
      
Linear regression is capable of handling nonlinear relationships between a response variable and a predictor variable. For example, in a polynomial regression model like $y = \beta_0 + \beta_1x + \beta_2 x^2 + \epsilon$, there is a quadratic term that models curvature in the data. Polynomial regression is still considered *linear* regression because the equation is linear with respect to the coefficients $\beta_0$, $\beta_1$, and $\beta_2$. The data in Problem 3 were generated according to a model with a quadratic term, 

$$y_i = 100 + 25x_i + 5x_i^2 + \epsilon,$$

where $\epsilon \sim N(0, 5)$.
      
A regression model can be fit that specifies the presence of a quadratic term, using the syntax `I(x**2)`. The result is a linear model with coefficients $b_0 = 100.25$, $b_1 = 24.67$, and $b_2 = 4.93$, which are very close to the population model used to specify the data. The residual plot demonstrates that once the quadratic term is specified, the data satisfy the linearity assumption. Additionally, $R^2$ is now 0.98, indicating a better model fit. Note that since there is now more than one slope coefficient in the model, this is a *multiple regression* model and the data cannot be directly visualized with a scatterplot of $y$ versus $x$.

> [!success]- Code
> ```python
> # I(x**2) adds the square of x as a predictor
> quadratic_model = smf.ols("y ~ x + I(x**2)", data={"x": x, "y": y}).fit()
> print(quadratic_model.params)
>
> plt.scatter(quadratic_model.fittedvalues, quadratic_model.resid, s=14)
> plt.axhline(0, color="red", linestyle="--")
> plt.xlabel("Predicted Values")
> plt.ylabel("Residual Values")
> plt.show()
>
> quadratic_model.rsquared
> ```
>
> Output:
>
> ```text
> Intercept    100.247983
> x             24.673313
> I(x ** 2)      4.931232
> dtype: float64
> ```
>
> ![Predicted Values](images/lab-6-2-71.webp)
>
> Output:
>
> ```text
> np.float64(0.9800470167662791)
> ```

### $R^2$ with the PREVEND data

**4.** Run the code shown below to load `prevend_samp`, the random sample of 500 individuals from the PREVEND data used in the previous labs in this chapter.

```python
# load the data
prevend_samp = load_data("prevend.samp")

# plot RFFT scores versus age
```

> [!success]- Code
> ```python
> prevend_samp = load_data("prevend.samp")
> model = smf.ols("RFFT ~ Age", data=prevend_samp).fit()
>
> plt.scatter(prevend_samp["Age"], prevend_samp["RFFT"], s=8)
> plt.axline((60, model.predict({"Age": [60]})[0]), slope=model.params["Age"], color="red")
> plt.xlabel("Age")
> plt.ylabel("RFFT")
> plt.show()
>
> model.rsquared
> ```
>
> ![Age](images/lab-6-2-72.webp)
>
> Output:
>
> ```text
> np.float64(0.2850083112467837)
> ```

**a)** Plot RFFT scores versus age and confirm that these data seem reasonably linear.

> [!success]- Answer
> The data follow a linear trend; on average, higher age is associated with lower RFFT score.

**b)** What proportion of the variability in the observed RFFT scores is explained by the linear model predicting average RFFT score from age?

> [!success]- Answer
> 0.285 of the variability in the observed RFFT scores is explained by the linear model predicting RFFT scores from age.

**c)** Evaluate the strength of the linear relationship between RFFT score and age. Does it seem like there might be other factors that explain the variability in RFFT score?

> [!success]- Answer
> About 29% of the variance in observed RFFT scores are explained by the linear model with age as a predictor. Although there appears to be a linear relationship between RFFT score and age, the somewhat low $R^2$ value suggests that age may not be the only variable associated with RFFT score—this point will be explored in Chapter 7.
>
> *Note*: There is no obvious cutoff that defines a "high" $R^2$ value. It is important to consider that $R^2$ is only one way to assess how well a linear model fits a particular set of observations. A higher $R^2$ value generally indicates that the data follow the linear model well enough such that the predicted $y$-values are very close to the observed $y$-values.

---

[← Lab 1: Introduction to Least Squares Regression](6-1_least_squares.md) · [All labs](labs.md) · [Lab 3: Categorical Predictors with Two Levels and Inference in Regression →](6-3_categorical_inference.md)
