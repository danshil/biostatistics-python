# Simple Logistic Regression

[← Lab notes](9-0_lab_notes.md) · [All labs](labs.md) · [Lab 2: Multiple Logistic Regression →](9-2_multiple.md)

*Chapter 9: Logistic regression*

**Topics:** Odds and probabilities; Simple logistic regression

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

This lab introduces simple logistic regression, a model for the association of a binary response variable with a single predictor variable. Logistic regression generalizes methods for two-way tables and allows for the use of a numerical predictor.

The material in this lab corresponds to Chapter 9 in *OpenIntro Biostatistics*.

### Introduction

*Odds and probabilities*

If the probability of an event $A$ is $p$, the odds of the event are 

$$\dfrac{p}{1 - p}.$$

Given the odds of an event $A$, the probability of the event is

$$\dfrac{\text{odds}}{1 + \text{odds}}.$$

*Simple logistic regression*

Suppose that $Y$ is a binary response variable and $X$ is a predictor variable, where $Y = 1$ represents the particular outcome of interest.

The model for a single variable logistic regression, where $p(x) = P(Y = 1 | X = x)$, is

$$\text{log} \left[ \dfrac{p(x)}{1 - p(x)} \right] = \beta_0 + \beta_1 x.$$

The estimated model equation has the form

$$\text{log} \left[ \dfrac{\hat{p}(x)}{1 - \hat{p}(x)} \right] = b_0 + b_1 x,$$

where $b_0$ and $b_1$ are estimates of the model parameters $\beta_0$ and $\beta_1$.

### Background Information

Patients admitted to an intensive care unit (ICU) are either extremely ill or considered to be at great risk of serious complications. There are no widely accepted criteria for distinguishing between patients who should be admitted to an ICU and those for whom admission to other hospital units would be more appropriate. Thus, among different ICUs, there are wide ranges in a patient's chance of survival. When studies are done to compare effectiveness of ICU care, it is critical to have a reliable means of assessing the comparability of the different patient populations.

One such strategy for doing so involves the use of statistical modeling to relate empirical data for many patient variables to outcomes of interest. The following dataset consists of a sample of 200 subjects who were part of a much larger study on survival of patients following admission to an adult ICU. (From Hosmer D.W., Lemeshow, S., and Sturdivant, R.X. *Applied Logistic Regression*. 3$^{rd}$ ed., 2013.) The major goal of the study was to develop a logistic regression model to predict the probability of survival to hospital discharge. (Lemeshow S., et al. Predicting the outcome of intensive care unit patients. *Journal of the American Statistical Association* 83.402 (1988): 348-356.)

The following table provides a list of the variables in the dataset and their description. The data are accessible as the `icu` dataset.

| **Variable** | **Description** |
| :-- | :-- |
| `id` | patient ID number |
| `sta` | patient status at discharge, either `Lived` or `Died` |
| `age` | age in years (when admitted) |
| `gender` | gender, either `Male` or `Female` |
| `can` | cancer part of current issue, either `No` or `Yes` |
| `crn` | history of chronic renal failure, either `No` or `Yes` |
| `inf` | infection probable at admission, either `No` or `Yes` |
| `cpr` | CPR prior to admission, either `No` or `Yes` |
| `sys` | systolic blood pressure at admission, in mm Hg |
| `hra` | heart rate at admission, in beats per minute |
| `pre` | previous admission to an ICU within 6 months, either `No` or `Yes` |
| `type` | type of admission, either `Elective` or `Emergency` |
| `fra` | long bone, multiple, neck, single area, or hip fracture, either `No` or `Yes` |
| `po2` | $PO_2$ from initial blood gases, either `60` or `<=60`, in mm Hg |
| `ph` | $pH$ from initial blood gases, either `>= 7.25` or `< 7.25` |
| `pco` | $PCO_2$ from initial blood gases, either `<= 45` or `>45`, in mm Hg |
| `bic` | $HCO_3$ (bicarbonate) from initial blood gases, either `>= 18` or `<18`, in mm Hg |
| `cre` | creatinine from initial blood gases, either `<= 2.0` or `> 2.0`, in mg/dL |
| `loc` | level of consciousness at admission, either `Nothing`, `Stupor`, or `Coma` |

### Odds and probabilities

**1.** Create a two-way table of survival to discharge by whether CPR was administered prior to admission. Later questions use a new variable, `lived`, that is `0` for patients who died and `1` for patients who lived.

```python
# load the data
icu = load_data("icu")

pd.crosstab(icu["sta"], icu["cpr"], rownames=["Survival"], colnames=["Prior CPR"], margins=True)
```

Output:

