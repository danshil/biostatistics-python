# Categorical Predictors with Two Levels and Inference in Regression

[← Lab 2: Understanding R²](6-2_r_squared.md) · [All labs](labs.md) · [Lab notes →](7-0_lab_notes.md)

*Chapter 6: Simple linear regression*

**Topics:** Categorical predictors with two levels; Inference in regression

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

This lab introduces the idea of using a categorical predictor variable (specifically, a categorical predictor with two levels) in regression and also discusses the extension of statistical inference to the regression context. 

The material in this lab corresponds to Sections 6.3.3 and 6.4 of *OpenIntro Biostatistics*.

### Introduction

*Categorical predictors with two levels*

Although the response variable in linear regression is necessarily numerical, the predictor variable may be either numerical or categorical. Simple linear regression only allows for categorical predictors with two levels; examining categorical predictors with more than two levels requires multiple linear regression.

Fitting a simple linear regression model with a categorical predictor that has two levels is analogous to comparing the means of two groups, where the groups are defined by the categorical variable. The equation of the regression line has intercept $b_0$, which equals the mean of one of the groups, and slope $b_1$, which equals the difference in means between the two groups. (The group for which $b_0$ is the mean is usually referred as the *baseline* group or *reference* group.)

*Inference in regression*

When conducting inference in a regression context, observed data $(x_i, y_i)$ used for fitting a regression line are assumed to have been randomly sampled from a population where the explanatory variable $X$ and response variable $Y$ follow a population model

$$Y = \beta_0 + \beta_1X + \epsilon,$$

where $\epsilon \sim N(0, \sigma)$. Under this assumption, the intercept and slope of the regression line, $b_0$ and $b_1$, are estimates of the population parameters $\beta_0$ and $\beta_1$.

Hypothesis tests and confidence intervals for regression population parameters have the same basic structure as tests and intervals about population means. Inference is usually done about the slope, $\beta_1$. Under the null hypothesis, the variables $X$ and $Y$ are not associated; $H_0: \beta_1 = 0$. Under the alternative hypothesis, the variables $X$ and $Y$ are associated; $H_1: \beta_1 \neq 0$.

### Categorical predictors with two levels

Obesity is known to be a leading risk factor for diabetes. The following questions step through exploring the association between BMI (`BMI`) and presence of diabetes (`DM`) in a random sample of $n = 500$ individuals from the PREVEND data.

**1.** Run the code shown below to load `prevend_samp`, the random sample of 500 individuals from the PREVEND data used in the previous labs in this chapter.

> [!success]- Answer
> The code has been run, but the code and output have been suppressed in this PDF using `echo = FALSE`.

```python
prevend_samp = load_data("prevend.samp")
```

**2.** Examine the variable `DM` and identify how many individuals in `prevend_samp` have diabetes. Presence of diabetes is coded as `1` and absence is coded as `0`.

> [!success]- Answer
> 33 individuals in `prevend_samp` have diabetes.
>
> ```python
> prevend_samp["DM"].value_counts()
> ```
>
> Output:
>
> ```text
> DM
> 0    467
> 1     33
> Name: count, dtype: int64
> ```

**3.** Create plots that show the association between BMI and presence of diabetes.

**a)** Create a boxplot that shows the association between BMI and presence of diabetes.

> [!success]- Code
> ```python
> prevend_samp.boxplot(column="BMI", by="DM", grid=False, figsize=(4.5, 4))
> plt.suptitle("")
> plt.xlabel("Diabetes Presence")
> plt.ylabel("BMI")
> plt.show()
> ```
>
> ![Diabetes Presence](images/lab-6-3-73.webp)

**b)** Create a scatterplot of BMI versus presence of diabetes and plot the least-squares line.

> [!success]- Code
> ```python
> model = smf.ols("BMI ~ DM", data=prevend_samp).fit()
>
> plt.scatter(prevend_samp["DM"], prevend_samp["BMI"], s=12)
> plt.axline((0, model.params["Intercept"]), slope=model.params["DM"], color="red", linestyle="--")
> plt.title("Association between BMI and Diabetes Presence")
> plt.xlabel("DM")
> plt.ylabel("BMI")
> plt.show()
> ```
>
> ![Association between BMI and Diabetes Presence](images/lab-6-3-74.webp)

