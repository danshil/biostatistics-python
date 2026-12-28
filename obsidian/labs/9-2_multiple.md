# Multiple Logistic Regression

[← Lab 1: Simple Logistic Regression](9-1_simple.md) · [All labs](labs.md)

*Chapter 9: Logistic regression*

**Topics:** Multiple logistic regression; AIC (Akaike Information Criterion)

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

This lab introduces multiple logistic regression, a model for the association of a binary response variable with several predictor variable. The use of the Akaike Information Criterion (AIC) for comparing logistic regression models is also discussed.

The material in this lab corresponds to Chapter 9 in *OpenIntro Biostatistics*.

### Introduction

*Multiple logistic regression*

The principles of simple logistic regression can be extended to a multiple logistic regression model with several predictors. Suppose that $Y$ is a binary response variable, where $Y = 1$ represents the particular outcome of interest, and $X_1, X_2, \dots, X_p$ are predictor variables.

The model for multiple logistic regression, where $p(x) = P(Y = 1|x_1, x_2, ..., x_p)$, is

$$\log \left[\dfrac{p(x)}{1-p(x)}  \right] = \beta_0 + \beta_1 x_2 + \beta_2 x_2 + \cdots + \beta_p x_p.$$

The estimated model equation has the form

$$\text{log} \left[ \dfrac{\hat{p}(x)}{1 - \hat{p}(x)} \right] = b_0 + b_1 x_1 + b_2 x_2 + \cdots + b_p x_p,$$

where $b_0, b_1, b_2, \dots, b_p$ are estimates of the model parameters $\beta_0, \beta_1, \beta_2, \dots, \beta_p$.

The coefficient $b_j$ of a predictor $x_j$ is the predicted change in the log of the estimated odds corresponding to a one unit change in $x_j$, when the values of all other predictors remain constant.

*AIC (Akaike Information Criterion)*

The **AIC (Akaike Information Criterion)** can be used to compare models. It is analogous to the adjusted $R^2$ for linear regression in that it penalizes a model for having a larger number of predictors. 

A *lower* AIC is indicative of a more parsimonious model.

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

**1.** Previously, age and CPR prior to ICU admission were each found to be statistically significantly associated with survival to discharge; an indicator for creatinine elevated beyond 2.0 mg/dL was also significantly associated with survival to discharge. 

Fit a single model to predict survival to discharge (`sta`) from age (`age`), CPR prior to admission (`cpr`), and an indicator of elevated creatinine level (`cre`).

```python
# load the data
icu = load_data("icu")

# code the outcome as 1 for lived and 0 for died
icu["lived"] = (icu["sta"] == "Lived").astype(int)

# fit the model
smf.logit(..., data=icu).fit(disp=0).params
```

> [!success]- Code
> ```python
> # load the data
> icu = load_data("icu")
>
> # code the outcome as 1 for lived and 0 for died
> icu["lived"] = (icu["sta"] == "Lived").astype(int)
>
> # fit the model
> smf.logit("lived ~ age + cpr + cre", data=icu).fit(disp=0).params
> ```
>
> Output:
>
> ```text
> Intercept       3.329006
> cpr[T.Yes]     -1.696803
> cre[T.> 2.0]   -1.133278
> age            -0.028144
> dtype: float64
> ```

**a)** Write the model equation.

