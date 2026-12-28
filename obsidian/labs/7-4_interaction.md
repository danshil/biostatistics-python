# Interaction

[← Lab 3: Categorical Predictors with Several Levels and Inference in Regression](7-3_categorical_inference.md) · [All labs](labs.md) · [Lab 5: Model Selection for Explanatory Models →](7-5_explanatory_selection.md)

*Chapter 7: Multiple linear regression*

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

This lab introduces the concept of a statistical interaction, specifically in the case of an interaction between a categorical predictor and a numerical predictor.

The material in this lab corresponds to Section 7.7 in *OpenIntro Biostatistics*.

### Introduction

An important implicit assumption in the multiple regression model

$$y = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \cdots + \beta_p x_p + \epsilon$$

is that when one of the predictor variables $x_j$ changes by 1 unit and the values of the other variables remain constant, the predicted response changes by $\beta_j$, regardless of the values of the other variables.

A statistical **interaction** occurs when this is assumption is not true, such that the effect of one explanatory variable $x_j$ with the response depends on the particular value(s) of one or more other explanatory variables.

This course specifically examines interaction in a two-variable setting, where one of the predictors is categorical and the other is numerical. Interaction effects between two numerical variables and between more than two variables can be complicated to interpret. A more complete treatment of interaction is best left to a specialized regression course.

Interaction is best understood through considering a specific example. This lab introduces the concept of interaction using a sample from the NHANES data. (The NHANES data were introduced in Chapter 1, Lab 1 (Introduction to Data). The data can be treated as a simple random sample from the American population.) 

### Interaction with NHANES

The NHANES collected information about various demographic and health variables for each participant, including total cholesterol level in mmol/L (`TotChol`), age in years (`Age`), and diabetes status (`Diabetes`, coded as either `No` or `Yes`).

The following set of questions step through exploring the association of total cholesterol with age and diabetes status, using `nhanes_samp_adult_500`, a sample of $n = 500$ adults from the larger NHANES dataset.

**1.** Load `nhanes_samp_adult_500`. Fit a linear model for predicting total cholesterol level from age and diabetes status.

```python
# load the data
nhanes_samp_adult_500 = load_data("nhanes.samp.adult.500")

# fit the model
```

> [!success]- Code
> ```python
> # load the data
> nhanes_samp_adult_500 = load_data("nhanes.samp.adult.500")
>
> # fit the model
> model_TotCholvsAgeDiabetes = smf.ols("TotChol ~ Age + Diabetes", data=nhanes_samp_adult_500).fit()
> model_TotCholvsAgeDiabetes.params
> ```
>
> Output:
>
> ```text
> Intercept          4.800011
> Diabetes[T.Yes]   -0.317666
> Age                0.007492
> dtype: float64
> ```

**a)** Write the model equation in terms of the variable names.

> [!success]- Answer
> $$\widehat{TotChol} = 4.80 + 0.0075(Age) - 0.32(DiabetesYes)$$

**b)** Interpret the coefficients of the model, including the intercept.

> [!success]- Answer
> The coefficient for age indicates that a one year increase in age is associated with an increase in predicted mean total cholesterol of 0.0075 mmol/L, assuming diabetes status is held constant. The coefficient for diabetes indicates that diabetics have an average total cholesterol that is 0.32 mmol/L than non-diabetic individuals, assuming age is held constant.
>
> The intercept for the model represents an individual of age 0 years who is not diabetic; the intercept does not have interpretive value because the model specifically uses data for adults (minimum age of 21 years).

**c)** Make predictions.
    
**i.** How does the predicted mean total cholesterol for a 60-year-old individual compare to that of a 50-year-old individual, if both are diabetic?

> [!success]- Answer
> If both individuals have diabetes, then the change in predicted total cholesterol level can be determined directly from the coefficient for age. An increase in one year of age is associated with a 0.0075 increase in predicted mean total cholesterol; thus, an increase in ten years is associated with $(10)(0.0075) = 0.075$ mmol/L increase in predicted total cholesterol.

**ii.** How does the predicted mean total cholesterol for a 60-year-old individual compare to that of a 50-year-old individual, if both are not diabetic?

> [!success]- Answer
> The calculation from part i. does not differ if both individuals are non-diabetic. According to the model, the relationship between age and total cholesterol remains the same regardless of diabetes status as long as diabetes status is held constant.

