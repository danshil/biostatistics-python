# Categorical Predictors with Several Levels and Inference in Regression

[← Lab 2: Evaluating Model Fit](7-2_model_evaluation.md) · [All labs](labs.md) · [Lab 4: Interaction →](7-4_interaction.md)

*Chapter 7: Multiple linear regression*

**Topics:** Categorical predictors with several levels; Inference in multiple regression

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

This lab expands on the topics introduced in Chapter 6, Lab 3 (Categorical Predictors with Two Levels and Inference in Regression) by discussing categorical predictors with more than two levels and generalizing inference in regression to the setting where there are several slope parameters. 

The material in this lab corresponds to Sections 7.4 - 7.6 and 7.9 in *OpenIntro Biostatistics*.

### Introduction

*Categorical predictors with several levels*

Fitting a regression model with a categorical predictor that has several levels is analogous to comparing the means of several groups, where the groups are defined by the categorical variable. The equation of the regression line has intercept $b_0$, which equals the mean of one of the groups, and slopes $b_1, b_2, \dots, b_p$, where $p+1$ equals the number of groups and each slope $b_k$ for $k = 1, 2, \dots, p$ equals the difference in means between the reference group and group $k$.

*Inference in multiple regression*

The observed data $(y_i, x_{i1}, x_{i2}, \dots, x_{ip})$ for $i = 1, 2, \dots, n$ cases are assumed to have been randomly sampled from a population where the response variable $Y$ and $p$ explanatory variables $X_1, X_2, \dots, X_p$ follow a population model

$$Y = \beta_0 + \beta_1X_1 + \beta_2X_2 + \cdots + \beta_pX_p + \epsilon,$$

where $\epsilon \sim N(0, \sigma)$. Under this assumption, the intercept and slopes of the regression line, $b_0$ and $b_1, b_2, \dots, b_p$, are estimates of the population parameters $\beta_0$ and $\beta_1, \beta_2, \dots, \beta_p$.

In multiple regression, the coefficient $\beta_j$ of a predictor $X_j$ denotes the change in the response variable $Y$ associated with a one unit change in $X_j$ when the values of the other predictors are held constant.

Hypothesis tests and confidence intervals for regression population parameters have the same basic structure as tests and intervals about population means. Inference is usually done about the slope parameters, $\beta_1, \beta_2, \dots, \beta_p$. 

The $F$-statistic is used in an overall test of the model to assess whether the predictors in the model, considered as a group, are associated with the response.

### Categorical predictors with several levels

The variable `Education` in the PREVEND data indicates the highest level of education that an individual completed in the Dutch educational system: primary school, lower secondary school, higher secondary education, or university education. This following questions step through exploring the association between RFFT score (`RFFT`) and educational level (`Education`) in `prevend_samp`, a random sample of $n = 500$ individuals from the PREVEND data.

**1.** Load `prevend_samp` and convert `Education` to a categorical variable. The variable currently takes on values of either `0`, `1`, `2`, or `3`, where `0` denotes at most a primary school education, `1` a lower secondary school education, `2` a higher secondary education, and `3` a university education.

```python
# load the data
prevend_samp = load_data("prevend.samp")

# convert Education to a categorical variable
prevend_samp["Education"] = pd.Categorical.from_codes(prevend_samp["Education"].astype(int), categories=...)
```

> [!success]- Code
> ```python
> # load the data
> prevend_samp = load_data("prevend.samp")
>
> # convert Education to a categorical variable
> prevend_samp["Education"] = pd.Categorical.from_codes(
>     prevend_samp["Education"].astype(int),
>     categories=["Primary", "LowerSecond", "HigherSecond", "Univ"])
> ```

**2.** Identify how many individuals are in each level of `Education`.

> [!success]- Answer
> 51 individuals have completed at most primary school, 157 have completed at most lower secondary school, 134 have completed at most higher secondary school, and 158 have completed a university education.
>
> ```python
> prevend_samp["Education"].value_counts(sort=False)
> ```
>
> Output:
>
> ```text
> Education
> Primary          51
> LowerSecond     157
> HigherSecond    134
> Univ            158
> Name: count, dtype: int64
> ```

**3.** Create a plot that shows the association between RFFT score and educational level. Describe what you see.

