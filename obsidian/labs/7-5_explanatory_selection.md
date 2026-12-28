# Model Selection for Explanatory Models

[← Lab 4: Interaction](7-4_interaction.md) · [All labs](labs.md) · [Lab notes →](8-0_lab_notes.md)

*Chapter 7: Multiple linear regression*

**Topics:** Building explanatory models; Transforming variables; Model comparison with adjusted R²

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

In previous labs, multiple regression modeling was shown in the context of estimating an association while adjusting for possible confounders. This lab introduces explanatory modeling, in which the goal is to construct a model that explains the observed variation in the response variable. Explanatory modeling is concerned with identifying predictors associated with the response; there is no pre-specified primary predictor of interest.

The material in this lab corresponds to Section 7.8 in *OpenIntro Biostatistics*.

### Introduction

Approaches to model selection vary from those based on careful study of a relatively small set of predictors to purely algorithmic methods that screen a large set of predictors and choose a final model by optimizing a numerical criterion. This course discusses model selection in the context of a small set of potential predictors.

Model selection for explanatory modeling follows these general steps:

**1.** *Data exploration*. Examine both the distributions of individual variables and the relationships between variables.
  

**2.** *Initial model fitting*. Fit an initial model with the predictors that seem most highly associated with the response variable, based on the data exploration.
  

**3.** *Model comparison*. Work towards a model with the highest adjusted $R^2$. 
  

**4.** *Model assessment*. Use residual plots to assess the fit of the final model.
  
The process behind model selection will be illustrated with a case study in which a regression model is built to examine the association between the abundance of forest birds in a habitat patch and features of a patch.

### Background Information

Habitat fragmentation is the process by which a habitat in a large contiguous space is divided into smaller, isolated pieces. Smaller patches of habitat are only able to support limited populations of organisms, which reduces genetic diversity and overall population fitness. Ecologists study habitat fragmentation to understand its effect on species abundance. 

The `forest_birds` dataset contains a subset of the variables from a 1987 study analyzing the effect of habitat fragmentation on bird abundance in the Latrobe Valley of southeastern Victoria, Australia. (Loyn, R.H. 1987. "Effects of patch area and habitat on bird abundances, species numbers and tree health in fragmented Victorian forests." Printed in Nature Conservation: The Role of Remnants of Native Vegetation. Saunders DA, Arnold GW, Burbridge AA, and Hopkins AJM eds. Surrey Beatty and Sons, Chipping Norton, NSW, 65-77, 1987.)

The dataset consists of the following variables, measured for each of the 57 patches.

- `abundance`: average number of forest birds observed in the patch, as calculated from several independent 20-minute counting sessions. 

- `patch_area`: patch area, measured in hectares. 1 hectare is 10,000 square meters and approximately 2.47 acres.

- `dist_nearest`: distance to the nearest patch, measured in kilometers.

- `dist_larger`: distance to the nearest patch larger than the current patch, measured in kilometers.

- `altitude`: patch altitude, measured in meters above sea level.

- `grazing_intensity`: extent of livestock grazing, recorded as either "light", "less than average", "average", "moderately heavy", or "heavy". 

- `year_of_isolation`: year in which the patch became isolated due to habitat fragmentation.

- `yrs_isolation`: number of years since patch became isolated due to habitat fragmentation. (The Loyn study completed data collection in 1983;  $`yrs_isolation` = 1983 - `year_of_isolation`$.)

### Data exploration

**1.** Identify the variables in the dataset relevant for modeling the relationship between species abundance and features of a habitat; that is, the response variable and the potential predictor variables.

> [!success]- Answer
> The response variable is `abundance`; this variable contains information on the average number of birds observed in a particular patch over several independent 20-minute counting sessions. There are six potential predictor variables: patch area, distance to the nearest patch, distance to the nearest patch larger than the current patch, patch altitude, grazing intensity, and number of years since isolation. The variable `year_of_isolation` is used to calculate the more informative variable, `yrs_isolation`, which is a measure of the number of years the patch became isolated as of the time the study was conducted.

**2.** Explore the distribution of each variable with numerical and graphical summaries.