**d)** Based on the model equation from part a), write two separate model equations: one for diabetic individuals and one for non-diabetic individuals.

> [!success]- Answer
> For non-diabetics (`DiabetesYes = 0`), the model equation is $\widehat{TotChol} = 4.80 + 0.0075(Age) - 0.32(0) = 4.80 + 0.0075(Age).$
>
> For diabetics (`DiabetesYes = 1`), the model equation is $\widehat{TotChol} = 4.80 + 0.0075(Age) - 0.32(1) = 4.48 + 0.0075(Age).$

**e)** Make a scatterplot of total cholesterol versus age and plot the two models from part d). Describe what you see; compare the models.

```python
# define a logical variable for diabetes
diabetic = nhanes_samp_adult_500["Diabetes"] == "Yes"

def plot_points(ax, rows, color, label):
    group = nhanes_samp_adult_500[rows]
    ax.scatter(group["Age"], group["TotChol"], s=20, alpha=0.5, color=color, label=label)
    ax.set(xlabel="Age (yrs)", ylabel="Total Cholesterol (mmol/L)")

fig, ax = plt.subplots(figsize=(8, 5))
plot_points(ax, ~diabetic, "tab:blue", "Non-diabetic")
plot_points(ax, diabetic, "tab:red", "Diabetic")

# plot the models with ax.axline()

ax.legend()
plt.show()
```

> [!success]- Answer
> The least-squares lines are parallel, with the same slope and different intercepts. While predicted mean total cholesterol is higher overall in non-diabetics (as indicated by the larger intercept), the rate of change in predicted mean total cholesterol by age is equal for diabetics and non-diabetics.
>
> ```python
> diabetic = nhanes_samp_adult_500["Diabetes"] == "Yes"
> b = model_TotCholvsAgeDiabetes.params
>
>
> def plot_points(ax, rows, color, label):
>     group = nhanes_samp_adult_500[rows]
>     ax.scatter(group["Age"], group["TotChol"], s=20, alpha=0.5, color=color, label=label)
>     ax.set(xlabel="Age (yrs)", ylabel="Total Cholesterol (mmol/L)")
>
>
> fig, ax = plt.subplots(figsize=(8, 5))
> plot_points(ax, ~diabetic, "tab:blue", "Non-diabetic")
> plot_points(ax, diabetic, "tab:red", "Diabetic")
> ax.axline((50, b["Intercept"] + b["Age"] * 50), slope=b["Age"], color="blue", linewidth=2.5)
> ax.axline((50, b["Intercept"] + b["Diabetes[T.Yes]"] + b["Age"] * 50), slope=b["Age"], color="red", linewidth=2.5)
> ax.set_title("Cholesterol vs Age in NHANES (n = 500)")
> ax.legend()
> plt.show()
> ```
>
> ![Age (yrs)](images/lab-7-4-91.webp)

A model that assumes the relationship between total cholesterol and age does not depend on diabetes status might be overly simple and potentially misleading. 

**2.** To explore this visually, fit two separate models for the relationship between total and cholesterol and age. 

**a)** Fit a model predicting total cholesterol from age in diabetic individuals. Create a plot specific to diabetic individuals and plot the least-squares line.
    

```python
# fit the model for diabetics
model_diabetics = smf.ols(...).fit()

# create a plot specific to diabetics
```

**b)** Fit a model predicting total cholesterol from age in non-diabetic individuals. Create a plot specific to non-diabetic individuals and plot the least-squares line.

```python
# fit the model for non-diabetics
model_nondiabetics = smf.ols(...).fit()

# create a plot specific to non-diabetics
```

> [!success]- Code
> ```python
> # fit a separate model in each group
> model_diabetics = smf.ols("TotChol ~ Age", data=nhanes_samp_adult_500[diabetic]).fit()
> model_nondiabetics = smf.ols("TotChol ~ Age", data=nhanes_samp_adult_500[~diabetic]).fit()
>
>
> def add_line(ax, model, color):
>     ax.axline((50, model.predict({"Age": [50]})[0]), slope=model.params["Age"], color=color, linewidth=2.5)
>
>
> fig, axes = plt.subplots(1, 2, figsize=(9.5, 4))
> plot_points(axes[0], diabetic, "tab:red", "Diabetic")
> add_line(axes[0], model_diabetics, "red")
> axes[0].set_title("Cholesterol vs Age, Diabetics")
> plot_points(axes[1], ~diabetic, "tab:blue", "Non-diabetic")
> add_line(axes[1], model_nondiabetics, "blue")
> axes[1].set_title("Cholesterol vs Age, Non-Diabetics")
> plt.tight_layout()
> plt.show()
> ```
>
> ![Cholesterol vs Age, Diabetics](images/lab-7-4-92.webp)

