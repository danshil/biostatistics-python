# Evaluating Model Fit

[← Lab 1: Introduction to Multiple Regression](7-1_intro_multiple.md) · [All labs](labs.md) · [Lab 3: Categorical Predictors with Several Levels and Inference in Regression →](7-3_categorical_inference.md)

*Chapter 7: Multiple linear regression*

**Topics:** Checking model assumptions; Using R² and adjusted R²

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

Methods for evaluating the fit of a multiple regression model are similar to those for a simple regression model. Residual plots become essential tools for checking modeling assumptions since it is not possible to make a two-dimensional plot of a response variable against several predictors simultaneously. This lab discusses the use of residual plots to check assumptions for multiple linear regression and introduces adjusted $R^2$.

The material in this lab corresponds to Section 7.3 of *OpenIntro Biostatistics*.

### Introduction

*Assumptions for multiple linear regression*

**1.** *Linearity*: For each predictor variable $x_i$, change in the predictor is linearly related to change in the response variable when the value of all other predictors is held constant.
  

**2.** *Constant variability*: The residuals have approximately constant variance.
  

**3.** *Independent observations*: Each set of observations $(y, x_1, x_2, \dots, x_p)$ is independent.
  

**4.** *Approximate normality of residuals*: The residuals are approximately normally distributed.

*Plots for checking assumptions*

The linearity assumption is assessed with respect to each predictor variable. For each predictor, examine a residual plot in which the values of the predictor variable are on the $x$-axis and the model residuals are on the $y$-axis. Any patterns or curvature are indicative of non-linearity, as in the residual plot for simple linear regression.

Since each case in a dataset has one residual value and one predicted (i.e., fitted) value, regardless of the number of predictors in the model, the constant variance assumption can still be assessed with the same method as for simple linear regression: examining a scatterplot of predicted values on the $x$-axis and residual values on the $y$-axis.

Normal probability plots can be used to check the normality of the residuals.

***R²* and adjusted *R²***

Adding a variable to a regression model always increases the value of $R^2$. The **adjusted $R^2$** imposes a penalty for including predictors that do not contribute much towards explaining observed variation in the response variable.

### RFFT, statin use, and age in the `prevend` data

The questions in this section use data from `prevend_samp`, a random sample of $n = 500$ individuals from the `prevend` dataset. Run the code shown below to load `prevend_samp` and convert the statin use variable into a categorical variable.

```python
# load the data
prevend_samp = load_data("prevend.samp")

# convert Statin to a categorical variable
prevend_samp["Statin"] = pd.Categorical.from_codes(prevend_samp["Statin"].astype(int),
                                                   categories=["NonUser", "User"])
```

**1.** Fit a multiple regression model predicting RFFT score from statin use and age. Check the assumptions for multiple linear regression.

> [!success]- Code
> ```python
> model1 = smf.ols("RFFT ~ Statin + Age", data=prevend_samp).fit()
> ```

**a)** Assess linearity with respect to age using a scatterplot with residual values on the $y$-axis and values of age on the $x$-axis. Is it necessary to assess linearity with respect to statin use?

> [!success]- Answer
> There are no apparent trends; the data scatter evenly above and below the horizontal line. There does not seem to be remaining nonlinearity with respect to age after the model is fit.
>
> It is not necessary to assess linearity with respect to statin use since statin use is measured as a categorical variable. A line drawn through two points (that is, the mean of the two groups defined by a binary variable) is necessarily linear.
>
> ```python
> plt.scatter(prevend_samp["Age"], model1.resid, s=10)
> plt.axhline(0, color="red", linestyle="--")
> plt.title("Residuals vs Age in PREVEND (n = 500)")
> plt.xlabel("Age (years)")
> plt.ylabel("Residual")
> plt.show()
> ```
>
> ![Residuals vs Age in PREVEND (n = 500)](images/lab-7-2-81.webp)

**b)** Assess whether the residuals have approximately constant variance.