```python
# load the data
forest_birds = load_data("forest.birds")

# graphical summaries

# numerical summaries
```

**a)** Briefly describe the distribution of each variable.

> [!success]- Answer
> Bird abundance ranges from 1.5 to 39.6, with a mean of 21.0. The distribution of bird abundance is bimodal, with modes at small values of abundance and at between 25 and 30 birds.
>
> There is right skewing visible in patch area, distance to nearest patch, distance to larger patch, and years of isolation. The right skewing is particularly notable for patch area; 75% of patches have area lower than 30 hectares, but a few patches have area well past 500 hectares. The altitude variable is roughly symmetric, centered around a mean of 146.2 meters above sea level. The grazing intensity variable indicates that the three largest categories are light grazing, average grazing, and heavy grazing.
>
> ```python
> forest_birds = load_data("forest.birds")
>
> fig, axes = plt.subplots(1, 2, figsize=(8, 3.6))
> axes[0].hist(forest_birds["abundance"], bins=9)
> axes[0].set(title="Forest Bird Abundance", xlabel="Abundance")
> axes[1].boxplot(forest_birds["abundance"])
> axes[1].set(title="Forest Bird Abundance", ylabel="Abundance")
> plt.show()
> ```
>
> ![Forest Bird Abundance](images/lab-7-5-94.webp)
>
> ```python
> fig, axes = plt.subplots(2, 3, figsize=(10, 6))
> variables = {
>     "patch_area": "Area (hectares)",
>     "altitude": "Altitude (m above sea level)",
>     "dist_nearest": "Distance to nearest patch",
>     "dist_larger": "Distance to larger patch",
>     "yrs_isolation": "Years of isolation",
> }
> for ax, (name, label) in zip(axes.flat, variables.items()):
>     ax.hist(forest_birds[name], bins=9)
>     ax.set_xlabel(label)
>
> forest_birds["grazing_intensity"].value_counts(sort=False).plot.bar(ax=axes.flat[-1], rot=30)
> axes.flat[-1].set_xlabel("Extent of grazing")
> plt.tight_layout()
> plt.show()
> ```
>
> ![Extent of grazing](images/lab-7-5-95.webp)
>
> ```python
> print(forest_birds[["abundance", "patch_area", "altitude", "dist_nearest",
>                     "dist_larger", "yrs_isolation"]].describe().round(2))
> print(forest_birds["grazing_intensity"].value_counts(sort=False))
> ```
>
> Output:
>
> ```text
>        abundance  patch_area  altitude  dist_nearest  dist_larger  yrs_isolation
> count      56.00       56.00     56.00         56.00        56.00          56.00
> mean       19.51       69.27    146.25        240.36       733.32          33.25
> std        10.73      266.10     43.53        219.10       916.08          25.58
> min         1.50        0.10     60.00         26.00        26.00           7.00
> 25%        12.40        2.00    120.00         93.00       158.25          17.00
> 50%        21.05        7.50    140.00        234.00       338.50          20.50
> 75%        28.30       29.75    182.50        333.25       913.75          55.50
> max        39.60     1771.00    260.00       1427.00      4426.00          93.00
> grazing_intensity
> light                13
> less than average     8
> average              15
> moderately heavy      7
> heavy                13
> Name: count, dtype: int64
> ```

**b)** A common technique to improve model fit in linear regression (particularly in regards to achieving approximate linearity) is to transform variables that exhibit skew. A natural log transformation can help induce symmetry in right-skewed variables.
    
Identify which variables could benefit from a natural log transformation. Apply the transformation and use the transformed version going forward.

```python
# transform variables using np.log()
forest_birds["log_area"] = np.log(forest_birds["patch_area"])
```

> [!success]- Answer
> The variables patch area, distance to nearest patch, distance to larger patch, and years of isolation should be log-transformed.
>
> ```python
> forest_birds["log_area"] = np.log(forest_birds["patch_area"])
> forest_birds["log_dist_nearest"] = np.log(forest_birds["dist_nearest"])
> forest_birds["log_dist_larger"] = np.log(forest_birds["dist_larger"])
> forest_birds["log_yrs_isolation"] = np.log(forest_birds["yrs_isolation"])
> ```