> [!success]- Answer
> There is a positive association between RFFT score and educational level. Individuals who have completed a higher level of education have higher median RFFT score; for example, median RFFT in the primary school group is about 35, while median RFFT score among those who have completed a university degree is about 85. The variability in RFFT score seems equal between the groups. In the primary and lower secondary school groups, there are a few upper outliers indicating individuals who had unusually high RFFT scores relative to others in the same educational group.
>
> ```python
> prevend_samp.boxplot(column="RFFT", by="Education", grid=False, figsize=(6, 4.5))
> plt.suptitle("")
> plt.title("RFFT by Education in PREVEND (n = 500)")
> plt.xlabel("Educational Level")
> plt.ylabel("RFFT Score")
> plt.show()
> ```
>
> ![RFFT by Education in PREVEND (n = 500)](images/lab-7-3-88.webp)

**4.** Calculate mean RFFT score for each educational attainment group.

> [!success]- Answer
> Mean RFFT is 40.94 in the primary school group, 55.72 in the lower secondary school group, 73.07 in the higher secondary school group, and 85.91 in the university group.
>
> ```python
> prevend_samp.groupby("Education", observed=True)["RFFT"].mean()
> ```
>
> Output:
>
> ```text
> Education
> Primary         40.941176
> LowerSecond     55.719745
> HigherSecond    73.074627
> Univ            85.905063
> Name: RFFT, dtype: float64
> ```

**5.** Fit a linear regression model relating RFFT score and educational attainment.

> [!success]- Code
> ```python
> model_RFFTvsEdu = smf.ols("RFFT ~ Education", data=prevend_samp).fit()
> model_RFFTvsEdu.params
> ```
>
> Output:
>
> ```text
> Intercept                    40.941176
> Education[T.LowerSecond]     14.778569
> Education[T.HigherSecond]    32.133450
> Education[T.Univ]            44.963887
> dtype: float64
> ```

**a)** Write the equation of the least-squares line in terms of the variable names (e.g., *RFFT*).

> [!success]- Answer
> $$\widehat{RFFT} = 40.94 + 14.78(EduLowSec) + 32.13(EduHighSec) + 44.96(EduUniv)$$

**b)** Based on part a), solve for the four possible values of $\widehat{RFFT}$ and interpret the values.

> [!success]- Answer
> The values of the predictors can all be 0, or one predictor can be 1.
>
> When all predictors are 0, $\widehat{RFFT}$ is 40.94. This is the mean RFFT score in the primary school group.
>
> When $EduLowSec$ is 1, $\widehat{RFFT} = 40.94 + 14.78 = 55.72.$ This is the mean RFFT score in the lower secondary school group.
>
> When $EduHighSec$ is 1, $\widehat{RFFT} = 40.94 + 32.13 = 73.07.$ This is the mean RFFT score in the higher secondary school group.
>
> When $EduUniv$ is 1, $\widehat{RFFT} = 40.94 + 44.96 = 85.90.$ This is the mean RFFT score in the university group.

**c)** Confirm that the numbers obtained in part b) match those from Question 4.

> [!success]- Answer
> The numbers match, with a small rounding discrepancy (85.90 versus 85.91) for the mean RFFT score in the university group.

**d)** Using a residual plot and a Q-Q plot, check the assumptions for linear regression. It is reasonable to assume that these observations are independent. Why is it not necessary to check the linearity assumption for the predictors in this model?

> [!success]- Answer
> The plots show that the model fits the data reasonably well. The residuals are roughly constant across predicted RFFT score; although variability seems somewhat lower for individuals in the primary school group (on the left side of the plot), this may be an artifact from having relatively few individuals in this group. The residuals are approximately normal, with only small deviations from normality in the tails.
>
> Each predictor in the model can be thought of as a binary variable, since each represents a group being compared to the reference group. Linearity is automatically satisfied for binary variables.
>
> ```python
> fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.8))
> axes[0].scatter(model_RFFTvsEdu.fittedvalues, model_RFFTvsEdu.resid, s=14, alpha=0.6)
> axes[0].axhline(0, color="red", linestyle="--")
> axes[0].set(title="Residual Plot for RFFT vs Edu", xlabel="Predicted RFFT Score", ylabel="Residual")
> stats.probplot(model_RFFTvsEdu.resid, plot=axes[1])
> axes[1].set_title("Q-Q Plot for RFFT vs Edu")
> plt.tight_layout()
> plt.show()
> ```
>
> ![Residual Plot for RFFT vs Edu](images/lab-7-3-89.webp)

### Inference in regression

The $t$-statistic for a null hypothesis $H_0: \beta_k = \beta_k^0$ has degrees of freedom $df = n - p - 1$, where $n$ is the number of cases and $p$ is the number of predictors in the model. The value $\beta_k^0$ equals 0 when the null hypothesis is one of no association.

$$t = \dfrac{b_k - \beta_k^0}{\text{s.e.}(b_k)} = \dfrac{b_k}{\text{s.e.}(b_k)}$$