> [!success]- Answer
> The variance of the residuals is somewhat smaller for lower predicted values of RFFT score, but this may simply be an artifact from observing few individuals with relatively low predicted scores. It seems reasonable to assume approximately constant variance.
>
> ```python
> plt.scatter(model1.fittedvalues, model1.resid, s=10)
> plt.axhline(0, color="red", linestyle="--")
> plt.title("Resid. vs Predicted RFFT in PREVEND (n = 500)")
> plt.xlabel("Predicted RFFT Score")
> plt.ylabel("Residual")
> plt.show()
> ```
>
> ![Resid. vs Predicted RFFT in PREVEND (n = 500)](images/lab-7-2-82.webp)

**c)** Is it reasonable to assume that each set of observations is independent of the others?

> [!success]- Answer
> As discussed in previous labs using the PREVEND data, it is reasonable to assume that the observations in this dataset are independent. The participants were recruited from a large city in the Netherlands for a study focusing on factors associated with renal and cardiovascular disease.

**d)** Assess whether the residuals are approximately normally distributed.

> [!success]- Answer
> The residuals are reasonably normally distributed, with only slight departures from normality in the tails.
>
> ```python
> stats.probplot(model1.resid, plot=plt)
> plt.title("Q-Q Plot of Residuals")
> plt.show()
> ```
>
> ![Q-Q Plot of Residuals](images/lab-7-2-83.webp)

**2.** How well does the model explain the variability in observed RFFT score?

> [!success]- Answer
> The $R^2$ is 0.285; the model explains 28.5% of the observed variation in RFFT score. The moderately low $R^2$ suggests that the model is missing other predictors of RFFT score.
>
> ```python
> model1.rsquared
> ```
>
> Output:
>
> ```text
> np.float64(0.2851628601352041)
> ```

The **adjusted $R^2$** is computed as

$$R^2_{adj} = 1 - \left( \dfrac{\text{Var}(e_i)}{\text{Var}(y_i)} \times \dfrac{n - 1}{n - p - 1} \right),$$

where $n$ is the number of cases and $p$ is the number of predictor variables.

**3.** Using the formula, calculate the adjusted $R^2$ for the multiple regression model predicting RFFT score from statin use and age.

```python
var_resid = ...
var_y = ...
n = ...
p = ...
print(1 - (var_resid / var_y) * ((n - 1) / (n - p - 1)))

# check the answer with the model's rsquared_adj
```

> [!success]- Answer
> The adjusted $R^2$ for the model is 0.282.
>
> ```python
> # from the formula
> var_resid = model1.resid.var()
> var_y = prevend_samp["RFFT"].var()
> n = len(prevend_samp)
> p = 2
> print(1 - (var_resid / var_y) * ((n - 1) / (n - p - 1)))
>
> # from the model
> print(model1.rsquared_adj)
> ```
>
> Output:
>
> ```text
> 0.2822862519264925
> 0.2822862519264926
> ```

**4.** In the previous lab, a multiple regression model was used to estimate the association between statin use and RFFT score while adjusting for age as a potential confounder. Suppose that instead, the goal was to build a model that effectively explains the observed variation in RFFT score; in other words, to build a predictive model for RFFT score. In such a setting, there is no primary predictor of interest.

The adjusted $R^2$ is useful as a statistic for comparing models to select a best predictive model. Model selection will be discussed in Chapter 7, Lab 5.
    
While $R^2$ increases with the addition of any predictor to a model, adjusted $R^2$ only increases substantially when a 'useful' predictor is added; that is, a predictor that contributes to explaining observed variation in the response.

**a)** Would you expect the adjusted $R^2$ for the multiple regression model to be very different from the adjusted $R^2$ for the simple regression model predicting RFFT score from age? Explain your answer.