**c)** Run the code below to create a single plot with data from all 500 individuals and the least-squares lines from parts a) and b).

```python
def add_line(ax, model, color):
    ax.axline((50, model.predict({"Age": [50]})[0]), slope=model.params["Age"], color=color, linewidth=2.5)

# plot the points and both regression lines
fig, ax = plt.subplots(figsize=(8, 5))
plot_points(ax, ~diabetic, "tab:blue", "Non-diabetic")
plot_points(ax, diabetic, "tab:red", "Diabetic")
add_line(ax, model_diabetics, "red")
add_line(ax, model_nondiabetics, "blue")
ax.legend()
plt.show()
```

> [!success]- Code
> ```python
> fig, ax = plt.subplots(figsize=(7, 4.5))
> plot_points(ax, ~diabetic, "tab:blue", "Non-diabetic")
> plot_points(ax, diabetic, "tab:red", "Diabetic")
> add_line(ax, model_diabetics, "red")
> add_line(ax, model_nondiabetics, "blue")
> ax.set_title("Cholesterol vs Age in NHANES (n = 500)")
> ax.legend()
> plt.show()
> ```
>
> ![Cholesterol vs Age in NHANES (n = 500)](images/lab-7-4-93.webp)

**d)** Describe what you see in the plots. Does the association between total cholesterol level and age seem different between diabetics and non-diabetics?

> [!success]- Answer
> Yes, the association between total cholesterol and age seems different between diabetics and non-diabetics. The lines fit separately are not parallel, and in fact, have slopes with different signs. The plots suggest that among non-diabetics, age is positively associated with total cholesterol. Among diabetics, however, age is negatively associated with total cholesterol.

With the addition of another parameter (commonly referred to as an interaction term), a linear regression model can be extended to allow the relationship of one explanatory variable with the response to vary based on the values of other variables in the model. Consider the model

$$E(TotChol) = \beta_0 + \beta_1(Age) + \beta_2(Diabetes) + \beta_3(Diabetes \times Age).$$

The term $(Diabetes \times Age)$ is the interaction term between diabetes status and age, and $\beta_3$ is the coefficient of the interaction term. Diabetes status and age, the main independent variables in the model, are sometimes referred to as "main effect variables" in the context of a model with an interaction term.
    

**3.** Use the code provided below to fit a model for predicting total cholesterol that includes age, diabetes, and the interaction term between age and diabetes status.

```python
# Age * Diabetes is short for Age + Diabetes + Age:Diabetes
model_interact = smf.ols("TotChol ~ Age * Diabetes", data=nhanes_samp_adult_500).fit()
model_interact.params
```

Output:

```text
Intercept              4.695703
Diabetes[T.Yes]        1.718704
Age                    0.009638
Age:Diabetes[T.Yes]   -0.033452
dtype: float64
```

**a)** Write prediction equations.
    
**i.** Write the overall model equation.

> [!success]- Answer
> $$\widehat{TotChol} = 4.70 + 0.0096(Age) + 1.72(DiabetesYes) - 0.033(Age \times DiabetesYes)$$

**ii.** Write the model equation for diabetics.

> [!success]- Answer
> For diabetics (`DiabetesYes = 1`), the model equation is
> $$\begin{align*}
> \widehat{TotChol} =& 4.70 + 0.0096(Age) + 1.72(DiabetesYes) - 0.033(Age \times DiabetesYes) \\
> =& 4.70 + 0.0096(Age) + 1.72(1) - 0.034(Age \times 1) \\
> =& 4.70 + 1.72 + (0.0096 - 0.034)(Age) \\
> =& 6.42 - 0.024(Age)
> \end{align*}$$

**iii.** Write the model equation for non-diabetics.