**c)** Examine the relationships between the predictor and response variables, as well as the relationships between predictor variables.
    
**i.** Run the code below to create a scatterplot matrix. Each subplot in the matrix is a simple scatterplot; the variable names are listed along the diagonal of the matrix and the diagonal divides the matrix into symmetric plots.
        
Describe what you see. Which variables seem to be strongly associated with the response? Do any predictor variables seem strongly associated with each other?

> [!success]- Answer
> The plots in the first row show the relationships between abundance and the predictors. There is a strong positive association between `abundance` and `log_area` and a moderate negative association between `abundance` and `log_yrs_isolation`. Both distance variables seem weakly positively associated with `abundance`. There is high variance of `abundance` and somewhat similar centers for the first for grazing intensity categories, but abundance does clearly tend to be lower in the highest category than the others.
>
> The distance variables appear strongly associated; a model may only need one of the two, as they may be essentially "redundant" in explaining variability in the response variable. In this case, however, since both are only weakly associated with the response, both may be unnecessary in a model.

**ii.** Run the code below to create a correlation matrix. Confirm that the numerical summaries cohere with what you observed from the graphical summaries.

> [!success]- Answer
> A numerical approach confirms some of the features observable from the graphical summaries. Correlations between `abundance` and `log_area` and between `abundance` and `log_yrs_isolation` are relatively high, at 0.74 and -0.48, respectively. In contrast, the correlations between bird abundance and the distance variables are much smaller, at 0.13 and 0.12. Additionally, the two distance variables have correlation of 0.60.

```python
plot_data = forest_birds[["abundance", "log_area", "log_dist_nearest", "log_dist_larger",
                          "altitude", "log_yrs_isolation"]].copy()
# use the category number (1 to 5) to plot grazing intensity
plot_data["grazing_intensity"] = forest_birds["grazing_intensity"].cat.codes + 1

pd.plotting.scatter_matrix(plot_data, figsize=(10, 10))
plt.show()
```

![output of the code above](images/lab-7-5-96.webp)

**ii.** Run the code below to create a correlation matrix. Confirm that the numerical summaries cohere with what you observed from the graphical summaries.

```python
forest_subset = forest_birds[["abundance", "log_area", "log_dist_nearest", "log_dist_larger",
                              "altitude", "log_yrs_isolation"]]
forest_subset.corr()
```

Output:

```text
                   abundance  log_area  log_dist_nearest  log_dist_larger  altitude  log_yrs_isolation
abundance           1.000000  0.740036          0.126723         0.118124  0.385836          -0.479638
log_area            0.740036  1.000000          0.302167         0.382480  0.275143          -0.250611
log_dist_nearest    0.126723  0.302167          1.000000         0.603866 -0.219007           0.022741
log_dist_larger     0.118124  0.382480          0.603866         1.000000 -0.274044           0.149145
altitude            0.385836  0.275143         -0.219007        -0.274044  1.000000          -0.287599
log_yrs_isolation  -0.479638 -0.250611          0.022741         0.149145 -0.287599           1.000000
```

### Initial model fitting

**3.** Based on the data exploration, which predictor variables should be included in an initial model?

> [!success]- Answer
> Based on the data exploration, the initial model should include the variables `log_area`, `altitude`, `log_yrs_isolation`, and `grazing_intensity`.

**4.** Fit the initial model.