> [!success]- Answer
> The multiple regression model shows that while age is strongly associated with RFFT score ($p < 0.0001$), statin use is not ($p = 0.74$). Thus, relative to a model that contains age, the multiple regression model that includes statin use will not explain much more variation in RFFT score. Thus, it is reasonable to expect that the adjusted $R^2$ values will not be very different.
>
> The adjusted $R^2$ of a model containing only age is actually slightly higher than the adjusted $R^2$ of the multiple regression model, at 0.284. If the goal is to build as simple a model as possible that predicts RFFT score well, the model with only age is preferable to the model with age and statin use.
>
> ```python
> model1.summary().tables[1]
> ```
>
> Output:
>
> ```text
>                     coef  std err        t  P>|t|   [0.025   0.975]
> Intercept       137.8822    5.122   26.919  0.000  127.819  147.946
> Statin[T.User]    0.8509    2.596    0.328  0.743   -4.249    5.951
> Age              -1.2710    0.094  -13.478  0.000   -1.456   -1.086
> ```
>
> ```python
> smf.ols("RFFT ~ Age", data=prevend_samp).fit().rsquared_adj
> ```
>
> Output:
>
> ```text
> np.float64(0.2835725849641467)
> ```

**b)** Would you expect the adjusted $R^2$ for the multiple regression model to be very different from the adjusted $R^2$ for the simple regression model predicting RFFT score from statin use? Explain your answer.

> [!success]- Answer
> Relative to a model that contains statin use, the multiple regression model that includes age will do much better at explaining variation in RFFT score. Thus, it is reasonable to expect that the adjusted $R^2$ value for the multiple regression model to be much higher. This is confirmed below; the adjusted $R^2$ of the model with only statin use as a predictor is 0.022, which is much lower than 0.282.
>
> Of the three models (statin use only, age only, statin use and age), a model with age as the single predictor of RFFT score most 'efficiently' predicts RFFT score.
>
> ```python
> smf.ols("RFFT ~ Statin", data=prevend_samp).fit().rsquared_adj
> ```
>
> Output:
>
> ```text
> np.float64(0.021937441981295547)
> ```

### Expenditures, race, and age in the `dds_discr` data

Recall that Chapter 1 introduced a case study examining the evidence for ethnic discrimination in the amount of financial support offered by the State of California to individuals with developmental disabilities. Although an initial look at the data suggested an association between expenditures and ethnicity (specifically between Hispanics and White non-Hispanics), further analysis suggested that age is a confounding variable for the relationship.

The amount of financial support provided to individuals is stored as the `expenditures` variable. The `age` variable records age in years and the `ethnicity` variable records ethnicity. The data in `dds_discr` represent a random sample of 1,000 individuals who receive financial support from the California Department of Developmental Services (out of a total population of 250,000).

**5.** Run the following code to load the `dds_discr` data and subset the data to include only observations from Hispanic and White non-Hispanic consumers.

```python
# load the data
dds_discr = load_data("dds.discr")

# keep only two of the ethnicities
dds_subset = dds_discr[dds_discr["ethnicity"].isin(["Hispanic", "White not Hispanic"])].copy()

# drop the category names that are no longer used
dds_subset["ethnicity"] = dds_subset["ethnicity"].cat.remove_unused_categories()
```

**6.** Fit a multiple regression model predicting expenditures from ethnicity and age using the data in `dds_subset` and write the equation of the linear model.

> [!success]- Answer
> $$\widehat{expenditures} = -3920.07 + 4489.61(ethnicity_{WhitenotHisp}) + 862.48(age)$$
>
> ```python
> model2 = smf.ols("expenditures ~ ethnicity + age", data=dds_subset).fit()
> model2.params
> ```
>
> Output:
>
> ```text
> Intercept                         -3920.061700
> ethnicity[T.White not Hispanic]    4489.612788
> age                                 862.482351
> dtype: float64
> ```

**7.** Evaluate the model fit.

**a)** Assess linearity with respect to age.

> [!success]- Answer
> The residuals clearly show a pattern, rather than random scatter about the $y = 0$ line. There is remaining nonlinearity with respect to age after the model is fit.
>
> ```python
> plt.scatter(dds_subset["age"], model2.resid, s=10)
> plt.axhline(0, color="red", linestyle="--")
> plt.title("Residuals vs Age in DDS Data")
> plt.xlabel("Age (years)")
> plt.ylabel("Residual")
> plt.show()
> ```
>
> ![Residuals vs Age in DDS Data](images/lab-7-2-84.webp)