> [!success]- Answer
> For non-diabetics (`DiabeticsYes = 0`), the model equation is
> $$\begin{align*}
> \widehat{TotChol} =& 4.70 + 0.0096(Age) + 1.72(DiabetesYes) - 0.033(Age \times DiabetesYes) \\
> =& 4.70 + 0.0096(Age) + 1.72(0) - 0.034(Age \times 0) \\
> =& 4.70 + (0.0096)(Age)
> \end{align*}$$

**b)** Interpret the model coefficients (of the overall equation), including the interaction term.

> [!success]- Answer
> The intercept represents the predicted mean total cholesterol for a non-diabetic of age 0 years; as before, this term does not have a meaningful interpretation in context of the data.
>
> The coefficient for age indicates that for non-diabetics, an increase in age of one year is associated with an increase in mean predicted total cholesterol of 0.0096 mmol/L.
>
> The coefficient for diabetes represents the change in intercept value between the line of best fit for non-diabetics versus diabetics.
>
> The interaction term indicates the difference in the slope coefficient of *Age* between diabetics and non-diabetics. For diabetics, an increase in 1 year of age is associated with a lower predicted mean total cholesterol of 0.034 mmol/L (0.0096 - 0.034 = -0.024). The difference is large enough that although total cholesterol and age is positively associated in non-diabetics, they are negatively associated in diabetics.

**c)** Make predictions.
    
**i.** How does the predicted mean total cholesterol for a 60-year-old individual compare to that of a 50-year-old individual, if both are diabetic?

> [!success]- Answer
> If both individuals are diabetic, then the difference in predicted mean total cholesterol level is $10(0.024) = 0.24$ mmol/L, with the older individual having the lower predicted mean total cholesterol.

**ii.** How does the predicted mean total cholesterol for a 60-year-old individual compare to that of a 50-year-old individual, if both are not diabetic?

> [!success]- Answer
> If both individuals are not diabetic, then the difference in predicted mean total cholesterol level is $10(0.0096) = 0.096$ mmol/L, with the younger individual having the lower predicted mean total cholesterol.

**iii.** Compare the predictions made in parts i. and ii. to those made in Question 1 using the model without an interaction term. How does fitting an interaction term change the model?

> [!success]- Answer
> For the model in Question 1, the predicted difference in mean cholesterol level between two individuals was the same regardless of whether the two individuals were both diabetic or both non-diabetic. Fitting an interaction term allows for the association between total cholesterol and age to be different between diabetics and non-diabetics.

**d)** Speculate as to what might explain a positive association between age and cholesterol for non-diabetics, but a negative association between age and cholesterol for diabetics.

> [!success]- Answer
> Cholesterol levels tend to increase in age, and keeping cholesterol levels in a healthy range eventually becomes a concern for all individuals. However, diabetics are particularly at risk for having elevated cholesterol levels, and so may be prescribed cholesterol-lowering medication more so than non-diabetic individuals. The observed interaction between age and diabetes may be the result of more frequent cholesterol-lowering medication in diabetic individuals.

The estimated equations for non-diabetic and diabetic individuals from the model with the interaction term, fit to all individuals, show the same behavior as seen when two separate models were fit to diabetics and non-diabetics. 

In practice, it is more efficient to model the data using a single model with an interaction term than working with subsets of the data. The subset approach shown at the beginning of this lab was used to demonstrate the logic behind interaction.

**4.** Using a single model allows for a formal test of whether there is significant evidence of an interaction.

```python
print(model_interact.summary())
```

Output:

```text
                            OLS Regression Results                            
==============================================================================
Dep. Variable:                TotChol   R-squared:                       0.032
Model:                            OLS   Adj. R-squared:                  0.026
Method:                 Least Squares   F-statistic:                     5.216
Date:                Mon, 28 Dec 2026   Prob (F-statistic):            0.00150
Time:                        14:16:50   Log-Likelihood:                -697.19
No. Observations:                 473   AIC:                             1402.
Df Residuals:                     469   BIC:                             1419.
Df Model:                           3                                         
Covariance Type:            nonrobust                                         
=======================================================================================
                          coef    std err          t      P>|t|      [0.025      0.975]
---------------------------------------------------------------------------------------
Intercept               4.6957      0.160     29.405      0.000       4.382       5.010
Diabetes[T.Yes]         1.7187      0.764      2.250      0.025       0.218       3.220
Age                     0.0096      0.003      3.101      0.002       0.004       0.016
Age:Diabetes[T.Yes]    -0.0335      0.012     -2.726      0.007      -0.058      -0.009
==============================================================================
Omnibus:                       34.285   Durbin-Watson:                   2.048
Prob(Omnibus):                  0.000   Jarque-Bera (JB):               43.283
Skew:                           0.601   Prob(JB):                     3.99e-10
Kurtosis:                       3.866   Cond. No.                         840.
==============================================================================

Notes:
[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.
```