A 95% confidence interval for $\beta_k$ has the following formula, where $t^\star$ is the point on a $t$-distribution with $n - p - 1$ degrees of freedom and $\alpha/2$ area to the right.

$$b_k \pm \left( t^\star \times \text{s.e.}(b_k) \right)$$

The $F$-statistic in multiple regression is used to test hypotheses similar to those in ANOVA. The null hypothesis $H_0: \beta_1 = \beta_2 = \cdots = \beta_p = 0$ is tested against the alternative that at least one of the slope coefficients is not 0. A significant $p$-value for the $F$-statistic is evidence that the predictor variables in the model, when considered as a group, are associated with the response variable.

**6.** Carry out inference based on the linear model in Question 5.

> [!success]- Code
> ```python
> print(model_RFFTvsEdu.summary())
> ```
>
> Output:
>
> ```text
>                             OLS Regression Results
> ==============================================================================
> Dep. Variable:                   RFFT   R-squared:                       0.307
> Model:                            OLS   Adj. R-squared:                  0.303
> Method:                 Least Squares   F-statistic:                     73.30
> Date:                Mon, 28 Dec 2026   Prob (F-statistic):           2.95e-39
> Time:                        14:16:48   Log-Likelihood:                -2272.4
> No. Observations:                 500   AIC:                             4553.
> Df Residuals:                     496   BIC:                             4570.
> Df Model:                           3
> Covariance Type:            nonrobust
> =============================================================================================
>                                 coef    std err          t      P>|t|      [0.025      0.975]
> ---------------------------------------------------------------------------------------------
> Intercept                    40.9412      3.203     12.783      0.000      34.649      47.234
> Education[T.LowerSecond]     14.7786      3.686      4.009      0.000       7.536      22.021
> Education[T.HigherSecond]    32.1335      3.763      8.539      0.000      24.740      39.527
> Education[T.Univ]            44.9639      3.684     12.207      0.000      37.727      52.201
> ==============================================================================
> Omnibus:                        5.826   Durbin-Watson:                   2.051
> Prob(Omnibus):                  0.054   Jarque-Bera (JB):                5.171
> Skew:                           0.182   Prob(JB):                       0.0753
> Kurtosis:                       2.661   Cond. No.                         7.31
> ==============================================================================
>
> Notes:
> [1] Standard Errors assume that the covariance matrix of the errors is correctly specified.
> ```

**a)** Identify the $t$-statistics and $p$-values for each slope coefficient in the model. Interpret the $p$-values in the context of the data.

> [!success]- Answer
> The $t$-statistics and $p$-values for the slope coefficients $EduLowSec$, $EduHighSec$, and $EduUniv$ are 4.01 ($p < 0.0001$), 8.54 ($p < 0.0001$), and 12.21 ($p < 0.0001$). The three $p$-values are each smaller than $\alpha = 0.05$, indicating there is sufficient evidence to conclude that, for each group, the mean RFFT is significantly different from the mean RFFT for the baseline group, primary school education. In each case, the mean RFFT is higher than mean RFFT for individuals who completed at most a primary school education.

**b)** Calculate and interpret the 95% confidence interval for the slope coefficient of $X_3$, university education.

> [!success]- Answer
> The 95% confidence interval is (37.72, 52.20). We are 95% confident that the interval (37.72, 52.50) captures the amount by which mean RFFT score for individuals who have completed a university education is higher than mean RFFT score for those who have completed at most a primary school education.
>
> ```python
> model_RFFTvsEdu.conf_int(alpha=0.05)
> ```
>
> Output:
>
> ```text
>                                    0          1
> Intercept                  34.648633  47.233720
> Education[T.LowerSecond]    7.535743  22.021395
> Education[T.HigherSecond]  24.739787  39.527114
> Education[T.Univ]          37.726683  52.201091
> ```

**c)** From the $F$-statistic, determine whether there is evidence of a significant association between RFFT score and educational level.

> [!success]- Answer
> The $F$-statistic is 73.3, with an associated $p$-value that is less than 0.0001. There is sufficient evidence to conclude that as a group, these variables are associated with the response variable; i.e., there is evidence of a significant association between RFFT score and educational level.

**7.** Conduct ANOVA to compare mean RFFT score among the four educational levels. Compare the results of inference based on the linear model to those based on ANOVA. For comparison purposes, leave the $p$-values uncorrected.