> [!success]- Code
> ```python
> model0 = smf.ols("abundance ~ log_area + altitude + log_yrs_isolation + grazing_intensity",
>                  data=forest_birds).fit()
> print(model0.summary())
> ```
>
> Output:
>
> ```text
>                             OLS Regression Results
> ==============================================================================
> Dep. Variable:              abundance   R-squared:                       0.728
> Model:                            OLS   Adj. R-squared:                  0.688
> Method:                 Least Squares   F-statistic:                     18.34
> Date:                Mon, 28 Dec 2026   Prob (F-statistic):           1.29e-11
> Time:                        14:16:53   Log-Likelihood:                -175.43
> No. Observations:                  56   AIC:                             366.9
> Df Residuals:                      48   BIC:                             383.1
> Df Model:                           7
> Covariance Type:            nonrobust
> ==========================================================================================================
>                                              coef    std err          t      P>|t|      [0.025      0.975]
> ----------------------------------------------------------------------------------------------------------
> Intercept                                 14.1509      6.301      2.246      0.029       1.483      26.819
> grazing_intensity[T.less than average]     0.2967      2.992      0.099      0.921      -5.719       6.313
> grazing_intensity[T.average]              -0.1617      2.754     -0.059      0.953      -5.698       5.375
> grazing_intensity[T.moderately heavy]     -1.5936      3.035     -0.525      0.602      -7.696       4.509
> grazing_intensity[T.heavy]               -11.7435      4.337     -2.708      0.009     -20.464      -3.023
> log_area                                   3.1222      0.565      5.528      0.000       1.986       4.258
> altitude                                   0.0080      0.022      0.371      0.713      -0.035       0.051
> log_yrs_isolation                          0.1300      1.919      0.068      0.946      -3.729       3.989
> ==============================================================================
> Omnibus:                        5.919   Durbin-Watson:                   2.162
> Prob(Omnibus):                  0.052   Jarque-Bera (JB):                5.281
> Skew:                          -0.517   Prob(JB):                       0.0713
> Kurtosis:                       4.092   Cond. No.                     1.27e+03
> ==============================================================================
>
> Notes:
> [1] Standard Errors assume that the covariance matrix of the errors is correctly specified.
> [2] The condition number is large, 1.27e+03. This might indicate that there are
> strong multicollinearity or other numerical problems.
> ```

**a)** Report the $R^2$ and adjusted $R^2$ of the model.

> [!success]- Answer
> The $R^2$ of the model is 0.73. The adjusted $R^2$ of the model is 0.69.

**b)** Identify which variables are statistically significant at the $\alpha = 0.05$ level.

> [!success]- Answer
> The variable area (transformed) and one of the categories of grazing intensity.

### Model comparison

**5.** Fit models excluding the predictors that were not statistically significant. Based on comparing the adjusted $R^2$ values, consider whether any of these models are an improvement from the initial model.

> [!success]- Answer
> Models excluding either variable have adjusted $R^2$ of 0.69, while the model excluding both variables has an adjusted $R^2$ of 0.70. This is a small but noticeable increase from the initial model (adjusted $R^2$ of 0.69) which suggests both variables can be dropped from the model. At this point, the working model contains only `log_area` and `grazing_intensity`.
>
> ```python
> model1 = smf.ols("abundance ~ log_area + grazing_intensity + log_yrs_isolation", data=forest_birds).fit()
> print(model1.rsquared_adj)
>
> model2 = smf.ols("abundance ~ log_area + grazing_intensity + altitude", data=forest_birds).fit()
> print(model2.rsquared_adj)
>
> model3 = smf.ols("abundance ~ log_area + grazing_intensity", data=forest_birds).fit()
> print(model3.rsquared_adj)
> ```
>
> Output:
>
> ```text
> 0.6936528242144979
> 0.6944973459910215
> 0.6996749976290426
> ```

**6.** The working model contains the grazing intensity variable. Only one of the coefficients associated with grazing intensity is statistically significant: heavy grazing. Individual categories of a categorical variable cannot simply be dropped, so a data analyst has the choice of leaving the variable as is, or collapsing it into fewer categories.

For this model, it might be useful to collapse grazing-intensity into a two-level variable, with one category corresponding to the original classification of heavy, and another category corresponding to the other four categories. 
    

**a)** Create a plot of abundance versus grazing intensity. Does it seem that the distribution of abundance within the lowest four grazing intensity categories is roughly similar, relative to that within the highest category?

> [!success]- Answer
> Yes, the centers of the distributions of bird abundance in the four lowest categories are roughly similar, with median bird abundance in the 20 to 30 range. The median bird abundance in the heavy grazing patches is much lower, at about 3 birds; as shown in the plot, the entire distribution is shifted lower than the IQRs of the other grazing categories.
>
> ```python
> forest_birds.boxplot(column="abundance", by="grazing_intensity", grid=False, figsize=(6.5, 4), rot=20)
> plt.suptitle("")
> plt.title("Bird Abundance by Grazing Intensity")
> plt.show()
> ```
>
> ![Bird Abundance by Grazing Intensity](images/lab-7-5-97.webp)

