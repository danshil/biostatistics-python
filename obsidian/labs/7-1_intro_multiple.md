# Introduction to Multiple Regression

[← Lab notes](7-0_lab_notes.md) · [All labs](labs.md) · [Lab 2: Evaluating Model Fit →](7-2_model_evaluation.md)

*Chapter 7: Multiple linear regression*

**Topics:** Adjusting for a potential confounder; Fitting and interpreting a model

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

In most practical settings, more than one explanatory variable is likely to be associated with a response. Multiple linear regression is an extension of simple linear regression that allows for more than one predictor variable in a linear model. As with simple linear regression, the response variable must be numerical, but the predictor variables can be either numerical or categorical. 

The statistical model estimating the linear relationship between a response variable $y$ and predictors $x_1, x_2, \dots, x_p$ is based on

$$y = b_0 + b_1x_1 + b_2x_2 + \cdots + b_px_p.$$

There are several applications of multiple regression. One of the most common applications in a clinical setting is estimating an association between a response variable and primary predictor of interest while adjusting for possible confounding variables.

This lab introduces the multiple regression model by examining the possible association between cognitive function and the use of statins after adjusting for a potential confounder.

The material in this lab corresponds to Sections 7.1 and 7.2 of *OpenIntro Biostatistics*.

### Background information

Statins are a class of drug widely used to lower cholesterol. Research suggests that adults with elevated low density lipoprotein (LDL) cholesterol may be at risk for adverse cardiovascular events. A set of guidelines released in 2013 recommended statin therapy in individuals who are at high risk of adverse cardiovascular events, including individuals with Type II diabetes and moderately high LDL and non-diabetic individuals with atherosclerotic cardiovascular disease and high LDL. If these guidelines were to be followed, almost half of Americans ages 40 to 75 and nearly all men over 60 would be prescribed a statin.

However, some physicians have raised the question of whether treatment with a statin might be associated with an increased risk of cognitive decline.

The goal of this lab is to examine the association between cognitive decline and statin use, after adjusting for a potential confounder. 

This lab uses data from the Prevention of REnal and Vascular END-stage Disease (PREVEND) study. (These data were introduced in Chapter 6, Lab 1 (Examining Scatterplots).) Clinical and demographic data for 4,095 individuals are stored in the `prevend` dataset. 

### Adjusting for a confounder

Recall that the Chapter 6 labs explored the association between cognitive function and age. Cognitive function in the PREVEND study was measured with the Ruff Figural Fluency Test (RFFT). Scores on the RFFT range from 0 to 175 points, where higher scores are indicative of better cognitive function. An analysis of the relationship between age and RFFT score showed evidence of a negative association between cognitive function and age; older individuals tend to have lower mean RFFT score than younger individuals.

The questions in this lab use data from a random sample of $n = 500$ individuals from the `prevend` dataset; the sample is stored as `prevend_samp`.

**1.** In the following scatterplot, statin users are represented with red points, while participants not using statins are shown as blue points.

Examine the scatterplot and describe what you see regarding the relationship between RFFT score, age, and statin use.

> [!success]- Answer
> It is clear that age and statin use are associated, with statin use becoming more common as age increases; the red points are more prevalent on the right side of the plot than the left.
>
> It is also clear that age is associated with lower RFFT scores; ignoring the colors, the point cloud drifts down and to the right.
>
> A closer inspection of the plot suggests that for ages in relatively small ranges (e.g., ages 50-60 years), statin use may not be strongly associated with RFFT score—there are approximately as many red dots with low RFFT scores as with high RFFT scores in a given age range. In other words, for participants with similar ages, statin use may not be associated with RFFT.

```python
prevend_samp = load_data("prevend.samp")

# plot RFFT against age, with statin users in red
statin_use = prevend_samp["Statin"] == 1
plt.figure(figsize=(8, 4.8))
plt.scatter(prevend_samp.loc[~statin_use, "Age"], prevend_samp.loc[~statin_use, "RFFT"],
            alpha=0.5, label="Non-user")
plt.scatter(prevend_samp.loc[statin_use, "Age"], prevend_samp.loc[statin_use, "RFFT"],
            alpha=0.5, color="tab:red", label="User")
for age in [40, 50, 60, 70, 80]:
    plt.axvline(age, color="black", linestyle="--", linewidth=0.8)
plt.title("RFFT Score versus Age (n = 500)")
plt.xlabel("Age (yrs)")
plt.ylabel("RFFT Score")
plt.legend(title="Statin use")
plt.show()
```