**a)** Is there evidence that the interaction term between age and diabetes status is statistically significant at $\alpha = 0.05$?

> [!success]- Answer
> The $p$-value of the interaction coefficient is 0.0067, which is less than $\alpha = 0.05$. There is statistically significant evidence of an interaction at the 0.05 level.

**b)** Based on adjusted $R^2$, is the model with the interaction term an improvement over the model with only the main effect variables?

> [!success]- Answer
> The adjusted $R^2$ of the initial model with only age and diabetes status is 0.013. The model with the interaction has adjusted $R^2$ of 0.026; the higher value indicates the model is an improvement.
>
> Note that the $R^2$ of the model with the interaction is only 0.032; the model explains very little of the observed variability in total cholesterol. In the setting of a large study to examine factors associated with cholesterol level in adults, a model like this one is typically a starting point for building a more refined model.
>
> ```python
> model_TotCholvsAgeDiabetes.rsquared_adj
> ```
>
> Output:
>
> ```text
> np.float64(0.012774672340057358)
> ```

### Interaction with PREVEND

The following set of questions step through taking a closer look at the association of RFFT score with age and statin with `prevend_samp`, a sample of $n = 500$ individuals from the PREVEND data.

**5.** Run the code below to load `prevend_samp` and convert `Statin` to a categorical variable. Fit a model for predicting RFFT score from age, statin use, and the interaction term between age and statin use.

```python
# load the data
prevend_samp = load_data("prevend.samp")

# convert Statin to a categorical variable
prevend_samp["Statin"] = pd.Categorical.from_codes(prevend_samp["Statin"].astype(int),
                                                   categories=["NonUser", "User"])

# fit the model
```

> [!success]- Code
> ```python
> # load the data
> prevend_samp = load_data("prevend.samp")
> prevend_samp["Statin"] = pd.Categorical.from_codes(prevend_samp["Statin"].astype(int),
>                                                    categories=["NonUser", "User"])
>
> # fit the model
> model_RFFT_interact = smf.ols("RFFT ~ Age * Statin", data=prevend_samp).fit()
> model_RFFT_interact.params
> ```
>
> Output:
>
> ```text
> Intercept             140.203111
> Statin[T.User]        -13.972022
> Age                    -1.314912
> Age:Statin[T.User]      0.247447
> dtype: float64
> ```

**a)** Write prediction equations.
    
**i.** Write the overall model equation.

> [!success]- Answer
> $$\widehat{RFFT} = 140.20 - 1.31(Age) - 13.97(StatinUser) + 0.25(Age \times StatinUser)$$

**ii.** Write the model equation for statin users.

> [!success]- Answer
> $$\begin{align*}
> \widehat{RFFT} =& 140.20 - 1.31(Age) - 13.97(StatinUser) + 0.25(Age \times StatinUser) \\
> =& 140.20 - 1.31(Age) - 13.97(1) + 0.25(Age \times 1) \\
> =& 140.20 - 13.97 + (-1.31 + 0.25)(Age) \\
> =& 126.23 - 1.06(Age)
> \end{align*}$$

**iii.** Write the model equation for statin non-users.

> [!success]- Answer
> $$\begin{align*}
> \widehat{RFFT} =& 140.20 - 1.31(Age) - 13.97(StatinUser) + 0.25(Age \times StatinUser) \\
> =& 140.20 - 1.31(Age) - 13.97(0) + 0.25(Age \times 0) \\
> =& 140.20 - 1.31(Age)
> \end{align*}$$

**b)** Interpret the model coefficients.