```text
Prior CPR   No  Yes  All
Survival                
Lived      154    6  160
Died        33    7   40
All        187   13  200
```

**a)** Calculate the odds of survival to discharge for those who did not receive CPR prior to ICU admission. Is someone who did not receive CPR prior to admission more likely to survive to discharge than to not survive to discharge?

> [!success]- Answer
> The odds of survival to discharge for those who did not receive CPR prior to ICU admission are 4.67, which corresponds to a probability of 0.82. Someone who does not receive CPR prior to admission is more likely to survive to discharge than die before discharge. An odds greater than 1 corresponds to probability greater than 50%.
>
> ```python
> odds = 154 / 33
> print(odds)
>
> p = odds / (1 + odds)
> print(p)
> ```
>
> Output:
>
> ```text
> 4.666666666666667
> 0.8235294117647058
> ```

**b)** Calculate the odds of survival to discharge for those who received CPR prior to ICU admission. Is someone who received CPR prior to admission more likely to survive to discharge than not?

> [!success]- Answer
> The odds of survival to discharge for those who receive CPR prior to ICU admission are 0.857, which corresponds to a probability of 0.46. Someone who receives CPR prior to admission is less likely to survive to discharge than survive to discharge. An odds less than 1 corresponds to probability less than 50%.
>
> ```python
> odds = 6 / 7
> print(odds)
>
> p = odds / (1 + odds)
> print(p)
> ```
>
> Output:
>
> ```text
> 0.8571428571428571
> 0.4615384615384615
> ```

**c)** Calculate the odds ratio of survival to discharge, comparing patients who receive CPR prior to admission to those who do not receive CPR prior to admission.

> [!success]- Answer
> The odds ratio of survival to discharge, comparing patients who receive CPR prior to admission to those who do not receive CPR prior to admission is $0.857/4.667 = 0.184$.

**2.** Creatinine level in the data are recorded as being either less than or equal to 2.0 mg/dL or greater than 2.0 mg/dL. A typical creatinine level is between 0.5 - 1.0 mg/dL, and elevated creatinine may be a sign of renal failure.

> [!success]- Code
> ```python
> pd.crosstab(icu["sta"], icu["cre"], rownames=["Survival"], colnames=["Creatinine"], margins=True)
> ```
>
> Output:
>
> ```text
> Creatinine  <= 2.0  > 2.0  All
> Survival
> Lived          155      5  160
> Died            35      5   40
> All            190     10  200
> ```

**a)** Calculate the odds of survival to discharge for patients who have a creatinine level less than or equal to 2.0 mg/dL. From the odds, calculate the probability of survival to discharge for these patients.

> [!success]- Answer
> The odds of survival to discharge for patients with creatinine level less than or equal to 2.0 mg/dL are 4.43, which corresponds to a probability of 0.82.
>
> ```python
> odds = 155 / 35
> print(odds)
>
> p = odds / (1 + odds)
> print(p)
> ```
>
> Output:
>
> ```text
> 4.428571428571429
> 0.8157894736842105
> ```

**b)** Calculate the probability of survival to discharge for patients who have a creatinine level greater than 2.0 mg/dL. From the probability, calculate the odds of survival to discharge for these patients.

> [!success]- Answer
> The probability of survival to discharge for patients who have a creatinine level greater than 2.0 mg/dL is 0.50, which corresponds to odds of 1. Survival is as equally likely as death.
>
> ```python
> p = 5 / 10
> print(p)
>
> odds = p / (1 - p)
> print(odds)
> ```
>
> Output:
>
> ```text
> 0.5
> 1.0
> ```

**c)** Compute and interpret the odds ratio of survival to discharge, comparing patients with creatinine $> 2.0$ mg/dL to those with creatinine $\leq$ 2.0 mg/dL.

> [!success]- Answer
> The odds ratio of survival to discharge, comparing patients with creatinine $> 2.0$ mg/dL to those with creatinine $\leq$ 2.0 mg/dL is 4.43. The odds of survival to discharge for patients with relatively lower creatinine level are over 4 times as large as the odds of survival for patients with creatinine elevated past 2.0 mg/dL.

### Simple logistic regression

**3.** Fit a logistic regression model to predict survival to discharge from prior CPR.

```python
# code the outcome as 1 for lived and 0 for died
icu["lived"] = (icu["sta"] == "Lived").astype(int)

smf.logit("lived ~ cpr", data=icu).fit(disp=0).params
```

Output:

```text
Intercept     1.540445
cpr[T.Yes]   -1.694596
dtype: float64
```

**a)** Write the model equation estimated from the data.