> [!success]- Answer
> $$\log\left[\frac{\hat{p}( \text{status = lived} |\text{age, cpr, cre})}{1 - \hat{p}(\text{status = lived} | \text{age, cpr, cre})}\right] = 3.329 -0.0281(age) -1.697(cpr_{yes} -1.133(cre_{> 2.0})$$
>
> $$\log(\widehat{\text{odds}}\text{ of lived | age, cpr, creatinine}) = 3.329 -0.0281(age) -1.697(cpr_{yes} -1.133(cre_{> 2.0})$$

**b)** Interpret the slope coefficients.

> [!success]- Answer
> The slope coefficient for age indicates that an increase in 1 year of age is associated with a decrease of 0.0281 in the estimated log odds of survival to discharge, when the values of the other variables do not change.
>
> The slope coefficient for prior CPR indicates that the estimated log odds of survival to discharge are 1.697 lower in individuals who receive CPR prior to admission (versus not receiving CPR), when the values of the other variables do not change.
>
> The slope coefficient for creatinine indicates that the estimated log odds of survival to discharge are 1.133 lower in individuals with creatinine higher than 2.0 mg/dL (versus lower than or equal to), when the values of the other variables do not change.

**c)** Make predictions.
    
**i.** Compare the odds of survival for those who did receive CPR prior to admission to those who did not receive CPR prior to admission.

> [!success]- Answer
> The odds ratio, comparing those who did receive CPR to those who did not, can be directly calculated from the slope coefficient: $\exp(-1.697) = 0.183$. It can be easier to interpret the reciprocal, $\exp(1.697) = 5.46$. The odds of survival to discharge for those who do not receive CPR prior to admission are almost 6 times as large as those for patients who do receive CPR prior to ICU admission.

**ii.** Compare the odds of survival for those who had elevated creatinine level beyond 2.0 mg/dL to those who did not.

> [!success]- Answer
> The odds ratio, comparing those who did have creatinine above 2.0 mg/dL to those who did not, can be directly calculated from the slope coefficient: $\exp(-1.133) = 0.322$, or $\exp(1.133) = 3.105$. The odds of survival to discharge for those who have creatinine under or equal to 2.0 mg/dL are about 3 times as large as the odds of survival to discharge for those who have creatinine over 2.0 mg/dL.

**iii.** Calculate the odds of survival for a 65-year-old individual who did not receive CPR prior to admission and had creatinine level of 1.1 mg/dL. Is this individual more likely to survive than not survive?

> [!success]- Answer
> The odds of survival for the described individual are $\exp(3.329 - (0.0281)(65) - (1.697)(0) - (1.133)(0)) = 4.480.$ Since odds greater than 1 correspond to probability greater than 0.50, this individual is more likely to survive than not survive.

**iv.** Compare the odds of survival for a 30-year-old individual who received CPR prior to admission and had creatinine level of 1.5 mg/dL to the odds of survival for the individual described in part iii.

> [!success]- Answer
> The odds of survival for the described 30-year-old individual are $\exp(3.329 - (0.0281)(30) - (1.697)(1) - (1.133)(0)) = 2.199$. The odds ratio, comparing the 65-year-old to the 30-year-old, is 2.04; the odds of the older individual surviving to discharge are about twice as large as the those of the younger individual surviving to discharge.
>
> ```python
> print(np.exp(-1.697), np.exp(1.697))  # cpr
> print(np.exp(-1.133), np.exp(1.133))  # cre
>
> model_1 = smf.logit("lived ~ age + cpr + cre", data=icu).fit(disp=0)
>
> # odds for two patients
> patients = pd.DataFrame({"age": [65, 30], "cpr": ["No", "Yes"], "cre": ["<= 2.0", "<= 2.0"]})
> odds = np.exp(model_1.predict(patients, which="linear"))
> print(odds)
>
> # odds ratio, first patient compared with the second
> print(odds[0] / odds[1])
> ```
>
> Output:
>
> ```text
> 0.18323239752344386 5.4575501577009815
> 0.32206560885008 3.1049574140202445
> 0    4.479995
> 1    2.198713
> dtype: float64
> 2.0375536539648693
> ```

**d)** Identify the significant predictors of survival to discharge from this model.