> [!success]- Answer
> The intercept represents the predicted mean RFFT score for an individual at age 0 years who is not using statins; this does not have a meaningful interpretation in context of the data since the RFFT cannot be administered to a newborn.
>
> The coefficient for age indicates that for individuals not using statins, an increase in age of 1 year is associated with a predicted mean RFFT score that is 1.31 points lower.
>
> The coefficient for statin use represents the change in intercept value between the line of best fit for statin non-users versus statin users.
>
> The interaction term indicates the difference in the slope coefficient of *Age* between statin users and non-users. For statin users, a increase in age of 1 year is associated with a predicted mean RFFT score is associated with a predicted mean RFFT score that is 1.06 points lower. The slope for statin users is 0.25 points higher than the slope for non-users.

**c)** Make predictions.
    
**i.** How does the predicted mean RFFT score for a 55-year-old individual compare to that of a 65-year-old individual, if both are using statins?

> [!success]- Answer
> If both individuals are using statins, the difference in predicted mean RFFT score between individuals that are 10 years apart in age is $(10)(1.06) = 10.06$ points, with the older individual having the lower predicted mean RFFT score.

**ii.** How does the predicted mean RFFT score for a 55-year-old individual compare to that of a 65-year-old individual, if both are not using statins?

> [!success]- Answer
> If both individuals are not using statins, the difference in predicted mean RFFT score between individuals that are 10 years apart in age is $(10)(1.31) = 13.1$ points, with the older individual having the lower predicted mean RFFT score.

**iii.** How does the predicted mean RFFT score for a 70-year-old individual using statins compare to that of a 50-year-old individual not using statins?

> [!success]- Answer
> The predicted mean RFFT score for a 70-year-old individual using statins is 51.51 points. The predicted mean RFFT score for a 50-year-old individual not using statins is 74.46 points.
>
> ```python
> # using predict()
> print(model_RFFT_interact.predict({"Age": [70], "Statin": ["User"]}))
> print(model_RFFT_interact.predict({"Age": [50], "Statin": ["NonUser"]}))
>
> # from the model equation
> b = model_RFFT_interact.params
> b0, b1, b2, b3 = b["Intercept"], b["Age"], b["Statin[T.User]"], b["Age:Statin[T.User]"]
>
> for age, user in [(70, 1), (50, 0)]:
>     y = b0 + b1 * age + b2 * user + b3 * (age * user)
>     print(age, user, y)
> ```
>
> Output:
>
> ```text
> 0    51.508514
> dtype: float64
> 0    74.457515
> dtype: float64
> 70 1 51.508514362648434
> 50 0 74.45751548796912
> ```

**d)** Is there evidence of a statistically significant interaction between age and statin use?

> [!success]- Answer
> No, there is not evidence of a statistically significant interaction between age and statin use. The $p$-value associated with the interaction term is 0.317.
>
> ```python
> print(model_RFFT_interact.summary())
> ```
>
> Output:
>
> ```text
>                             OLS Regression Results
> ==============================================================================
> Dep. Variable:                   RFFT   R-squared:                       0.287
> Model:                            OLS   Adj. R-squared:                  0.282
> Method:                 Least Squares   F-statistic:                     66.42
> Date:                Mon, 28 Dec 2026   Prob (F-statistic):           4.04e-36
> Time:                        14:16:50   Log-Likelihood:                -2279.7
> No. Observations:                 500   AIC:                             4567.
> Df Residuals:                     496   BIC:                             4584.
> Df Model:                           3
> Covariance Type:            nonrobust
> ======================================================================================
>                          coef    std err          t      P>|t|      [0.025      0.975]
> --------------------------------------------------------------------------------------
> Intercept            140.2031      5.621     24.943      0.000     129.159     151.247
> Statin[T.User]       -13.9720     15.011     -0.931      0.352     -43.466      15.522
> Age                   -1.3149      0.104    -12.646      0.000      -1.519      -1.111
> Age:Statin[T.User]     0.2474      0.247      1.003      0.317      -0.237       0.732
> ==============================================================================
> Omnibus:                        6.683   Durbin-Watson:                   1.951
> Prob(Omnibus):                  0.035   Jarque-Bera (JB):                4.733
> Skew:                           0.097   Prob(JB):                       0.0938
> Kurtosis:                       2.565   Cond. No.                         859.
> ==============================================================================
>
> Notes:
> [1] Standard Errors assume that the covariance matrix of the errors is correctly specified.
> ```

---

[← Lab 3: Categorical Predictors with Several Levels and Inference in Regression](7-3_categorical_inference.md) · [All labs](labs.md) · [Lab 5: Model Selection for Explanatory Models →](7-5_explanatory_selection.md)