> [!success]- Answer
> $$\log\left[\frac{\hat{p}( \text{status = lived} |\text{cpr})}{1 - \hat{p}(\text{status = lived} | \text{cpr})}\right] = 1.540 -1.695(cpr_{yes})$$
>
> $$\log (\widehat{\text{odds}}\text{ of lived | cpr}) = 1.540 -1.695(cpr_{yes})$$

**b)** Interpret the intercept. Confirm that the interpretation coheres with the answer to Question 1, part a).

> [!success]- Answer
> The intercept represents the log of the estimated odds of survival to discharge for individuals who did not receive CPR prior to ICU admission; thus, the estimated odds of survival for this group are $\exp(1.540) = 4.67$.

**c)** Interpret the slope coefficient. Compute the exponential of the slope coefficient and confirm that this matches the answer to Question 1, part c).

> [!success]- Answer
> The slope coefficient represents the change in the log of the estimated odds of survival to discharge from the no CPR group to the CPR group; $\exp(-1.695) = 0.184$, which represnts the estimated odds ratio for survival to discharge, comparing those who received CPR prior to admission to those who did not.

**d)** Compute and interpret an odds ratio that summarizes the association between survival to discharge and prior CPR.

> [!success]- Answer
> Either the odds ratio from part c) or its inverse $\exp(1.695) = 5.45$ are a summary of the association between survival to discharge and prior CPR. The inverse is the estimated odds ratio for survival to discharge, comparing those who did not receive CPR prior to admission to those who did; this odds ratio indicates that the odds of survival in the no CPR group are over 5 times as large as the odds of survival in the CPR group.

**e)** Is there evidence of a statistically significant association between survival to discharge and prior CPR at $\alpha = 0.05$?

> [!success]- Answer
> Yes, the $p$-value is 0.004, which is less than $\alpha = 0.05$. There is sufficient evidence to reject $H_0: \beta_1 = 0$ in favor of the alternative. There is evidence of an association between receiving CPR prior to ICU admission and lower probability of survival to discharge.
>
> ```python
> print(smf.logit("lived ~ cpr", data=icu).fit(disp=0).summary())
> ```
>
> Output:
>
> ```text
>                            Logit Regression Results
> ==============================================================================
> Dep. Variable:                  lived   No. Observations:                  200
> Model:                          Logit   Df Residuals:                      198
> Method:                           MLE   Df Model:                            1
> Date:                Mon, 28 Dec 2026   Pseudo R-squ.:                 0.03963
> Time:                        14:16:59   Log-Likelihood:                -96.114
> converged:                       True   LL-Null:                       -100.08
> Covariance Type:            nonrobust   LLR p-value:                  0.004856
> ==============================================================================
>                  coef    std err          z      P>|z|      [0.025      0.975]
> ------------------------------------------------------------------------------
> Intercept      1.5404      0.192      8.031      0.000       1.164       1.916
> cpr[T.Yes]    -1.6946      0.588     -2.880      0.004      -2.848      -0.541
> ==============================================================================
> ```

**4.** Fit a logistic regression model to predict survival to discharge from an indicator of elevated creatinine.

> [!success]- Code
> ```python
> smf.logit("lived ~ cre", data=icu).fit(disp=0).params
> ```
>
> Output:
>
> ```text
> Intercept       1.488077
> cre[T.> 2.0]   -1.488077
> dtype: float64
> ```

**a)** Write the model equation estimated from the data.

> [!success]- Answer
> $$\log\left[\frac{\hat{p}( \text{status = lived} |\text{creatinine})}{1 - \hat{p}(\text{status = lived} | \text{creatinine})}\right] = 1.488 -1.488(cre_{> 2.0})$$
>
> $$\log (\widehat{\text{odds}}\text{ of lived | creatinine}) = 1.488 - 1.488(cre_{> 2.0})$$

**b)** Interpret the intercept and slope coefficient.

> [!success]- Answer
> The intercept is the log odds of survival to discharge for individuals with creatinine less than or equal to 2.0 mg/dL. The slope coefficient is the difference in the log odds of survival to discharge between the groups defined by creatinine; log odds are 1.488 lower in the group with creatinine higher than 2.0 mg/dL

**c)** Compute and interpret an odds ratio that summarizes the association between survival to discharge and an indicator of elevated creatinine.

> [!success]- Answer
> The odds ratio of survival to discharge, comparing those with lower creatinine to those with higher creatinine, is $e^{1.488} = 4.43$; the odds of survival to discharge are over 4 times as large in the group with creatinine less than 2.0 mg/dL.

**d)** Is there evidence of a statistically significant association between survival to discharge and an indicator of elevated creatinine at $\alpha = 0.05$?