> [!success]- Answer
> The $F$-statistic from ANOVA and from linear regression are the same (73.3). The null hypotheses that all the group means are equal (ANOVA) and that all the model slopes are equal to 0 (regression) are equivalent. Consider that each coefficient in the linear model is an estimate of the difference in mean RFFT for a particular educational level versus the baseline category. A significant $F$-statistic in regression indicates that at least one of the slope parameters does not equal 0; i.e., that at least one group mean is different from the mean of the reference category.
>
> Inference based on the linear model tests the differences in means for each group relative to the reference group. Thus, the $p$-values in the first column of the table produced by `.t_test_pairwise()` correspond to those from the regression approach, since these are for comparisons relative to the primary school group. The $p$-values provided by a summary of the regression model are unadjusted for multiple comparisons.
>
> For a more detailed discussion of the connection between ANOVA and regression, refer to Section 7.9 in *OpenIntro Biostatistics*.
>
> ```python
> # ANOVA
> print(sm.stats.anova_lm(model_RFFTvsEdu))
>
> # pairwise t-tests, without a correction
> print(model_RFFTvsEdu.t_test_pairwise("Education").result_frame["P>|t|"])
> ```
>
> Output:
>
> ```text
>               df      sum_sq       mean_sq          F        PR(>F)
> Education    3.0  115040.876  38346.958667  73.303816  2.953468e-39
> Residual   496.0  259469.322    523.123633        NaN           NaN
> LowerSecond-Primary         7.036170e-05
> HigherSecond-Primary        1.667868e-16
> Univ-Primary                3.774990e-30
> HigherSecond-LowerSecond    2.632288e-10
> Univ-LowerSecond            3.862083e-28
> Univ-HigherSecond           2.349983e-06
> Name: P>|t|, dtype: float64
> ```

**8.** Suppose that the linear model in Question 5 had been fit with the original version of `Education` that had not been converted to a categorical variable.

**a)** Load the `prevend_samp` data to return `Education` to its original coding as an integer array.

```python
# reload the data to clear the categorical coding
prevend_samp = load_data("prevend.samp")
```

> [!success]- Code
> ```python
> # reload the data, so that Education is numerical again
> prevend_samp = load_data("prevend.samp")
> smf.ols("RFFT ~ Education", data=prevend_samp).fit().params
> ```
>
> Output:
>
> ```text
> Intercept    41.148444
> Education    15.157706
> dtype: float64
> ```

**b)** Fit a linear model predicting RFFT from educational level without converting `Education` to a categorical variable. 
    
**i.** Interpret the slope coefficient of the model.

> [!success]- Answer
> According to this model, a one unit change in `Education` is associated with an increase in mean RFFT score of 15.16 points.

**ii.** What does this model imply about the change in mean RFFT between groups? Explain why this model is flawed.

> [!success]- Answer
> This model implies that the change in mean RFFT score associated with a one unit change in `Education` is necessarily equal regardless of the identity of the groups.
>
> This model is flawed because it is not reasonable to assume that the difference in mean RFFT score when comparing, for example, the primary school group to the lower secondary group, will be equal to the difference in mean RFFT score between the higher secondary group and the university group.
>
> Another point to be careful about with this model is that it would not provide consistent results if the numerical codes were altered. The numerical codes assigned to the groups are simply short-hand labels, and are assigned arbitrarily.

*Reanalyzing the PREVEND data*

The following questions return to examining the association between cognitive decline and statin use, after adjusting for potential confounders. 

In addition to age, there are two natural candidates for potential confounders: educational level and presence of cardiovascular disease (CVD). Individuals with more education tend to have higher incomes and consequently, better access to health care and medication; also, individuals with more education may be more comfortable with assessments like the RFFT. Individuals with cardiovascular disease are often prescribed statins to lower cholesterol; cardiovascular disease can lead to vascular dementia and cognitive decline.
  

**9.** Fit the multiple regression model relating RFFT (`RFFT`) with statin use (`Statin`), adjusting for the potential confounders age (`Age`), educational level (`Education`), and presence of CVD (`CVD`). The variable `CVD` is coded `0` if CVD is absent and `1` if CVD is present.