**c)** Based on the plots, comment briefly on the nature of the association.

> [!success]- Answer
> Overall, individuals with diabetes tend to have a higher BMI than individuals without diabetes. As seen in the boxplot, median BMI for individuals with diabetes is higher than median BMI for individuals without diabetes.

**4.** The pandas **categorical** data type is ideal for storing categorical data. In a categorical variable, the levels of the variable are displayed as characters (such as "Female" and "Male") while the data remain stored as integer values (such as `0` and `1`); each level of the variable is associated with a specific integer value.

**a)** Run the following code to create the categorical variable `DM_factor` from the integer array `DM`. Note that while the `DM` variable is part of the `prevend_samp` dataframe, the variable `DM_factor` is not.

```python
DM_factor = pd.Categorical.from_codes(prevend_samp["DM"].astype(int), categories=["Absent", "Present"])
```

**b)** Run the `.describe()` function on both `DM_factor` and `DM`. Compare the output and comment on which one has interpretive meaning.

> [!success]- Answer
> Running `.describe()` on the categorical variable returns the number of individuals in each level of the variable; this is informative. Running `.describe()` on the integer array gives a numerical summary of the 0 and 1 values, which has no interpretive meaning since the 0 and 1 values represent levels of a categorical variable rather than numeric data.
>
> ```python
> print(pd.Series(DM_factor).describe())
> print(prevend_samp["DM"].describe())
> ```
>
> Output:
>
> ```text
> count        500
> unique         2
> top       Absent
> freq         467
> dtype: object
> count    500.000000
> mean       0.066000
> std        0.248531
> min        0.000000
> 25%        0.000000
> 50%        0.000000
> 75%        0.000000
> max        1.000000
> Name: DM, dtype: float64
> ```

**c)** Run the following code to overwrite the `DM` variable (in `prevend_samp`) with the categorical variable `DM_factor`. Confirm that the overwrite was successful by running `.describe()` on `DM`.

```python
# overwrite DM with DM_factor
prevend_samp["DM"] = DM_factor
```

> [!success]- Code
> ```python
> # overwrite DM with DM_factor
> prevend_samp["DM"] = DM_factor
>
> # confirm the new variable structure
> prevend_samp["DM"].value_counts()
> ```
>
> Output:
>
> ```text
> DM
> Absent     467
> Present     33
> Name: count, dtype: int64
> ```

**5.** Calculate mean BMI for diabetic individuals and individuals without diabetes.

> [!success]- Answer
> Mean BMI for diabetic individuals is 29.92 and mean BMI for individuals without diabetes is 26.69.
>
> ```python
> prevend_samp.groupby("DM", observed=True)["BMI"].mean()
> ```
>
> Output:
>
> ```text
> DM
> Absent     26.685800
> Present    29.918723
> Name: BMI, dtype: float64
> ```

**6.** Use a linear regression model to relate BMI and diabetes presence.

**a)** Using a residual plot and Q-Q plot, check the assumptions for linear regression. It is reasonable to assume that these observations are independent.

> [!success]- Answer
> Note how linearity is automatically satisfied for a categorical predictor variable; since the data are lined up at either of two points on the $x$-axis, the best fit line simply passes through the center of both groups. The variability in BMI is roughly constant between the groups; calculating the variance of BMI in each group can confirm this. The residuals are close to a normal distribution in the center, but there is deviation from normality in the upper tail.
>
> ```python
> model = smf.ols("BMI ~ DM", data=prevend_samp).fit()
>
> fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
> axes[0].scatter(model.fittedvalues, model.resid, s=12)
> axes[0].axhline(0, color="red", linestyle="--")
> axes[0].set(xlabel="Predicted BMI", ylabel="Residual")
> stats.probplot(model.resid, plot=axes[1])
> plt.tight_layout()
> plt.show()
>
> prevend_samp.groupby("DM", observed=True)["BMI"].var()
> ```
>
> ![Predicted BMI](images/lab-6-3-75.webp)
>
> Output:
>
> ```text
> DM
> Absent     20.094133
> Present    26.547785
> Name: BMI, dtype: float64
> ```