**b)** Assess whether the residuals have approximately constant variance.

> [!success]- Answer
> The variance of the residuals is clearly not constant. It is also possible to see in this plot that in the middle range of predicted expenditures, the model consistently under-predicts, while in the upper and lower ranges, the model consistently over-predicts. This is a particularly serious issue with the model fit.
>
> Refer to the end of these solutions for a further look into why a linear model is not appropriate for modeling the relationship between expenditures, age, and ethnicity.

**c)** Is it reasonable to assume that each set of observations is independent of the others?

> [!success]- Answer
> Yes, it is reasonable to assume that the values in one set of observation do not influence the values in another set.

**d)** Assess whether the residuals are approximately normally distributed.

> [!success]- Answer
> The residuals show marked departures from normality, particularly in the upper tail. There are many more large residuals than expected if the residuals were normally distributed.

**e)** Overall, does a linear model seem appropriate for modeling the relationship between expenditures, ethnicity, and age?

> [!success]- Answer
> A linear regression model is not appropriate for these data.
>
> ```python
> fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.8))
> axes[0].scatter(model2.fittedvalues, model2.resid, s=10)
> axes[0].axhline(0, color="red", linestyle="--")
> axes[0].set(title="Resid. vs Predicted Exp. in DDS Data", xlabel="Predicted Expenditures", ylabel="Residual")
> stats.probplot(model2.resid, plot=axes[1])
> axes[1].set_title("Q-Q Plot of Residuals")
> plt.tight_layout()
> plt.show()
> ```
>
> ![Resid. vs Predicted Exp. in DDS Data](images/lab-7-2-85.webp)
>
> *Supplement to Question 7*
>
> The patterns in the plot of residuals versus age and plot of residual values are very similar; this is explained by the fact that the ordering of the age variable and the predicted expenditures is almost identical. It is not exactly identical because if there are several cases with the same age, the predicted values will vary a bit; also, at a given age, the predicted value will also depend on ethnicity (according to the linear model).
>
> The strange pattern in the first residual plot can be examined further by taking a closer look at the data, and making two plots of expenditures against age: one for ages under 21 and one for ages 21 and older. The scatterplots suggest that the coverage policy determining the amount of financial support differs drastically as individuals transition from adolescence to legal majority age. The plots highlight how the relationship between expenditures and age is certainly not linear, so any conclusions based on the linear model output for either the coefficient of age or ethnicity are unreliable.
>
> The plots also further support the conclusion from the initial exploratory approach used in Chapter 1—there does not seem to be a systematic difference in the amount of financial support granted to Hispanics versus White non-Hispanics, when adjusting for age. At any given age in the plots, there seems to an even spread of blue points (white non-Hispanics) and red points (Hispanics) across the range of expenditures at that age.
>
> ```python
> fig, axes = plt.subplots(1, 2, figsize=(10, 4.4))
> age_groups = {"0 - 21": dds_subset["age"] < 21, "21+": dds_subset["age"] >= 21}
>
> for ax, (label, rows) in zip(axes, age_groups.items()):
>     for ethnicity, color in [("White not Hispanic", "tab:blue"), ("Hispanic", "tab:red")]:
>         group = dds_subset[rows & (dds_subset["ethnicity"] == ethnicity)]
>         ax.scatter(group["age"], group["expenditures"], s=14, alpha=0.6, color=color, label=ethnicity)
>     ax.set(title=f"Expenditures vs Age in DDS ({label})", xlabel="Age (yrs)", ylabel="Expenditures")
> axes[0].legend()
> plt.tight_layout()
> plt.show()
> ```
>
> ![Age (yrs)](images/lab-7-2-86.webp)
>
> Consider, though, that the relationship between expenditures and age does appear approximately linear for individuals under 18 and for individuals above 21; it may also be approximately linear in the 18-21 age group. The following residual plots are for models predicting expenditures from age and ethnicity, considering only the individuals in a particular age group at a time: under 18 years, between 18 and 21 years (inclusive), and above 21 years.
>
> ```python
> # fit a separate model in each age group
> model_younger = smf.ols("expenditures ~ age + ethnicity", data=dds_subset[dds_subset["age"] < 18]).fit()
> model_middle = smf.ols("expenditures ~ age + ethnicity",
>                        data=dds_subset[(dds_subset["age"] >= 18) & (dds_subset["age"] < 21)]).fit()
> model_older = smf.ols("expenditures ~ age + ethnicity", data=dds_subset[dds_subset["age"] > 21]).fit()
>
> fig, axes = plt.subplots(3, 2, figsize=(9.5, 11))
> models = {"<18": model_younger, "[18, 21]": model_middle, "22+": model_older}
> for (ax_resid, ax_qq), (label, model) in zip(axes, models.items()):
>     ax_resid.scatter(model.fittedvalues, model.resid, s=14)
>     ax_resid.axhline(0, color="red", linestyle="--")
>     ax_resid.set(title=f"Resid vs Pred. Exp. in DDS, {label}", xlabel="Pred. Expenditures", ylabel="Residual")
>     stats.probplot(model.resid, plot=ax_qq)
>     ax_qq.set_title(f"Q-Q of Residuals in DDS, {label}")
> plt.tight_layout()
> plt.show()
> ```
>
> ![Pred. Expenditures](images/lab-7-2-87.webp)
>
> The residual plots indicate that linear regression is appropriate when applied to specific age cohorts at a time. The following tables show the results of $t$-tests for the model coefficients, showing the regression summary output for the model fit to the youngest participants, the participants in the 18-21 range, and the older participants.
>
> The `tables[1]` part of a model's `.summary()` contains only the coefficients.
>
> Inference drawn from these models supports the idea that after adjusting for age, there is not evidence of an association between expenditures and ethnicity. In other words, these data are not indicative of ethnic discrimination against Hispanics by the California DDS.
>
> ```python
> for label, model in models.items():
>     print(label)
>     print(model.summary().tables[1])
> ```
>
> Output:
>
> ```text
> <18
> ===================================================================================================
>                                       coef    std err          t      P>|t|      [0.025      0.975]
> ---------------------------------------------------------------------------------------------------
> Intercept                         719.9897    126.290      5.701      0.000     471.650     968.330
> ethnicity[T.White not Hispanic]   -70.3714    103.221     -0.682      0.496    -273.348     132.605
> age                               199.8215     10.320     19.363      0.000     179.529     220.114
> ===================================================================================================
> [18, 21]
> ===================================================================================================
>                                       coef    std err          t      P>|t|      [0.025      0.975]
> ---------------------------------------------------------------------------------------------------
> Intercept                        1.387e+04   6661.362      2.082      0.040     663.081    2.71e+04
> ethnicity[T.White not Hispanic]   -19.3248    566.932     -0.034      0.973   -1143.201    1104.551
> age                              -198.5316    347.586     -0.571      0.569    -887.581     490.518
> ===================================================================================================
> 22+
> ===================================================================================================
>                                       coef    std err          t      P>|t|      [0.025      0.975]
> ---------------------------------------------------------------------------------------------------
> Intercept                        3.254e+04   1105.150     29.443      0.000    3.04e+04    3.47e+04
> ethnicity[T.White not Hispanic] -1064.8352    898.935     -1.185      0.237   -2835.085     705.415
> age                               305.0978     18.859     16.178      0.000     267.960     342.236
> ===================================================================================================
> ```

---

[← Lab 1: Introduction to Multiple Regression](7-1_intro_multiple.md) · [All labs](labs.md) · [Lab 3: Categorical Predictors with Several Levels and Inference in Regression →](7-3_categorical_inference.md)