**b)** Run the code below to create `grazing_binary`, which has levels `NotHeavy` and `Heavy`.

```python
# combine the lower four categories
forest_birds["grazing_binary"] = np.where(forest_birds["grazing_intensity"] == "heavy", "Heavy", "NotHeavy")
forest_birds["grazing_binary"] = pd.Categorical(forest_birds["grazing_binary"],
                                                categories=["NotHeavy", "Heavy"])
```

**c)** Fit a model with the binary version of grazing intensity. Is this model an improvement over the model with the original version of grazing intensity?

> [!success]- Answer
> The model with the binary version of grazing intensity is an improvement over the previous model; the adjusted $R^2$ increases to 0.71.
>
> ```python
> model4 = smf.ols("abundance ~ log_area + grazing_binary", data=forest_birds).fit()
> model4.rsquared_adj
> ```
>
> Output:
>
> ```text
> np.float64(0.7139772901024746)
> ```

**7.** Check whether incorporating an interaction term improves the model.

> [!success]- Answer
> Incorporating an interaction term does not improve the model; adding an interaction term decreases the adjusted $R^2$ to 0.709.
>
> ```python
> model5 = smf.ols("abundance ~ log_area * grazing_binary", data=forest_birds).fit()
> model5.rsquared_adj
> ```
>
> Output:
>
> ```text
> np.float64(0.7094177590367707)
> ```

**8.** Report the variables in the final model and the model $R^2$.

> [!success]- Answer
> The final model is `model4`, the model with `log_area` and `grazing_binary` as predictors. The model $R^2$ is 0.724.

### Model assessment

**9.** Assess whether the residuals are normally distributed.

```python
# define the final model
final_model = ...

# create a Q-Q plot
```

> [!success]- Answer
> The residuals follow a normal distribution in the center, but fit less well to a normal curve in the tails. There are too many large positive and large negative values, relative to a normal distribution.
>
> ```python
> final_model = model4
>
> stats.probplot(final_model.resid, plot=plt)
> plt.title("Q-Q Plot of Model Residuals")
> plt.show()
> ```
>
> ![Q-Q Plot of Model Residuals](images/lab-7-5-98.webp)

**10.** Run the code below to generate three plots that allow for a closer look at the residuals: a plot of residuals versus predicted abundance, and plots of residuals versus the two predictors.

```python
heavy = forest_birds["grazing_binary"] == "Heavy"
residuals = final_model.resid

fig, axes = plt.subplots(1, 3, figsize=(11, 3.8))
axes[0].scatter(final_model.fittedvalues, residuals, s=18)
axes[0].axhline(0, color="black", linestyle="--")
axes[0].set(xlabel="Predicted Abundance", ylabel="Residual")

axes[1].scatter(forest_birds.loc[~heavy, "log_area"], residuals[~heavy], s=18, label="Not heavy")
axes[1].scatter(forest_birds.loc[heavy, "log_area"], residuals[heavy], s=18, color="tab:red", label="Heavy")
axes[1].axhline(0, color="black", linestyle="--")
axes[1].set(xlabel="log_area", ylabel="Residual")
axes[1].legend()

axes[2].boxplot([residuals[~heavy], residuals[heavy]], tick_labels=["not heavy", "heavy"])
axes[2].set(xlabel="grazing_binary", ylabel="Residual")
plt.tight_layout()
plt.show()
```

![Predicted Abundance](images/lab-7-5-99.webp)

**a)** Recall that the definition of a residual is $e_i = y_i - \hat{y}_i$. Residual values closer to 0 are indicative of a more accurate prediction. In terms of comparing an observed value and a value predicted from a model, what does a large positive residual indicate? What does a large negative residual indicate?

> [!success]- Answer
> A large positive residual occurs when the predicted value from the model is much smaller than the observed value; i.e., the model is underpredicting the value. A large negative residual indicates the model is overpredicting the value, and $\hat{y_i} \gg y_i$.