**b)** Write the equation of the least-squares line in terms of the variable names (e.g., *BMI*).

> [!success]- Answer
> $$\widehat{BMI} = 26.69 + 3.23(DMPresent)$$
>
> ```python
> model.params
> ```
>
> Output:
>
> ```text
> Intercept        26.685800
> DM[T.Present]     3.232923
> dtype: float64
> ```

**c)** Based on part b), solve for the two possible values of $\widehat{BMI}$ and interpret the values.

> [!success]- Answer
> The predictor variable can take on either `0` or `1`. When $DMPresent$ is 0, $\widehat{BMI}$ is 26.69; this is the estimated average BMI of non-diabetic individuals. When $DMPresent$ is 1, $\widehat{BMI}$ is 29.92; this is the estimated average BMI of diabetic individuals.
>
> ```python
> b0 = model.params["Intercept"]
> b1 = model.params["DM[T.Present]"]
>
> x = np.array([0, 1])
> b0 + b1 * x
> ```
>
> Output:
>
> ```text
> array([26.68580043, 29.91872337])
> ```
>
> Alternatively, use the `.predict()` function.
>
> ```python
> model_BMIvsDM = smf.ols("BMI ~ DM", data=prevend_samp).fit()
> print(model_BMIvsDM.predict({"DM": ["Absent"]}))
> print(model_BMIvsDM.predict({"DM": ["Present"]}))
> ```
>
> Output:
>
> ```text
> 0    26.6858
> dtype: float64
> 0    29.918723
> dtype: float64
> ```

**d)** Confirm that the numbers obtained in part c) match those from Question 5.

> [!success]- Answer
> The numbers from part c) are identical to the answers from Question 5.

### Inference in regression

Inference in a regression context is usually for the slope parameter, $\beta_1$. 

The null hypothesis in regression is most commonly a hypothesis of 'no association', similar to how the null hypothesis when testing for a difference of means is often one of 'no difference'. When two variables are not associated, plotting them against each other results in a cloud of points with no apparent trend; in this setting, the slope of a least-squares line equals 0. 

Thus, the hypotheses in regression can be written as:

- $H_0: \beta_1 = 0$, the $X$ and $Y$ variables are not associated
- $H_A: \beta_1 \neq 0$, the $X$ and $Y$ variables are associated

The $t$-statistic for a null hypothesis $H_0: \beta_1 = \beta_1^0$ has degrees of freedom $df = n - 2$, where $n$ is the number of ordered pairs in the dataset. The value $\beta_1^0$ equals 0 when the null hypothesis is one of no association.

$$t = \dfrac{b_1 - \beta_1^0}{\text{s.e.}(b_1)} = \dfrac{b_1}{\text{s.e.}(b_1)}$$

A 95% confidence interval for $\beta_1$ has the following formula, where $t^\star$ is the point on a $t$-distribution with $n - 2$ degrees of freedom and $\alpha/2$ area to the right.

$$b_1 \pm \left( t^\star \times \text{s.e.}(b_1) \right)$$

The formulas for calculating the standard error of $b_1$ (s.e.($b_1$)) are in Section 6.4 of *OpenIntro Biostatistics*. In practice, statistical software like Python is used to obtain $t$-statistics and $p$-values for linear models.

**7.** Carry out inference based on the linear model from Question 6.

