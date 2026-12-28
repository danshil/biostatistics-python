# Analysis of Variance (ANOVA)

[← Lab 2: Statistical Power](5-2_power.md) · [All labs](labs.md) · [Lab 4: Multiple Testing →](5-4_multiple_testing.md)

*Chapter 5: Inference for numerical data*

**Topics:** ANOVA F-test; Adjustment for multiple comparisons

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

The first lab in this chapter introduced the two-group independent $t$-test as a method for comparing the means of two groups. In some settings, it is useful to compare the means across more than two groups. The methodology behind a two-group independent $t$-test can be generalized to a procedure called **analysis of variance (ANOVA)**. Assessing whether the means across several groups are equal by conducting a single hypothesis test rather than multiple two-sample tests is important for controlling the overall Type I error rate. 

The material in this lab corresponds to Section 5.5 of *OpenIntro Biostatistics*.

### FAMuSS: comparing change in non-dominant arm strength by *ACTN3* genotype

*Is change in non-dominant arm strength after resistance training associated with genotype?*

In the Functional polymorphisms Associated with Human Muscle Size and Strength study (FAMuSS), researchers examined the relationship between muscle strength and genotype at a particular location on the *ACTN3* gene. The `famuss` dataset contains a subset of data from the study. 

The percent change in non-dominant arm strength, comparing strength after resistance training to before training, is stored as `ndrm_ch`. There are three possible genotypes (CC, CT, TT) at the *r577x* position on the *ACTN3* gene; genotype is stored as `actn3_r577x`.

**1.** Load the data. Create a plot that shows the association between change in non-dominant arm strength and *ACTN3* genotype. Describe what you see.

```python
# load the data
famuss = load_data("famuss")

# create a plot
```

> [!success]- Answer
> Change in non-dominant arm strength seems positively associated with presence of the `T` allele; `TT` individuals have higher median `ndrm_ch` than `CT` and `CC` individuals, and `CT` individuals have higher median `ndrm_ch` than `CC` individuals.
>
> ```python
> famuss = load_data("famuss")
>
> famuss.boxplot(column="ndrm_ch", by="actn3_r577x", grid=False, figsize=(5, 4))
> plt.suptitle("")
> plt.show()
> ```
>
> ![output of the code above](images/lab-5-3-46.webp)

**2.** Assess whether the assumptions for conducting an ANOVA are reasonably satisfied: 1) observations are independent within and across groups, 2) the data within each group are nearly normal, and 3) the variability across the groups is about equal.

> [!success]- Answer
> It is reasonable to assume that the observations are independent within and across groups; it is unlikely that participants in the study were related, or that data collection was carried out in a way that one participant's change in arm strength could influence another's. Based on the Q-Q plots, there is evidence of moderate right skew; the data does not follow a normal distribution very closely, but could be considered to 'loosely' follow a normal distribution.
>
> In a more advanced course, it can be shown that the ANOVA procedure still holds with deviations from normality when sample sizes are moderately large. Additionally, a more advanced course would discuss appropriate transformations to induce normality.
>
> The variance between groups is roughly constant.
>
> ```python
> # check normality
> fig, axes = plt.subplots(1, 3, figsize=(10, 3.2))
> for ax, (genotype, group) in zip(axes, famuss.groupby("actn3_r577x", observed=True)):
>     stats.probplot(group["ndrm_ch"], plot=ax)
>     ax.set_title(f"Q-Q for {genotype} genotype")
> plt.tight_layout()
> plt.show()
>
> # check equal variance
> famuss.groupby("actn3_r577x", observed=True)["ndrm_ch"].var()
> ```
>
> ![output of the code above](images/lab-5-3-47.webp)
>
> Output:
>
> ```text
> actn3_r577x
> CC     897.366711
> CT    1104.331124
> TT    1273.871238
> Name: ndrm_ch, dtype: float64
> ```

**3.** Conduct a hypothesis test to address the question of interest. Let $\alpha = 0.05$.