> [!success]- Answer
> The significant predictors of survival to discharge are age and prior CPR; each have $p$-value lower than 0.05.
>
> ```python
> model_1.summary().tables[1]
> ```
>
> Output:
>
> ```text
>                  coef  std err       z  P>|z|  [0.025  0.975]
> Intercept      3.3290    0.749   4.446  0.000   1.861   4.797
> cpr[T.Yes]    -1.6968    0.621  -2.730  0.006  -2.915  -0.479
> cre[T.> 2.0]  -1.1333    0.702  -1.615  0.106  -2.509   0.242
> age           -0.0281    0.011  -2.502  0.012  -0.050  -0.006
> ```

**2.** Fit a model for predicting survival to discharge from age, CPR prior to admission, and the interaction between age and CPR prior to admission.

> [!success]- Code
> ```python
> smf.logit("lived ~ age * cpr", data=icu).fit(disp=0).params
> ```
>
> Output:
>
> ```text
> Intercept         3.041958
> cpr[T.Yes]        3.722935
> age              -0.024767
> age:cpr[T.Yes]   -0.094188
> dtype: float64
> ```

**a)** Interpret the slope of the interaction term.

> [!success]- Answer
> The slope of the interaction term indicates the association between estimated log odds of survival to discharge and age is more negative for individuals who received CPR prior to admission compared to those who did not receive CPR prior to admission. In other words, an increase in age is associated with a greater decrease in log odds of survival for patients who received CPR. The slope coefficient for age is -0.0248 in the group who did not receive prior CPR, and $-0.0248 - 0.0942 = -0.119$ in the group who received prior CPR.

**b)** Assess whether this model is a better parsimonious model than the one from Question 1.

> [!success]- Answer
> The AIC of this model is 189.1, while the AIC of the earlier model is 189.5. By only a very slim margin, AIC indicates that this model is a better parsimonious model.
>
> ```python
> model_interact = smf.logit("lived ~ age * cpr", data=icu).fit(disp=0)
>
> print(model_1.aic)
> print(model_interact.aic)
> ```
>
> Output:
>
> ```text
> 189.46552282858397
> 189.1096505104307
> ```

**3.** Consider two additional variables: the level of consciousness at admission (`loc`) and whether infection was probable (`inf`).

**a)** Explore the relationship of each variable with survival to discharge.
    
**i.** Create a two-way table; explore the relationship of level of consciousness at admission and survival to discharge. Summarize your findings.

> [!success]- Answer
> The proportion of individuals who survive to discharge of those who enter conscious is $158/185 = 0.85$. No individuals who entered in a stupor survived to discharge. Of the individuals who entered in a coma, $2/10 = 0.20$ survived to discharge.

**ii.** Create a two-way table; explore the relationship of probable infection at admission and survival to discharge. Summarize your findings.

> [!success]- Answer
> The proportion of individuals who survived to discharge when infection was not probable is $100/116 = 0.86$. The proportion of individuals who survived when infection was probable is $60/84 = 0.71$.
>
> ```python
> print(pd.crosstab(icu["sta"], icu["loc"], rownames=["Survival"], colnames=["Consciousness"], margins=True))
> print(pd.crosstab(icu["sta"], icu["inf"], rownames=["Survival"], colnames=["Infection"], margins=True))
> ```
>
> Output:
>
> ```text
> Consciousness  Nothing  Stupor  Coma  All
> Survival
> Lived              158       0     2  160
> Died                27       5     8   40
> All                185       5    10  200
> Infection   No  Yes  All
> Survival
> Lived      100   60  160
> Died        16   24   40
> All        116   84  200
> ```

**b)** Fit a logistic regression model to predict survival to discharge from age, prior CPR, probable infection, and level of consciousness.

**i.** Write the model equation.

> [!success]- Answer
> $$\begin{align*}
> \log\left[\frac{\hat{p}( \text{status = lived} |\text{age, cpr, inf, loc})}{1 - \hat{p}(\text{status = lived} | \text{age, cpr, inf, loc})}\right] =& 2.865 - 0.0277(age) -1.0945(cpr_{yes}) \\
> & \quad - 0.705(inf_{yes}) - 18.381(loc_{stupor}) -2.637(loc_{coma})
> \end{align*}$$
>
> $$\begin{align*}
> \log(\widehat{\text{odds}}\text{ of lived | age, cpr, inf, loc}) =& 2.865 - 0.0277(age) -1.0945(cpr_{yes}) - 0.705(inf_{yes}) \\
> & \quad - 18.381(loc_{stupor}) -2.637(loc_{coma})
> \end{align*}$$