> [!success]- Code
> ```python
> print(model_BMIvsDM.summary())
> ```
>
> Output:
>
> ```text
>                             OLS Regression Results
> ==============================================================================
> Dep. Variable:                    BMI   R-squared:                       0.031
> Model:                            OLS   Adj. R-squared:                  0.029
> Method:                 Least Squares   F-statistic:                     15.71
> Date:                Mon, 28 Dec 2026   Prob (F-statistic):           8.47e-05
> Time:                        14:16:41   Log-Likelihood:                -1463.7
> No. Observations:                 500   AIC:                             2931.
> Df Residuals:                     498   BIC:                             2940.
> Df Model:                           1
> Covariance Type:            nonrobust
> =================================================================================
>                     coef    std err          t      P>|t|      [0.025      0.975]
> ---------------------------------------------------------------------------------
> Intercept        26.6858      0.210    127.341      0.000      26.274      27.098
> DM[T.Present]     3.2329      0.816      3.963      0.000       1.630       4.836
> ==============================================================================
> Omnibus:                      233.163   Durbin-Watson:                   1.998
> Prob(Omnibus):                  0.000   Jarque-Bera (JB):             1870.257
> Skew:                           1.853   Prob(JB):                         0.00
> Kurtosis:                      11.720   Cond. No.                         4.05
> ==============================================================================
>
> Notes:
> [1] Standard Errors assume that the covariance matrix of the errors is correctly specified.
> ```

**a)** Conduct a formal hypothesis test of no association between BMI and diabetes presence using `prevend_samp`, at the $\alpha = 0.05$ significance level.
    
**i.** State the hypotheses.

> [!success]- Answer
> The null hypothesis is that BMI and diabetes presence are not associated, $H_0: \beta_1 = 0$. The alternative hypothesis is that BMI and diabetes presence are associated, $H_A: \beta_1 \neq 0$.

**ii.** Identify the relevant $t$-statistic and $p$-value from the output of the `.summary()` function.

```python
print(model_BMIvsDM.summary())
```

> [!success]- Answer
> The $t$-statistic of the slope coefficient is 3.96, with associated $p$-value of $8.47 \times 10^{-5}$.

**iii.** State a conclusion in the context of the data.

> [!success]- Answer
> Since $p < \alpha$, there is sufficient evidence to reject the null hypothesis in favor of the alternative that BMI and diabetes presence are associated. From the observed slope of 3.23, there is evidence of a positive association between BMI and diabetes; presence of diabetes is associated with a higher BMI of 3.23 units, on average.

**b)** Calculate and interpret the 95% confidence interval for the slope coefficient of the model.

> [!success]- Answer
> With 95% confidence, the interval (1.63, 4.84) captures the difference in average BMI between diabetic and non-diabetic individuals in the population. Note that since individuals selected for the PREVEND study were chosen on the basis of their urinary albumin excretion (which is associated with abnormalities in renal function), they are most likely not representative of the general population of adults in the Netherlands.
>
> ```python
> b1 = model_BMIvsDM.params["DM[T.Present]"]
> se_b1 = model_BMIvsDM.bse["DM[T.Present]"]
> n = prevend_samp["BMI"].count()
> t_star = stats.t.ppf(0.975, df=n - 2)
> m = t_star * se_b1
>
> b1 - m, b1 + m
> ```
>
> Output:
>
> ```text
> (np.float64(1.6302502156815688), np.float64(4.835595668517367))
> ```

**8.** Use `stats.ttest_ind()` to conduct a $t$-test for the difference in mean BMI between diabetic and non-diabetic individuals. Compare the results of inference based on the linear model to those based on a two-group test.

> [!success]- Answer
> The final conclusions are the same, although the $p$-value from the linear model is considerably smaller than the one from the two-group test. Since the estimated difference in means is the same, the different $p$-values arise from a difference in the associated standard error of the estimate; the standard error of the estimate is larger in the two-group test procedure. As expected, then, the confidence interval associated with the two-group test is wider than the one for the model slope coefficient.
>
> The sign of the $t$-statistic from the two-group test is negative, unlike the one from the linear model. Note that this is only reversed because for the two-group test, the difference is calculated as (non-diabetic BMI - diabetic BMI); the model slope specifically quantifies the difference *from* the non-diabetic BMI and so is positive. A difference in sign does not affect the $p$-value.
>
> The difference in $t$-statistics and $p$-values is due to a modeling assumption. Linear regression assumes constant variance between groups, while the two-sample $t$-test does not. When constant variance is assumed...
>
> - The standard error of the difference in means is no longer $\sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}$, as in formulas shown previously for calculating the $t$-statistic in an independent two-group test.
>
> - The $p$-value is calculated using a distribution with degrees of freedom $n - 2$, unlike for a two-group test, which uses the Satterthwaite approximation for degrees of freedom.
>
> It is possible to conduct a two-group $t$-test under the assumption that variance between groups is constant, as discussed in Section 5.3.5 of *Openintro Biostatistics*. The relevant output is shown below, and illustrates that once this assumption is in place, the $t$-statistic and $p$-value are identical to those from the linear model output.
>
> ```python
> absent = prevend_samp.loc[prevend_samp["DM"] == "Absent", "BMI"]
> present = prevend_samp.loc[prevend_samp["DM"] == "Present", "BMI"]
>
> # without assuming equal variances
> print(stats.ttest_ind(absent, present, equal_var=False))
>
> # assuming equal variances
> print(stats.ttest_ind(absent, present, equal_var=True))
> ```
>
> Output:
>
> ```text
> TtestResult(statistic=np.float64(-3.5117520535751736), pvalue=np.float64(0.0012324396349710782), df=np.float64(35.50765544611082))
> TtestResult(statistic=np.float64(-3.9632855969720966), pvalue=np.float64(8.473838251477233e-05), df=np.float64(498.0))
> ```