**a)** Let the parameters $\mu_{CC}$, $\mu_{CT}$, and $\mu_{TT}$ represent the population mean change in non-dominant arm strength for individuals of the corresponding genotype. State the null and alternative hypotheses.

> [!success]- Answer
> The null hypothesis is that mean percent change in non-dominant arm strength is equal across the three genotypes, $H_0: \mu_{CC} = \mu_{CT} = \mu_{TT}$. The alternative hypothesis is that at least one group has mean percent change in non-dominant arm strength that is different from the other groups.

**b)** Use `sm.stats.anova_lm()` to compute the $F$-statistic and $p$-value. Interpret the $p$-value.

> [!success]- Answer
> The $F$-statistic is 3.231, and the $p$-value is 0.0402. The $p$-value is less than 0.05; there is sufficient evidence to reject the null in favor of the alternative, and conclude that there is a difference in population mean change in non-dominant arm change between the groups.
>
> ```python
> model = smf.ols("ndrm_ch ~ actn3_r577x", data=famuss).fit()
> sm.stats.anova_lm(model)
> ```
>
> Output:
>
> ```text
>                 df         sum_sq      mean_sq        F    PR(>F)
> actn3_r577x    2.0    7043.238297  3521.619149  3.23078  0.040225
> Residual     592.0  645292.564493  1090.021224      NaN       NaN
> ```

**c)** Complete the analysis using pairwise comparisons.
    
**i.** What is the appropriate significance level $\alpha^{\star}$ for the individual comparisons, as per the Bonferroni correction?

$$\alpha^{\star} = \alpha/K, \text{where } K = \frac{k(k-1)}{2} \text{for }k\text{ groups}$$

```python
alpha = ...
k = ...
K = (k * (k - 1)) / 2
alpha_star = alpha / K
alpha_star
```

> [!success]- Answer
> With $k = 3$ comparisons, $K = 3$. Thus, $\alpha^{\star} = 0.05/3 = 0.0167$.
>
> ```python
> alpha = 0.05
> k = 3
> K = (k * (k - 1)) / 2
> alpha_star = alpha / K
> alpha_star
> ```
>
> Output:
>
> ```text
> 0.016666666666666666
> ```

**ii.** Use `.t_test_pairwise()` to conduct the pairwise two-sample $t$-tests.

```python
# method="bonferroni" adds a column of corrected p-values
model.t_test_pairwise(..., method="bonferroni").result_frame
```

> [!success]- Code
> ```python
> # p-values without a correction, then with the Bonferroni correction
> print(model.t_test_pairwise("actn3_r577x", method="bonferroni").result_frame[["P>|t|", "pvalue-bonferroni"]])
> ```
>
> Output:
>
> ```text
>           P>|t|  pvalue-bonferroni
> CT-CC  0.179011           0.537034
> TT-CC  0.011282           0.033845
> TT-CT  0.144464           0.433393
> ```

**iii.** Summarize the results.

> [!success]- Answer
> A conclusion can be made by either comparing the unadjusted $p$-values to $\alpha^\star$, or comparing the adjusted $p$-values to $\alpha$. When the Bonferroni correction is applied in `.t_test_pairwise()`, statsmodels multiplies the $p$-value by $K$. Comparing a $p$-value to $\alpha/K$ is equivalent to comparing the quantity $(K \times p\text{-value})$ to $\alpha$.
>
> Only the `CC` versus `TT` comparison results in a $p$-value less than $\alpha^{\star} = 0.0167$. There is evidence that mean strength change for individuals of genotype `CC` and `TT` are different, and that individuals of `TT` genotype have higher mean strength change in the non-dominant arm than `CC` individuals. The other two comparisons did not result in $p$-values less than $\alpha^\star$; thus, there is not evidence that mean strength change in non-dominant arm strength for `CT` individuals is distinguishable from the mean strength change for `CC` or `TT` individuals. In conclusion, the data suggest that having two copies of the T allele is significantly associated with higher mean strength change in the non-dominant arm relative to having two copies of the C allele.

### NHANES: comparing BMI by educational level