> [!success]- Code
> ```python
> # convert the variables to categorical
> prevend_samp["Education"] = pd.Categorical.from_codes(
>     prevend_samp["Education"].astype(int),
>     categories=["Primary", "LowerSecond", "HigherSecond", "Univ"])
> prevend_samp["Statin"] = pd.Categorical.from_codes(prevend_samp["Statin"].astype(int),
>                                                    categories=["NonUser", "User"])
> prevend_samp["CVD"] = pd.Categorical.from_codes(prevend_samp["CVD"].astype(int),
>                                                 categories=["Absent", "Present"])
>
> # fit the model
> model1 = smf.ols("RFFT ~ Statin + Age + Education + CVD", data=prevend_samp).fit()
> print(model1.summary())
> ```
>
> Output:
>
> ```text
>                             OLS Regression Results
> ==============================================================================
> Dep. Variable:                   RFFT   R-squared:                       0.435
> Model:                            OLS   Adj. R-squared:                  0.429
> Method:                 Least Squares   F-statistic:                     63.38
> Date:                Mon, 28 Dec 2026   Prob (F-statistic):           3.66e-58
> Time:                        14:16:48   Log-Likelihood:                -2221.2
> No. Observations:                 500   AIC:                             4456.
> Df Residuals:                     493   BIC:                             4486.
> Df Model:                           6
> Covariance Type:            nonrobust
> =============================================================================================
>                                 coef    std err          t      P>|t|      [0.025      0.975]
> ---------------------------------------------------------------------------------------------
> Intercept                    99.0351      6.330     15.645      0.000      86.598     111.472
> Statin[T.User]                4.6905      2.448      1.916      0.056      -0.119       9.500
> Education[T.LowerSecond]     10.0883      3.376      2.989      0.003       3.456      16.721
> Education[T.HigherSecond]    21.3015      3.578      5.954      0.000      14.272      28.331
> Education[T.Univ]            33.1246      3.547      9.339      0.000      26.155      40.094
> CVD[T.Present]               -7.5665      3.652     -2.072      0.039     -14.741      -0.392
> Age                          -0.9203      0.090    -10.179      0.000      -1.098      -0.743
> ==============================================================================
> Omnibus:                        6.002   Durbin-Watson:                   2.014
> Prob(Omnibus):                  0.050   Jarque-Bera (JB):                4.765
> Skew:                           0.138   Prob(JB):                       0.0923
> Kurtosis:                       2.609   Cond. No.                         466.
> ==============================================================================
>
> Notes:
> [1] Standard Errors assume that the covariance matrix of the errors is correctly specified.
> ```

**10.** Based on the model from Question 9, summarize the evidence for an association between statin use and decreased cognitive function.

> [!success]- Answer
> After adjusting for age, educational level, and the presence of cardiovascular disease, statin use is associated with a 4.7 point higher mean RFFT score (relative to non-use, when all other variables are held constant). The $p$-value for the slope coefficient is 0.056, which suggests moderate evidence of an association (significant at $\alpha = 0.10$, but not at $\alpha = 0.05$). These data do not support an association between statin use and decreased cognitive function.

**11.** Evaluate the fit of the model.

**a)** Assess the assumptions for linear regression.

> [!success]- Answer
> Linearity only needs to be checked with respect to age. There does not appear to be remaining non-linearity with respect to age once the model is fit; the residuals scatter evenly across the $y = 0$ line with no apparent pattern. The residual plot indicates that constant variability of the residuals is reasonable; there is only a slight increase in variability for lager predicted values. The normal probability plot shows that the residuals depart slightly from normality in the tails. Overall, the assumptions for linear regression are reasonably satisfied.
>
> ```python
> fig, axes = plt.subplots(1, 3, figsize=(12, 3.8))
> axes[0].scatter(prevend_samp["Age"], model1.resid, s=14, alpha=0.6)
> axes[0].axhline(0, color="red", linestyle="--")
> axes[0].set(title="Residual vs Age", xlabel="Age", ylabel="Residual")
> axes[1].scatter(model1.fittedvalues, model1.resid, s=14, alpha=0.6)
> axes[1].axhline(0, color="red", linestyle="--")
> axes[1].set(title="Residual Plot for Final Model", xlabel="Predicted RFFT Score", ylabel="Residual")
> stats.probplot(model1.resid, plot=axes[2])
> axes[2].set_title("Q-Q Plot for Final Model")
> plt.tight_layout()
> plt.show()
> ```
>
> ![Residual vs Age](images/lab-7-3-90.webp)

**b)** Comment on the $R^2$ and adjusted $R^2$ of the model. For comparison, the adjusted $R^2$ from the model including only age as a potential confounder is 0.282.

> [!success]- Answer
> The $R^2$ of the model is 0.436; the model explains 43.6% of the observed variability in RFFT score. The adjusted $R^2$ is 0.429; the additional predictors relative to the model with only age as a confounder increase the strength of the model enough to justify the additional complexity.

---

[← Lab 2: Evaluating Model Fit](7-2_model_evaluation.md) · [All labs](labs.md) · [Lab 4: Interaction →](7-4_interaction.md)