**b)** Examine the left and middle plot. For what predicted values of bird abundance do large positive residuals tend to occur, versus large negative residuals? For what values of area do large positive residuals versus large negative residuals tend to occur?

> [!success]- Answer
> In the left plot, the large positive residuals occur across the range of predicted values, while the large negative residuals occur around 20 (predicted birds). The middle plot shows that the large positive and negative residuals occur at intermediate values of `log_area`; they occur for values of `log_area` between 0 and 4 or equivalently for values of area between $\exp(0) = 1$ and $\exp(4) = 54.5$ hectares. In the same range, there are also relatively accurate predictions with most residuals being between -5 and 5.

**c)** In the middle plot, patches with heavy grazing are represented with red points. From the middle plot and right plot, assess how prediction error varies between patches where grazing intensity was between "light" and "moderately heavy" versus patches where grazing intensity was heavy.

> [!success]- Answer
> The prediction error is smaller for patches with heavy grazing than for patches where grazing intensity was between "light" and "moderately heavy". Patches with heavy grazing mostly cluster around the $y = 0$ line, with the exception of one point with a residual value of about 10.

### Conclusions

**11.** Summarize the final model; interpret the model coefficients and $R^2$ value.

> [!success]- Answer
> The $R^2$ indicates that the final model explains 72% of the observed variability in bird abundance, which suggests that patch area and extent of grazing (either heavy or not) are important features associated with bird abundance. Larger area is associated with an increaes in abundance; when grazing intensity does not change, the model predicts an increase in average bird abundance by 3.18 birds for every one unit increase in log area (or equivalently, every $\exp(1) = 2.7$ hectares increase in area). A patch with heavy grazing is estimated to have a mean abundance of about 11.58 birds lower than a patch that has not been heavily grazed, assuming the patches are the same size.

```python
print(final_model.summary())
```

Output:

```text
                            OLS Regression Results                            
==============================================================================
Dep. Variable:              abundance   R-squared:                       0.724
Model:                            OLS   Adj. R-squared:                  0.714
Method:                 Least Squares   F-statistic:                     69.65
Date:                Mon, 28 Dec 2026   Prob (F-statistic):           1.47e-15
Time:                        14:16:53   Log-Likelihood:                -175.79
No. Observations:                  56   AIC:                             357.6
Df Residuals:                      53   BIC:                             363.7
Df Model:                           2                                         
Covariance Type:            nonrobust                                         
===========================================================================================
                              coef    std err          t      P>|t|      [0.025      0.975]
-------------------------------------------------------------------------------------------
Intercept                  15.3736      1.451     10.597      0.000      12.464      18.283
grazing_binary[T.Heavy]   -11.5783      1.986     -5.829      0.000     -15.562      -7.595
log_area                    3.1822      0.452      7.035      0.000       2.275       4.089
==============================================================================
Omnibus:                        6.171   Durbin-Watson:                   2.140
Prob(Omnibus):                  0.046   Jarque-Bera (JB):                5.731
Skew:                          -0.512   Prob(JB):                       0.0570
Kurtosis:                       4.186   Cond. No.                         8.59
==============================================================================

Notes:
[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.
```

**12.** Ecologists might be interested in using the model to predict bird abundance based on features of a forest patch. Summarize the model accuracy, in terms accessible to a non-statistician.

> [!success]- Answer
> The final model may not be particularly accurate. For most observations, the predictions made by the model area accurate between $\pm 5$ birds, but there are several instances of overpredictions as high as around 10 birds and underpredictions of about 15 birds. A major weakness of the model is that the accurate and inaccurate predictions occur at similar ranges of area; if the model only tended to be inaccurate at a specific range, such as for small patches, it would be possible to provide clearer advice about when the model should be used. The model does seem to be more reliable for patches with heavy grazing.

Refer to Section 7.8 in *OpenIntro Biostatistics* for a discussion of reasons to avoid using a model with all potential predictor variables in this setting.*

---

[← Lab 4: Interaction](7-4_interaction.md) · [All labs](labs.md) · [Lab notes →](8-0_lab_notes.md)