*Is body mass index (BMI) associated with educational attainment?*

This section uses data from the National Health and Nutrition Examination Survey (NHANES), a survey conducted annually by the US Centers for Disease Control (CDC). (The dataset was first introduced in Chapter 1, Lab 1 (Introduction to Data).) The dataset `nhanes_samp_adult_500` contains data for 500 participants ages 21 years or older that were randomly sampled from the complete NHANES dataset that contains 10,000 observations.

The variable `BMI` contains BMI information for the study participants. The variable `Education` records the highest level of education obtained: 8$^{th}$ grade, 9$^{th}$ - 11$^{th}$ grade, high school, some college, or college degree.

**4.** Load the data. Create a plot that shows the association between BMI and educational level. Describe what you see.

```python
# load the data
nhanes_samp_adult_500 = load_data("nhanes.samp.adult.500")

# create a plot
```

> [!success]- Answer
> Median BMI is roughly similar across education categories, although median BMI looks lower in the $8^{th}$ grade and college graduate groups.
>
> ```python
> nhanes_samp_adult_500 = load_data("nhanes.samp.adult.500")
>
> nhanes_samp_adult_500.boxplot(column="BMI", by="Education", grid=False, figsize=(8, 4))
> plt.suptitle("")
> plt.show()
> ```
>
> ![output of the code above](images/lab-5-3-48.webp)

**5.** Examine the normality and equal variance assumptions across the groups. Explain why it is advisable to restrict the analysis to participants who have completed at least $9^{th}$ grade.

> [!success]- Answer
> In this sample, there are not many participants in the $8^{th}$ grade category; this affects both the normality and equal variance assumptions. The variance in the $8^{th}$ grade group is small relative to the other groups, and the center of the distribution shows departures from normality. Across the other groups, normality and equal variance are reasonably satisfied. One rule of thumb for assessing equal variance in the ANOVA context is to check the ratio of the largest variance to the smallest variance; a ratio less than 3 is considered acceptable for conducting the ANOVA $F$-test. There are some departures from normality in the tails (specifically, indicating right skew), but the centers are close to what would be expected in a normal distribution.
>
> ```python
> # check equal variance
> print(nhanes_samp_adult_500.groupby("Education", observed=True)["BMI"].agg(["size", "var"]))
>
> # check normality
> fig, axes = plt.subplots(2, 3, figsize=(10, 6.4))
> for ax, (level, group) in zip(axes.flat, nhanes_samp_adult_500.groupby("Education", observed=True)):
>     stats.probplot(group["BMI"].dropna(), plot=ax)
>     ax.set_title(f"Q-Q for {level}")
> axes.flat[-1].axis("off")
> plt.tight_layout()
> plt.show()
> ```
>
> Output:
>
> ```text
>                 size        var
> Education
> 8th Grade         32  16.668600
> 9 - 11th Grade    68  72.918314
> High School       94  44.009452
> Some College     148  46.717819
> College Grad     157  42.171015
> ```
>
> ![output of the code above](images/lab-5-3-49.webp)

**6.** Conduct a hypothesis test to address the question of interest. Let $\alpha = 0.05$. Summarize the conclusions.

> [!success]- Answer
> The $p$-value is 0.30, which is greater than $\alpha = 0.05$. There is not evidence to suggest that BMI is associated with educational level for individuals who have completed at least $9^{th}$ grade. The observed discrepancy in the mean BMI across groups is not implausible if the population means are equal (i.e., $\mu_{9-11} = \mu_{HS} = \mu_{SC} = \mu_{CG}$).
>
> Note that since the $F$-test did not reject the null hypothesis, the analysis does not proceed to pairwise testing.
>
> ```python
> model = smf.ols("BMI ~ Education", data=nhanes_samp_adult_500).fit()
> sm.stats.anova_lm(model)
> ```
>
> Output:
>
> ```text
>               df        sum_sq    mean_sq         F    PR(>F)
> Education    4.0    225.592929  56.398232  1.215875  0.303101
> Residual   491.0  22774.976471  46.384881       NaN       NaN
> ```