**ii.** Interpret the slope coefficients.

> [!success]- Answer
> The coefficient for age indicates that an increase of 1 year of age is associated with a decrease in estimated log odds of survival of 0.0277, when the values of the other variables do not change.
>
> The coefficient for prior CPR indicates that the estimated log odds of survival for an individual who received CPR prior to admission are 1.094 lower than those for an individual who did not receive prior CPR, when the values of the other variables do not change.
>
> The coefficient for probable infection indicates that the estimated log odds of survival for an individual for whom infection is probable are 0.705 lower than those for an individual for whom infection is not probable, when the values of the other variables do not change.
>
> The coefficient for stupor indicates that the estimated log odds of survival for an individual who entered the ICU in a stupor are 18.381 lower than those for an individual who entered conscious, when the values of the other variables do not change.
>
> The coefficient for coma indicates that the estimated log odds of survival for an individual who entered the ICU in a coma are 2.637 lower than those for an individual who entered conscious, when the values of the other variables do not change.

**iii.** Examine the output of `.summary()`. Do you notice anything surprising or unexpected?

> [!success]- Answer
> The estimate and standard error for stupor are extremely large (-18.381 and 1052.97, respectively). The $p$-value is insignificant, yet the earlier table showed that of the 5 individuals admitted in a stupor, none survived. It seems the model should indicate that the odds of survival for individuals who entered in a stupor are very different from the odds of survival for individuals who entered conscious.
>
> The logistic regression model fails when there are empty or near empty cells for a particular variable; in this case, there were no observations of individuals who entered in a stupor and survived to discharge. The large standard error reflects the lack of precision in the estimate of the slope coefficient and leads to the very large $p$-value. This example illustrates the importance of examining data prior to fitting a model so as to be able to anticipate potential problems.
>
> One possible solution is to collapse the levels of `loc` and create a binary version of the variable that records only whether or not a patient was conscious at admission.
>
> ```python
> # "inf" would be read as infinity in a formula, so give the column another name
> icu["infection"] = icu["inf"]
>
> # expect a convergence warning: nobody in the stupor group survived, so its slope has no finite estimate
> model_2 = smf.logit("lived ~ age + cpr + infection + loc", data=icu).fit(disp=0, maxiter=100)
> print(model_2.summary())
> ```
>
> Output:
>
> ```text
>                            Logit Regression Results
> ==============================================================================
> Dep. Variable:                  lived   No. Observations:                  200
> Model:                          Logit   Df Residuals:                      194
> Method:                           MLE   Df Model:                            5
> Date:                Mon, 28 Dec 2026   Pseudo R-squ.:                  0.2396
> Time:                        14:17:01   Log-Likelihood:                -76.102
> converged:                      False   LL-Null:                       -100.08
> Covariance Type:            nonrobust   LLR p-value:                 3.625e-09
> ====================================================================================
>                        coef    std err          z      P>|z|      [0.025      0.975]
> ------------------------------------------------------------------------------------
> Intercept            3.8652      0.862      4.483      0.000       2.175       5.555
> cpr[T.Yes]          -1.0945      0.760     -1.441      0.150      -2.584       0.395
> infection[T.Yes]    -0.7046      0.420     -1.676      0.094      -1.529       0.119
> loc[T.Stupor]      -25.5682   6.31e+04     -0.000      1.000   -1.24e+05    1.24e+05
> loc[T.Coma]         -2.6369      0.868     -3.037      0.002      -4.339      -0.935
> age                 -0.0277      0.013     -2.208      0.027      -0.052      -0.003
> ====================================================================================
> ```