![RFFT Score versus Age (n = 500)](images/lab-7-1-78.webp)

**2.** Explore the relationship between RFFT score and statin use with the data in `prevend_samp`. 

**a)** Statin use is coded as an integer array, where `0` represents a non-user and `1` represents a user. Convert the variable `Statin` into a categorical variable, with levels `NonUser` and `User`.

```python
# convert Statin to a categorical variable
prevend_samp["Statin"] = pd.Categorical.from_codes(prevend_samp["Statin"].astype(int), categories=...)
```

> [!success]- Code
> ```python
> # convert Statin to a categorical variable
> prevend_samp["Statin"] = pd.Categorical.from_codes(prevend_samp["Statin"].astype(int),
>                                                    categories=["NonUser", "User"])
> ```

**b)** Create a plot showing the association between RFFT score and statin use. Describe what you see.

> [!success]- Answer
> Median RFFT score is higher in statin non-users than statin-users, by about 10 points. RFFT score is more variable in non-users than users; the IQR for non-users spans about 50 - 90 points, while the IQR for users spans about 50 - 70 points.
>
> ```python
> prevend_samp.boxplot(column="RFFT", by="Statin", grid=False, figsize=(4.5, 4))
> plt.suptitle("")
> plt.title("RFFT Score by Statin Use")
> plt.show()
> ```
>
> ![RFFT Score by Statin Use](images/lab-7-1-79.webp)

**c)** Fit a simple regression model and interpret the slope coefficient.

> [!success]- Answer
> The slope coefficient is -10.05; statin users have a mean RFFT score that is 10 points lower than that of non-users.
>
> ```python
> smf.ols("RFFT ~ Statin", data=prevend_samp).fit().params
> ```
>
> Output:
>
> ```text
> Intercept         70.714286
> Statin[T.User]   -10.053416
> dtype: float64
> ```

**d)** Discuss whether the model from part c) is sufficient for understanding whether statin use is associated with decreased cognitive ability.

> [!success]- Answer
> The model is not sufficient for understanding whether statin use is associated with decreased cognitive ability, because it does not account for age as a potential confounder. The observed association may simply reflect the underlying association between age and statin use (statin users tend to be older) and between age and RFFT score (older individuals tend to have lower RFFT scores).

**3.** Age is a potential confounder for the relationship between statin use and cognitive function. If older participants tend to use statins, and higher age is associated with lower cognitive ability, perhaps the observed negative association between cognitive ability and statin use is primarily driven by age.

**a)** Subset the participants in `prevend_samp` by age to create three age cohorts:
    
- `youngest`: individuals with age < 50 years
- `younger`: individuals with age $\geq 50$ years and < 60 years
- `older`: individuals with age $\geq 60$ years

```python
# create the youngest subset
youngest = prevend_samp[prevend_samp["Age"] < 50]

# create the younger subset

# create the older subset
```

> [!success]- Code
> ```python
> youngest = prevend_samp[prevend_samp["Age"] < 50]
> younger = prevend_samp[(prevend_samp["Age"] >= 50) & (prevend_samp["Age"] < 60)]
> older = prevend_samp[prevend_samp["Age"] >= 60]
> ```

**b)** For each age cohort, create a plot showing the association between RFFT score and statin use. Compare these plots to each other and to the plot from Question 2, part b). Does the nature of the association between RFFT score and statin use seem to differ depending on age?