The following questions return to the investigation of RFFT score as a main response variable of interest in the PREVEND data.

**9.** The previous labs in this chapter have focused on exploring the association between RFFT score and age. The linear model with RFFT score as a response variable and age as a predictor was shown to reasonably satisfy the assumptions of linear regression.

**a)** Briefly discuss whether there is significant evidence of an association between RFFT score and age; be sure to report the relevant numerical evidence.

> [!success]- Answer
> There is highly significant evidence at the $\alpha = 0.05$ level that RFFT score and age are associated; $p < 0.0001$. An increase in age of one year is associated with a decrease in average RFFT score of 1.26 points.
>
> ```python
> model_RFFTvsAge = smf.ols("RFFT ~ Age", data=prevend_samp).fit()
> model_RFFTvsAge.summary().tables[1]
> ```
>
> Output:
>
> ```text
>                coef  std err        t  P>|t|   [0.025   0.975]
> Intercept  137.5497    5.016   27.421  0.000  127.694  147.405
> Age         -1.2614    0.090  -14.089  0.000   -1.437   -1.085
> ```

**b)** Compute and interpret the 99% confidence interval for the model slope.

```python
# compute a 99% confidence interval
model.conf_int(alpha=...)
```

> [!success]- Answer
> With 99% confidence, the interval (-1.49, -1.03) captures the average change in RFFT score associated with an increase in one year of age.
>
> ```python
> model_RFFTvsAge.conf_int(alpha=0.01)
> ```
>
> Output:
>
> ```text
>                     0           1
> Intercept  124.579291  150.520141
> Age         -1.492848   -1.029870
> ```

**10.** Use a linear regression model to relate BMI and gender (`Gender`).

**a)** Convert `Gender` to a categorical variable. In the original variable, males are coded as `0` and females are coded as `1`.

> [!success]- Code
> ```python
> prevend_samp["Gender"] = pd.Categorical.from_codes(prevend_samp["Gender"].astype(int),
>                                                    categories=["Male", "Female"])
> ```

**b)** Fit the model and interpret the model intercept and slope.

> [!success]- Answer
> The model intercept is 26.84; this is the estimated average BMI for males. The model slope is 0.116; thus, the estimated average BMI for females is $26.84 + 0.116 = 26.96.$
>
> ```python
> smf.ols("BMI ~ Gender", data=prevend_samp).fit().summary().tables[1]
> ```
>
> Output:
>
> ```text
>                      coef  std err       t  P>|t|  [0.025  0.975]
> Intercept         26.8445    0.283  95.017  0.000  26.289  27.400
> Gender[T.Female]   0.1164    0.412   0.282  0.778  -0.693   0.926
> ```

**c)** Evaluate whether gender is a significant predictor of BMI.

> [!success]- Answer
> Since $p = 0.77$, gender is not a significant predictor of BMI at the $\alpha = 0.05$. The observed difference in average BMI between males and females may well be due to random variation.

---

[← Lab 2: Understanding R²](6-2_r_squared.md) · [All labs](labs.md) · [Lab notes →](7-0_lab_notes.md)