**c)** Run the code below to create a binary version of `loc` that records whether or not an individual was conscious upon being admitted to the ICU. Fit the model from part b) using `loc_binary`.
    
**i.** Interpret the slope coefficient of `loc_binary`.

```python
# create the loc_binary variable, combining the two unconscious categories
icu["loc_binary"] = np.where(icu["loc"] == "Nothing", "Conscious", "Unconscious")

# "inf" would be read as infinity in a formula, so give the column another name
icu["infection"] = icu["inf"]

# fit the model
```

> [!success]- Answer
> The estimated log odds of survival for a patient who enters the ICU unconscious (either in stupor or coma) are 3.372 lower than a patient who enters the ICU conscious.

**ii.** Compare the odds of survival for a 50-year-old versus a 30-year-old, if infection was probable for both, and both received CPR prior to admission and entered the ICU conscious.

> [!success]- Answer
> Since the values of the other variables in the model remain constant, it is possible to directly compare the odds via the slope coefficient for age. The slope coefficient represents the log of the odds ratio for a change of one year, when other variables are held constant. The odds ratio, comparing the younger individual to the older individual, is $\exp(0.0267 \times (50-30)) = 1.71$; the odds of survival to discharge for the 30-year-old are 1.7 times as large as the odds of survival for the 50-year-old.

**iii.** Suppose that a 70-year-old individual enters the ICU: CPR was administered prior to admission, they entered the ICU conscious, and infection was probable. Suppose that a 40-year-old enters the ICU: CPR was not administered prior to admission, they entered the ICU unconscious, and infection was not probable. Compare the odds of survival for these two individuals.

> [!success]- Answer
> The estimated odds of survival for the older individual are 1.308; the estimated odds of survival for the younger individual are 2.506. The odds ratio, comparing the older individual to the younger individual, is 2.51; the odds of survival to discharge for the older individual are about 2.5 times as large as the odds of survival to discharge for the younger individual.
>
> ```python
> # combine the two unconscious categories
> icu["loc_binary"] = np.where(icu["loc"] == "Nothing", "Conscious", "Unconscious")
>
> model_3 = smf.logit("lived ~ age + cpr + infection + loc_binary", data=icu).fit(disp=0)
> print(model_3.params)
>
> # odds ratio for a 20-year difference in age
> print(np.exp(model_3.params["age"] * (50 - 30)), np.exp(-model_3.params["age"] * (50 - 30)))
>
> # compare two patients
> patients = pd.DataFrame({"age": [70, 40], "cpr": ["Yes", "No"], "infection": ["Yes", "No"],
>                          "loc_binary": ["Conscious", "Unconscious"]})
> odds = np.exp(model_3.predict(patients, which="linear"))
> print(odds)
> print(odds[0] / odds[1])
> ```
>
> Output:
>
> ```text
> Intercept                    3.791417
> cpr[T.Yes]                  -0.943704
> infection[T.Yes]            -0.707721
> loc_binary[T.Unconscious]   -3.372174
> age                         -0.026738
> dtype: float64
> 0.585808169730437 1.7070434515451631
> 0    1.307768
> 1    0.521898
> dtype: float64
> 2.5057926466485885
> ```

**d)** Assess whether the model from part c) is a better parsimonious model than the model fit in Question 1.

> [!success]- Answer
> The model from part c) has a lower AIC than the model from Question 1 (164.8 versus 189.5), so the model from part c) is a better parsimonious model. The addition of probable infection and level of consciousness (and removal of creatinine) result in a better predictive model; i.e., these additional variables are 'worth' adding.
>
> ```python
> print(model_1.aic)
> print(model_3.aic)
> ```
>
> Output:
>
> ```text
> 189.46552282858397
> 164.80706338313217
> ```

---

[← Lab 1: Simple Logistic Regression](9-1_simple.md) · [All labs](labs.md)