> [!success]- Answer
> Yes, the nature of the association between RFFT score and statin use seem to differ depending on age. In the `younger` and `older` age cohorts, median RFFT score between statin users and non-users seem fairly similar. In the `older` cohort, median RFFT is higher in the statin users, while in the `younger` cohort, median RFFT is higher in the non-users.
>
> The plot for the `youngest` group looks most similar to the plot from part b), which showed a larger difference between median RFFT score. This more pronounced difference is a consequence of the small number of statin users under age 50; there are only 15 statin users to 171 non-users in the `youngest` group. From the initial scatterplot, about a third of statin users under age 50 have RFFT scores above 70. It is likely that if more observations on statin users were available in this age range, the difference in median RFFT score would look more like that observed in the other two age cohorts.
>
> Not shown in these solutions, but this is indeed the case if `prevend` rather than `prevend_samp` is subsetted.
>
> ```python
> fig, axes = plt.subplots(1, 3, figsize=(10, 3.8), sharey=True)
> groups = {"Ages < 50": youngest, "Ages 50 - 60": younger, "Ages >= 60": older}
>
> for ax, (title, group) in zip(axes, groups.items()):
>     group.boxplot(column="RFFT", by="Statin", ax=ax, grid=False)
>     ax.set_title(f"RFFT vs Statin, {title}")
>     print(title, group["Statin"].value_counts(sort=False).to_dict())
>     plt.suptitle("")
> fig.suptitle("")
> plt.show()
> ```
>
> Output:
>
> ```text
> Ages < 50 {'NonUser': 171, 'User': 15}
> Ages 50 - 60 {'NonUser': 108, 'User': 40}
> Ages >= 60 {'NonUser': 106, 'User': 60}
> ```
>
> ![output of the code above](images/lab-7-1-80.webp)

### Fitting and interpreting a model

**4.** Fit a multiple regression model for predicting RFFT score from statin use and age.

> [!success]- Code
> ```python
> model_RFFTvsStatinAge = smf.ols("RFFT ~ Statin + Age", data=prevend_samp).fit()
> model_RFFTvsStatinAge.params
> ```
>
> Output:
>
> ```text
> Intercept         137.882219
> Statin[T.User]      0.850870
> Age                -1.270995
> dtype: float64
> ```

**a)** Write the equation of the linear model.

> [!success]- Answer
> $$\widehat{RFFT} = 137.88 + 0.85(StatinUser) - 1.27(Age)$$

**b)** Interpret the slope coefficient for statin use. Compare the coefficient to the one from the simple regression model between RFFT score and statin use.

> [!success]- Answer
> The use of statins is associated with a mean RFFT score that is higher by 0.85 points, when age is held constant; i.e., comparing two individuals of the same age. In the simple regression model, the slope coefficient was -10.05, indicating a negative association between RFFT score and statin use.

**c)** Interpret the slope coefficient for age.

> [!success]- Answer
> A one year increase in age is associated with a decrease in mean RFFT score of 1.27 points, when statin use is held constant; i.e., in terms of comparing two individuals who are either both statin users or both statin non-users.

**d)** Make predictions.
    
**i.** How does the predicted mean RFFT score for a 65-year-old individual using statins compare to that of an individual of the same age who is not using statins?

> [!success]- Answer
> If two individuals are the same age, then the difference in their predicted mean RFFT score is directly given by the value of the slope coefficient for statin use. According to the model, the statin user has a predicted mean RFFT score higher than the non-user by 0.85 points.

**ii.** How does the predicted mean RFFT score for a 50-year-old individual compare to that of a 60-year-old individual, if they both use statins?

> [!success]- Answer
> For two individuals that have the same statin use status (either both users or both non-users), the difference in their predicted mean RFFT score is indicated by the slope coefficient for age. A one year increase in age is associated with a lower mean RFFT score by 1.27 points; thus, a ten-year difference in age is associated with a 10(1.27) = 12.7 difference in predicted RFFT score, with the predicted mean score of the 60-year-old being 12.7 points lower than the 50-year-old's.

**iii.** How does the predicted mean RFFT score for a 70-year-old individual who uses statins compare to that of a 50-year-old individual who does not use statins?