### Chick weights: comparing weight across feed supplements

Chicken farming is a multi-billion dollar industry, and any methods that increase the growth rate of young chicks can reduce consumer costs while increasing company profits. An experiment was conducted to measure and compare the effectiveness of various feed supplements on the growth rate of chicks. Newly hatched chicks were randomly allocated into groups, and each group was given a different feed supplement. 

The `chickwts` dataset contains the weight in grams of chicks at six weeks of age. For simplicity, this analysis will be limited to four types of feed supplements: linseed, meatmeal, soybean, and sunflower.

**7.** Run the following code to load the `chickwts` dataset and subset the data for the four feed supplements of interest.

```python
# load the data
chickwts = load_data("chickwts")

# keep four of the feed types
chickwts = chickwts[chickwts["feed"].isin(["linseed", "meatmeal", "soybean", "sunflower"])]
```

**8.** Analyze the data and report the results. Using language accessible to a non-statistician, discuss which feed supplement(s) is/are the most effective for increasing chick weight.

> [!success]- Answer
> The equal variance assumption is reasonably satisfied. Based on the design of the experiment, it is reasonable to assume that the observations are independent within and between groups. Since sample size is small, it is difficult to assess normality; however, physical measures like weight and height are usually normally distributed.
>
> The $F$-test $p$-value is highly significant; there is sufficient evidence to reject the null that all group means are the same. Two of the pairwise tests result in signficant $p$-values: sunflower versus linseed and sunflower versus soybean.
>
> Based on these results, it is possible to recommend sunflower over either linseed or soybean; chicks fed on sunflower are about 80-100 g heavier at six weeks of age than those fed on linseed or soybean. There is less clear evidence in favor of sunflower over meatmeal, as the 50 g difference in average chick weight between the sunflower and meatmeal groups observed in this study may simply be due to random fluctuation.
>
> Note: A more detailed recommendation to a chicken farmer could discuss additional points, such as whether sunflower or meatmeal is more cost-effective as a feed supplement. A follow-up experiment might be conducted with a larger sample size and designed to specifically assess sunflower and meatmeal.
>
> ```python
> # check the group sizes, means, and variances
> print(chickwts.groupby("feed")["weight"].agg(["size", "mean", "var"]))
>
> # check normality
> fig, axes = plt.subplots(2, 2, figsize=(8, 6.4))
> for ax, (feed, group) in zip(axes.flat, chickwts.groupby("feed")):
>     stats.probplot(group["weight"], plot=ax)
>     ax.set_title(f"Q-Q for {feed}")
> plt.tight_layout()
> plt.show()
>
> # conduct the ANOVA
> model = smf.ols("weight ~ feed", data=chickwts).fit()
> print(sm.stats.anova_lm(model))
>
> # pairwise comparisons
> print(model.t_test_pairwise("feed", method="bonferroni").result_frame["pvalue-bonferroni"])
> ```
>
> Output:
>
> ```text
>            size        mean          var
> feed
> linseed      12  218.750000  2728.568182
> meatmeal     11  276.909091  4212.090909
> soybean      14  246.428571  2929.956044
> sunflower    12  328.916667  2384.992424
> ```
>
> ![output of the code above](images/lab-5-3-50.webp)
>
> Output:
>
> ```text
>             df         sum_sq       mean_sq         F    PR(>F)
> feed       3.0   80940.903834  26980.301278  8.897244  0.000097
> Residual  45.0  136459.504329   3032.433430       NaN       NaN
> meatmeal-linseed      0.089823
> soybean-linseed       1.000000
> sunflower-linseed     0.000077
> soybean-meatmeal      1.000000
> sunflower-meatmeal    0.171240
> sunflower-soybean     0.002532
> Name: pvalue-bonferroni, dtype: float64
> ```

---

[← Lab 2: Statistical Power](5-2_power.md) · [All labs](labs.md) · [Lab 4: Multiple Testing →](5-4_multiple_testing.md)