> [!success]- Answer
> Yes, the $p$-value is 0.0024, which is less than $\alpha = 0.05$. There is sufficient evidence to reject $H_0: \beta_1 = 0$ in favor of the alternative. There is evidence of an association between creatinine level higher than 2.0 mg/dL and lower probability of survival to discharge.
>
> ```python
> print(smf.logit("lived ~ cre", data=icu).fit(disp=0).summary())
> ```
>
> Output:
>
> ```text
>                            Logit Regression Results
> ==============================================================================
> Dep. Variable:                  lived   No. Observations:                  200
> Model:                          Logit   Df Residuals:                      198
> Method:                           MLE   Df Model:                            1
> Date:                Mon, 28 Dec 2026   Pseudo R-squ.:                 0.02381
> Time:                        14:16:59   Log-Likelihood:                -97.698
> converged:                       True   LL-Null:                       -100.08
> Covariance Type:            nonrobust   LLR p-value:                   0.02904
> ================================================================================
>                    coef    std err          z      P>|z|      [0.025      0.975]
> --------------------------------------------------------------------------------
> Intercept        1.4881      0.187      7.951      0.000       1.121       1.855
> cre[T.> 2.0]    -1.4881      0.660     -2.256      0.024      -2.781      -0.195
> ================================================================================
> ```

**5.** Fit a logistic regression model to predict survival to discharge from age.

> [!success]- Code
> ```python
> smf.logit("lived ~ age", data=icu).fit(disp=0).params
> ```
>
> Output:
>
> ```text
> Intercept    3.058513
> age         -0.027543
> dtype: float64
> ```

**a)** Write the model equation estimated from the data.

> [!success]- Answer
> $$\log\left[\frac{\hat{p}( \text{status = lived} |\text{age})}{1 - \hat{p}(\text{status = lived} | \text{age})}\right] =  3.059 - 0.028(age)$$
>
> $$\log (\widehat{\text{odds}}\text{ of lived | age}) = 3.059 - 0.028(age)$$

**b)** Does the intercept have a meaningful interpretation in the context of the data?

> [!success]- Answer
> The intercept represents the log odds of survival to discharge for an individual of age 0 years admitted to the ICU. Since the youngest age observed in the dataset is 16 years, the intercept does not represent a reliable estimate of the odds of survival to discharge for a newborn who needs intensive care.

**c)** Interpret the slope coefficient.

> [!success]- Answer
> The intercept represents that an increase in age of 1 year is associated with a decrease of 0.028 in the log odds of survival to discharge.

**d)** Calculate the odds of survival to discharge for a 70-year-old individual. Is a 70-year-old individual more likely to survive than not?

> [!success]- Answer
> The log odds of survival to discharge for a 70-year-old individual are $3.059 - 0.028(70) = 1.305$, thus the odds of survival to discharge are $e^{1.305} = 3.10$. A 70-year-old individual is more likely to survive than not, since odds greater than 1 are associated with probability greater than 0.50.
>
> ```python
> icu_model_age = smf.logit("lived ~ age", data=icu).fit(disp=0)
>
> # which="linear" returns the log odds; the default is the probability
> log_odds = icu_model_age.predict({"age": [70]}, which="linear")
> np.exp(log_odds)
> ```
>
> Output:
>
> ```text
> 0    3.097299
> dtype: float64
> ```

**e)** Calculate the odds ratio of survival to discharge comparing a 45-year-old individual to a 70-year-old individual.

> [!success]- Answer
> The odds ratio can be calculated directly from the model slope, or from calculating the odds at each age then dividing to obtain the ratio. The odds ratio of survival to discharge comparing a 45-year-old individual to a 70-year-old individual is $e^{(70-45)(0.02754)} = 1.99$; the odds of survival to discharge are almost twice as large for a 45-year-old than a 70-year-old.
>
> ```python
> # using the slope
> difference_odds = icu_model_age.params["age"] * (70 - 45)
> print(np.exp(difference_odds))
> print(np.exp(-difference_odds))
>
> # using predict()
> log_odds_70 = icu_model_age.predict({"age": [70]}, which="linear")[0]
> log_odds_45 = icu_model_age.predict({"age": [45]}, which="linear")[0]
> print(np.exp(log_odds_45) / np.exp(log_odds_70))
> ```
>
> Output:
>
> ```text
> 0.5022962273200643
> 1.9908570791689377
> 1.9908570791689377
> ```

---

[← Lab notes](9-0_lab_notes.md) · [All labs](labs.md) · [Lab 2: Multiple Logistic Regression →](9-2_multiple.md)