> [!success]- Answer
> The predicted mean RFFT score for a 70-year-old individual who uses statins is lower (49.76) than that for a 50-year-old individual who does not use statins (75.18).
>
> ```python
> # using predict()
> print(model_RFFTvsStatinAge.predict({"Statin": ["User"], "Age": [70]}))
> print(model_RFFTvsStatinAge.predict({"Statin": ["NonUser"], "Age": [50]}))
>
> # from the model equation
> b0 = 137.8822
> b1 = 0.8509
> b2 = -1.271
> x1 = np.array([1, 0])
> x2 = np.array([70, 50])
> y = b0 + (b1 * x1) + (b2 * x2)
> print(y)
> ```
>
> Output:
>
> ```text
> 0    49.763473
> dtype: float64
> 0    74.332493
> dtype: float64
> [49.7631 74.3322]
> ```

**e)** As in simple linear regression, inferences can be made about the slope parameters estimated by the model slope coefficients. (Inference in multiple regression will be introduced formally in Chapter 7, Lab 3.) Based on the multiple regression model, is there a statistically significant association between RFFT score and statin use?

> [!success]- Answer
> The $p$-value associated with the slope coefficient for statin use in the model adjusting for age is 0.743. The large $p$-value indicates the data are consistent with the null hypothesis of no association between RFFT score and statin use after adjusting for age.
>
> ```python
> print(model_RFFTvsStatinAge.summary())
> ```
>
> Output:
>
> ```text
>                             OLS Regression Results
> ==============================================================================
> Dep. Variable:                   RFFT   R-squared:                       0.285
> Model:                            OLS   Adj. R-squared:                  0.282
> Method:                 Least Squares   F-statistic:                     99.13
> Date:                Mon, 28 Dec 2026   Prob (F-statistic):           5.89e-37
> Time:                        14:16:45   Log-Likelihood:                -2280.2
> No. Observations:                 500   AIC:                             4566.
> Df Residuals:                     497   BIC:                             4579.
> Df Model:                           2
> Covariance Type:            nonrobust
> ==================================================================================
>                      coef    std err          t      P>|t|      [0.025      0.975]
> ----------------------------------------------------------------------------------
> Intercept        137.8822      5.122     26.919      0.000     127.819     147.946
> Statin[T.User]     0.8509      2.596      0.328      0.743      -4.249       5.951
> Age               -1.2710      0.094    -13.478      0.000      -1.456      -1.086
> ==============================================================================
> Omnibus:                        7.671   Durbin-Watson:                   1.951
> Prob(Omnibus):                  0.022   Jarque-Bera (JB):                5.130
> Skew:                           0.089   Prob(JB):                       0.0769
> Kurtosis:                       2.537   Cond. No.                         278.
> ==============================================================================
>
> Notes:
> [1] Standard Errors assume that the covariance matrix of the errors is correctly specified.
> ```

**f)** In a clinical setting, the interpretive focus lies on reporting the nature of the association between the primary predictor and the response, while specifying which potential confounders have been adjusted for. Briefly respond to a clinician who is concerned about a possible association between statin use and decreased cognitive function, based on the analyses conducted in this lab.

> [!success]- Answer
> Although the use of statins appeared to be associated with lower RFFT score when no adjustment was made for possible confounders, statin use is not significantly associated with RFFT score in a model that adjusts for age. After adjusting for age, the estimated difference in mean RFFT score between statin users and non-users is 0.85 points; there is a 74% chance of observing such a difference if there is no difference between mean RFFT score in the population of statin users and non-users.

**g)** Can the results of this study be used to conclude that as one ages, one's cognitive function (as measured by RFFT) declines?

> [!success]- Answer
> No, it would be inappropriate to conclude from this study that as one ages, one's cognitive function declines. The study was a cross-sectional study, in which all variables were measured at a single point in time. While the results of the study support the conclusion that older individuals tend to have lower RFFT scores, they cannot be used to conclude that scores decline with age because there were no repeated measurements of RFFT as individuals aged.
>
> For example, there may be a 'cohort effect'. It may be the case that younger participants have more post-secondary school education or better health practices, and that this cohort effect is driving the observed association between RFFT score and age.

---

[← Lab notes](7-0_lab_notes.md) · [All labs](labs.md) · [Lab 2: Evaluating Model Fit →](7-2_model_evaluation.md)
