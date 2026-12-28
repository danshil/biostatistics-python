# Inference for Two-Way Tables

[← Lab 1: Inference for Binomial Proportions](8-1_proportions.md) · [All labs](labs.md) · [Lab notes →](9-0_lab_notes.md)

*Chapter 8: Inference for categorical data*

**Topics:** The χ² test for independence; Fisher's exact test; Measures of association in two-by-two tables

> [!example]- Setup code
> Run this first. `labkit.py` comes with the notebooks.
>
> ```python
> import matplotlib.pyplot as plt
> import numpy as np
> import pandas as pd
> from scipy import stats
>
> from labkit import book_rng, load_data, plot_style, prop_test
>
> plot_style()
> ```

This lab generalizes inference for binomial proportions to the setting of two-way contingency tables. Hypothesis testing in a two-way table assesses whether the two variables of interest are associated; this approach can be applied to settings with two or more groups and for responses that have two or more categories. Measures of association in two-by-two tables are also discussed.

The material in this lab corresponds to Sections 8.3 and 8.5 in *OpenIntro Biostatistics*.

### Introduction

*The $\chi^2$ test of independence*

In the $\chi^2$ test of independence, the observed number of cell counts are compared to the number of **expected** cell counts, where the expected counts are calculated under the null hypothesis.

- $H_0$: the row and column variables are not associated

- $H_A$: the row and column variables are associated

The expected count for the $i^{th}$ row and $j^{th}$ column is

$$E_{i, j} = \dfrac{(\text{row }i\text{ total}) \times (\text{column }j\text{ total}) }{n},$$

where $n$ is the total number of observations.

Assumptions for the $\chi^2$ test:

- *Independence*. Each case that contributes a count to the table must be independent of all other cases in the table.
  
- *Sample size*. Each expected cell count must be greater than or equal to 10. For tables larger than $2 \times 2$, it is appropriate to use the test if no more than 1/5 of the expected counts are less than 5, and all expected counts are greater than 1.

The **$\chi^2$ test statistic** is calculated as

$$\chi^2 = \sum_{i = 1}^r \sum_{j = 1}^c \dfrac{(O_{i, j} - E_{i, j})^2}{E_{i, j}},$$

and is approximately distributed $\chi^2$ with degrees of freedom $(r - 1)(c - 1)$, where $r$ is the number of rows and $c$ is the number of columns. $O_{i, j}$ represents the observed count in row $i$, column $j$.

For each cell in a table, the **residual** equals

$$\dfrac{O_{i, j} - E_{i, j}}{\sqrt{E_{i,j}}}.$$

Residuals with a large magnitude contribute the most to the $\chi^2$ statistic. If a residual is positive, the observed value is greater than the expected value; if a residual is negative, the observed value is less than the expected.

*Fisher's exact test*

When the expected counts in a two-way table are less than 10, Fisher's exact test is used to compute a $p$-value without relying on the normal approximation. In this course, only the logic behind Fisher's exact test for a $2 \times 2$ table is discussed. In the $2 \times 2$ table case, the hypotheses for Fisher's exact test can be expressed in the same way as for a two-sample test of proportions; the null hypothesis is $H_0: p_1 = p_2$.

The $p$-value is the probability of observing results as or more extreme than those observed under the assumption that the null hypothesis is true.

- Thus, the $p$-value is calculated by adding together the individual conditional probabilities of obtaining each table that is as or more extreme than the one observed, under the null hypothesis and given that the marginal totals are considered fixed.
  
- When the marginal totals are held constant, the value of any one cell in the table determines the rest of entries. When marginal totals are considered fixed, each table represents a unique set of results.
  
- Extreme tables are those which contradict $H_0: p_1 = p_2$.
  
- A two-sided $p$-value can be calculated by doubling the smaller of the possible one-sided $p$-values; this method is typically used when calculating $p$-values by hand. Another common method is to classify "more extreme" tables as all tables with probabilities less than that of the observed table, in both directions; the $p$-value is the sum of probabilities for the qualifying table.
  
The probability of a particular table (i.e., set of results) can be calculated with the **hypergeometric distribution**.

Let $X$ represent the number of successes in a series of repeated Bernoulli trials, where sampling is done without replacement. Suppose that in the population of size $N$, there are $m$ total successes. What is the probability of observing exactly $k$ successes when drawing a sample of size $n$?

For example, imagine an urn with $m$ white balls and $N - m$ black balls (thus, there are $N$ total balls). Draw $n$ balls without replacement (i.e., a sample of $n$ balls). What is the probability of observing $k$ white balls in the sample? 

The possible results of a sample can be organized in a $2 \times 2$ table:

|  | **White Ball** | **Black Ball** | **Total** |
| :-- | :-- | :-- | :-- |
| **Sampled** | $k$ | $n - k$ | $n$ |
| **Not Sampled** | $m - k$ | $N - n - (m - k)$ | $N - n$ |
| **Total** | $m$ | $N - m$ | $N$ |

\\

The probability of observing exactly $k$ successses in a sample of size $n$ (i.e., $n$ dependent trials) is given by 

$$P(X = k) = \dfrac{{m \choose k} {N - m \choose n-k}}{{N \choose n}}.$$

Hypergeometric probabilities are calculated in Python with the use of `stats.hypergeom.pmf()` and `stats.hypergeom.cdf()`. The following code shows how to calculate $P(X = 5)$, $P(X \leq 5)$, and $P(X > 5)$ for $X \sim \text{HGeom}(10, 15, 8)$, where $m = 10$, $N - m = 15$, and $n = 8$.

> [!success]- Code
> ```python
> # hypergeom takes k, then the population size, the successes in it, and the number sampled
> print(stats.hypergeom.pmf(5, 25, 10, 8))  # P(X = 5)
> print(stats.hypergeom.cdf(5, 25, 10, 8))  # P(X <= 5)
> print(stats.hypergeom.sf(5, 25, 10, 8))  # P(X > 5)
> ```
>
> Output:
>
> ```text
> 0.10601206573746619
> 0.977907218639484
> 0.02209278136051591
> ```

*Measures of association in two-by-two tables*

Chapter 1 introduced the **relative risk (RR)**, a measure of the risk of a certain event occurring in one group relative to the risk of the event occurring in another group, as a numerical summary for two-by-two ($2 \times 2$) tables. The relative risk can also be thought of as a measure of association.

Consider the following hypothetical two-by-two table. The relative risk of Outcome A can be calculated by using either Group 1 or Group 2 as the reference group:

|  | Outcome A | Outcome B | Sum |
| :-- | :-- | :-- | :-- |
| Group 1 | $a$ | $b$ | $a + b$ |
| Group 2 | $c$ | $d$ | $c + d$ |
| Sum | $a + c$ | $b + d$ | $a + b + c + d = n$ |

*A hypothetical two-by-two table of outcome by group.*

$$RR_{\text{A, comparing Group 1 to Group 2}} = \dfrac{a/(a + b)}{c/(c+d)}$$

$$RR_{\text{A, comparing Group 2 to Group 1}} = \dfrac{c/(c + d)}{a/(a+b)}$$

The relative risk is only valid for tables where the proportions $a/(a + b)$ and $c/(c + d)$ represent the incidence of Outcome A within the populations from which Groups 1 and 2 are sampled.

The **odds ratio (OR)** is a measure of association that remains applicable even when it is not possible to estimate incidence of an outcome from the sample data. The **odds** of Outcome A in Group 1 are $a/b$, while the odds of Outcome A in Group 2 are $c/d$.

$$OR_{\text{A, comparing Group 1 to Group 2}} = \dfrac{a/b}{c/d} = \dfrac{ad}{bc}$$

$$OR_{\text{A, comparing Group 2 to Group 1}} = \dfrac{c/d}{a/b} = \dfrac{bc}{ad}$$

### The $\chi^2$ test of independence

**1.** In resource-limited settings, single-dose nevirapine (NVP) is given to an HIV-positive woman during birth to prevent mother-to-child transmission of the virus. Exposure of the infant to NVP may foster the growth of more virulent strains of the virus in the child.

If a child is HIV-positive, should they be treated with NVP or a more expensive drug, lopinavir (LPV)? In this setting, success means preventing a growth of the virus in the child (i.e., preventing virologic failure). The following table contains data from a 2012 study conducted in six African countries and India. (A. Violari, et al. "Nevirapine versus ritonavir-boosted lopinavir for HIV-infected children." *NEJM* 366: 2380-2389.)

|  | **NVP** | **LPV** | **Total** |
| :-- | :-- | :-- | :-- |
| **Virologic Failure** | 60 | 27 | 87 |
| **Stable Disease** | 87 | 113 | 200 |
| **Total** | 147 | 140 | 287 |

\\

**a)** State the null and alternative hypotheses.

> [!success]- Answer
> The null hypothesis is that there is no association between treatment and outcome; i.e., treatment and outcome are independent.
>
> The alternative hypothesis is that there is an association between treatment and outcome; i.e., treatment and outcome are not independent.

**b)** Calculate the expected cell counts.

```python
# set parameters
n = 287
row_1_total = 87
row_2_total = 200
col_1_total = 147
col_2_total = 140

# calculate expected values
exp_1_1 = (row_1_total * col_1_total) / n
exp_1_2 = ...
exp_2_1 = ...
exp_2_2 = ...
print(exp_1_1, exp_1_2, exp_2_1, exp_2_2)
```

> [!success]- Answer
> The expected cell counts are shown in parentheses next to the observed cell counts.
>
> |  | **NVP** | **LPV** | **Total** |
> | :-- | :-- | :-- | :-- |
> | **Virologic Failure** | 60 (44.56) | 27 (42.44) | 87 |
> | **Stable Disease** | 87 (102.44) | 113 (97.56) | 200 |
> | **Total** | 147 | 140 | 287 |
>
> \\
>
> ```python
> n = 287
> row_1_total = 87
> row_2_total = 200
> col_1_total = 147
> col_2_total = 140
>
> exp_1_1 = (row_1_total * col_1_total) / n
> exp_1_2 = (row_1_total * col_2_total) / n
> exp_2_1 = (row_2_total * col_1_total) / n
> exp_2_2 = (row_2_total * col_2_total) / n
> print(exp_1_1, exp_1_2, exp_2_1, exp_2_2)
> ```
>
> Output:
>
> ```text
> 44.5609756097561 42.4390243902439 102.4390243902439 97.5609756097561
> ```

**c)** Check the assumptions for using the $\chi^2$ test.

> [!success]- Answer
> Independence holds, since this is a randomized study. All expected counts are greater than 10.

**d)** Calculate the $\chi^2$ test statistic.

```python
obs_1_1 = 60
chi_sq_1_1 = (obs_1_1 - exp_1_1) ** 2 / exp_1_1

obs_1_2 = ...
chi_sq_1_2 = ...

obs_2_1 = ...
chi_sq_2_1 = ...

obs_2_2 = ...
chi_sq_2_2 = ...

chi_sq = chi_sq_1_1 + chi_sq_1_2 + chi_sq_2_1 + chi_sq_2_2
chi_sq
```

> [!success]- Answer
> $$\chi^2 = \sum \dfrac{(\text{obs - exp})^2}{\text{exp}} = \dfrac{(60-44.56)^2}{44.56} + \dfrac{(27-42.44)^2}{42.44} +  \dfrac{(87-102.44)^2}{102.44} + \dfrac{(113 - 97.56)^2}{97.56} = 15.74$$
>
> ```python
> obs_1_1, obs_1_2 = 60, 27
> obs_2_1, obs_2_2 = 87, 113
>
> chi_sq_1_1 = (obs_1_1 - exp_1_1) ** 2 / exp_1_1
> chi_sq_1_2 = (obs_1_2 - exp_1_2) ** 2 / exp_1_2
> chi_sq_2_1 = (obs_2_1 - exp_2_1) ** 2 / exp_2_1
> chi_sq_2_2 = (obs_2_2 - exp_2_2) ** 2 / exp_2_2
>
> chi_sq = chi_sq_1_1 + chi_sq_1_2 + chi_sq_2_1 + chi_sq_2_2
> chi_sq
> ```
>
> Output:
>
> ```text
> 15.735870689655169
> ```

**e)** Calculate the $p$-value for the test statistic using `stats.chi2.sf()`. The $p$-value represents the probability of observing a result as or more extreme than the sample data.

```python
stats.chi2.sf(..., df=...)
```

> [!success]- Answer
> The $p$-value for the test statistic is $7.28 \times 10^{-5}$.
>
> ```python
> stats.chi2.sf(chi_sq, df=(2 - 1) * (2 - 1))
> ```
>
> Output:
>
> ```text
> np.float64(7.282988259654667e-05)
> ```

**f)** Confirm the results from parts c) and d) using `stats.chi2_contingency()`. Note that the value of the test statistic will be slightly different because `scipy` is applying a 'continuity correction'.

```python
# enter the data as a table
hiv_table = pd.DataFrame([[60, 27], [87, 113]],
                         index=["Virologic Failure", "Stable Disease"],
                         columns=["NVP", "LPV"])

# conduct the test
result = stats.chi2_contingency(hiv_table)
print(result.statistic, result.dof, result.pvalue)
```

> [!success]- Answer
> From `stats.chi2_contingency()`, the $\chi^2$ statistic is 14.73 and the associated $p$-value is 0.0001.
>
> ```python
> # enter the data
> hiv_table = pd.DataFrame([[60, 27], [87, 113]],
>                          index=["Virologic Failure", "Stable Disease"],
>                          columns=["NVP", "LPV"])
> print(hiv_table)
>
> # conduct the test
> result = stats.chi2_contingency(hiv_table)
> print("chi-square:", result.statistic)
> print("df:", result.dof)
> print("p-value:", result.pvalue)
> ```
>
> Output:
>
> ```text
>                    NVP  LPV
> Virologic Failure   60   27
> Stable Disease      87  113
> chi-square: 14.733147749042143
> df: 1
> p-value: 0.0001238495867255609
> ```

**g)** Summarize the conclusions; be sure to include which drug is recommended for treatment, based on the data.

```python
# look at the residuals
(hiv_table - result.expected_freq) / np.sqrt(result.expected_freq)
```

> [!success]- Answer
> There is sufficient evidence at the $\alpha = 0.05$ significance level to reject the null hypothesis and accept the alternative hypothesis that treatment and outcome are associated.
>
> From comparing the expected and observed cell counts (or looking at the residuals), it is possible to determine the direction of the association. When treated with lopinarvir, fewer children than expected experience virologic failure (27 observed versus  42 expected), and more than expected experience stable disease (113 observed versus  98 expected). In contrast, when treated with nevirapine, more children than expected experience virologic failure (60 observed versus  45 expected), and fewer children than expected experience stable disease (87 observed versus  102 expected).
>
> The data suggest that HIV-positive children should be treated with lopinarvir.
>
> ```python
> # expected counts
> print(result.expected_freq)
>
> # residuals
> print((hiv_table - result.expected_freq) / np.sqrt(result.expected_freq))
> ```
>
> Output:
>
> ```text
> [[ 44.56097561  42.43902439]
>  [102.43902439  97.56097561]]
>                         NVP       LPV
> Virologic Failure  2.312824 -2.369939
> Stable Disease    -1.525412  1.563082
> ```

**h)** Repeat the analysis using inference for the difference of two proportions and confirm that the results are the same.

> [!success]- Answer
> The proportion of successes on nevirapine is 0.59 and the proportion of successes on lopinarvir is 0.81. The $p$-value is 0.0012; there is sufficient evidence to reject the null of no difference and conclude that stable disease is associated with lopinarvir.
>
> ```python
> prop_test(x=[87, 113], n=[147, 140])
> ```
>
> Output:
>
> ```text
> PropTest(estimate=(0.5918367346938775, 0.8071428571428572), statistic=14.733147749042143, pvalue=0.0001238495867255609, ci=(-0.3251571706611145, -0.10545507423684472))
> ```

**2.** In the PREVEND study introduced in Chapter 6, researchers measured various features of study participants, including data on statin use and highest level of education attained. From the data in `prevend_samp`, is there evidence of an association between statin use and educational level? Summarize the results.

```python
# load the data
prevend_samp = load_data("prevend.samp")

# convert the variables to categorical
prevend_samp["Statin"] = pd.Categorical.from_codes(prevend_samp["Statin"].astype(int),
                                                   categories=["NonUser", "User"])
prevend_samp["Education"] = pd.Categorical.from_codes(
    prevend_samp["Education"].astype(int), categories=["Primary", "LowerSec", "UpperSec", "Univ"])

# create a table

# run the chi-squared test
```

> [!success]- Answer
> Test the null hypothesis that statin use and education level are not associated against the alternative hypothesis that statin use and education level are associated. Let $\alpha = 0.05$.
>
> The $p$-value of the $\chi^2$ statistic is 0.0003. The results are highly significant, and there is evidence to support accepting the alternative hypothesis that statin use and education level are associated.
>
> The largest deviations from independence occur in the primary school group and university group. There are more statin users than expected in the primary school group and fewer statin users than expected in the university group. There is an observable overall trend; as highest educational level attained increases, the proportion of statin users goes from higher than expected to lower than expected.
>
> ```python
> # load the data
> prevend_samp = load_data("prevend.samp")
>
> # convert the variables to categorical
> prevend_samp["Statin"] = pd.Categorical.from_codes(prevend_samp["Statin"].astype(int),
>                                                    categories=["NonUser", "User"])
> prevend_samp["Education"] = pd.Categorical.from_codes(
>     prevend_samp["Education"].astype(int), categories=["Primary", "LowerSec", "UpperSec", "Univ"])
>
> # create the table
> statin_edu_table = pd.crosstab(prevend_samp["Statin"], prevend_samp["Education"])
> print(statin_edu_table)
>
> # conduct the test
> result = stats.chi2_contingency(statin_edu_table)
> print("chi-square:", result.statistic)
> print("df:", result.dof)
> print("p-value:", result.pvalue)
>
> # residuals
> print((statin_edu_table - result.expected_freq) / np.sqrt(result.expected_freq))
> ```
>
> Output:
>
> ```text
> Education  Primary  LowerSec  UpperSec  Univ
> Statin
> NonUser         31       111       107   136
> User            20        46        27    22
> chi-square: 19.053833472470814
> df: 3
> p-value: 0.00026648032461638627
> Education   Primary  LowerSec  UpperSec      Univ
> Statin
> NonUser   -1.319700 -0.899500  0.376067  1.300095
> User       2.414663  1.645821 -0.688093 -2.378793
> ```

### Fisher's exact test

**3.** *Clostridium difficile* is a bacterium that causes inflammation of the colon. Antibiotic treatment is typically not effective, particularly for patients who experience multiple recurrences of infection. Infusion of feces from healthy donors has been reported as an effective treatment for recurrent infection. A randomized trial was conducted to compare the efficacy of donor-feces infusion versus vancomycin, the antibiotic typically prescribed to treat *C. difficile*infection. The results of the trial are shown in the following table. 

|  | Cured | Uncured | Sum |
| :-- | :-- | :-- | :-- |
| Fecal Infusion | 13 | 3 | 16 |
| Vancomycin | 4 | 9 | 13 |
| Sum | 17 | 12 | 29 |

**a)** Can a $\chi^2$ test be used to analyze these results?

> [!success]- Answer
> A $\chi^2$ test is not advisable since there are expected counts less than 10.
>
> ```python
> infusion_table = pd.DataFrame([[13, 3], [4, 9]],
>                               index=["Fecal Infusion", "Vancomycin"],
>                               columns=["Cured", "Uncured"])
> print(infusion_table)
> print(stats.chi2_contingency(infusion_table).expected_freq)
> ```
>
> Output:
>
> ```text
>                 Cured  Uncured
> Fecal Infusion     13        3
> Vancomycin          4        9
> [[9.37931034 6.62068966]
>  [7.62068966 5.37931034]]
> ```

**b)** Researchers are interested in understanding whether fecal infusion is a more effective treatment than vancomycin. Write the null hypothesis and appropriate one-sided alternative hypothesis.

> [!success]- Answer
> Let $p_1$ represent the population proportion of individuals cured on the fecal infusion treatment and $p_2$ represent the population proportion of individuals cured on the vancomycin treatment. Under the null hypothesis, the proportion cured is equal between the two treatment groups: $H_0: p_1 = p_2$. The appropriate alternative hypothesis of interest is $H_0: p_1 > p_2$.

**c)** Under the assumption that the marginal totals are fixed, enumerate all possible sets of results that are more extreme than what was observed, in the same direction.

> [!success]- Answer
> Results more extreme than what was observed are those that constitute stronger evidence in favor of the fecal treatment group being more effective than vancomyin; i.e., results where either 14, 15, or 16 of the cured patients were in the fecal infusion group.
>
> **Answer.**
>
> |  | Cured | Uncured | Sum |
> | :-- | :-- | :-- | :-- |
> | Fecal Infusion | 14 | 2 | 16 |
> | Vancomycin | 3 | 10 | 13 |
> | Sum | 17 | 12 | 29 |
>
> |  | Cured | Uncured | Sum |
> | :-- | :-- | :-- | :-- |
> | Fecal Infusion | 15 | 1 | 16 |
> | Vancomycin | 2 | 11 | 13 |
> | Sum | 17 | 12 | 29 |
>
> |  | Cured | Uncured | Sum |
> | :-- | :-- | :-- | :-- |
> | Fecal Infusion | 16 | 0 | 16 |
> | Vancomycin | 1 | 12 | 13 |
> | Sum | 17 | 12 | 29 |

**d)** Calculate the probability of the observed results.

> [!success]- Answer
> Use the hypergeometric distribution with parameters $N = 29$, $m = 17$, and $n = 16$; calculate $P(X = 13)$. Consider the "successes" to be the individuals cured and the "sample size" to be the number of individuals in the fecal infusion group. The probability that 13 of the cured individuals were in the fecal infusion group, given the table margins are fixed, is 0.0077.
>
> ```python
> stats.hypergeom.pmf(13, 29, 17, 16)
> ```
>
> Output:
>
> ```text
> np.float64(0.00771544052535136)
> ```

**e)** Calculate the probability of each set of results enumerated in part c).

> [!success]- Answer
> The probabilities of observing 14, 15, or 16 cured individuals in the fecal infusion group, respectively, are $6.61 \times 10^{-4}$, $2.41 \times 10^{-5}$, and $2.51 \times 10^{-7}$.
>
> ```python
> print(stats.hypergeom.pmf(14, 29, 17, 16))
> print(stats.hypergeom.pmf(15, 29, 17, 16))
> print(stats.hypergeom.pmf(16, 29, 17, 16))
> ```
>
> Output:
>
> ```text
> 0.0006613234736015451
> 2.4048126312783455e-05
> 2.50501315758161e-07
> ```

**f)** Based on the answers in parts d) and e), compute the one-sided $p$-value and interpret the results.

> [!success]- Answer
> The probability of observing results as or more extreme than the observed table is 0.0084. Since $p < 0.05$, there is sufficient evidence to reject the null hypothesis at significance level $\alpha = 0.05$; the data support fecal infusion as a more effective treatment for *C. difficile* infection than vancomycin.
>
> ```python
> p_observed = stats.hypergeom.pmf(13, 29, 17, 16)
> p_more_extreme = stats.hypergeom.pmf([14, 15, 16], 29, 17, 16).sum()
> print(p_observed + p_more_extreme)
>
> # the same probability in one step
> print(stats.hypergeom.sf(12, 29, 17, 16))
> ```
>
> Output:
>
> ```text
> 0.008401062626581447
> 0.008401062626581447
> ```

**g)** Use `stats.fisher_exact()` to confirm the calculations in part f) and to calculate the two-sided $p$-value.

> [!success]- Answer
> The two-sided $p$-value is 0.0095.
>
> ```python
> print(stats.fisher_exact(infusion_table, alternative="greater").pvalue)
> print(stats.fisher_exact(infusion_table, alternative="two-sided").pvalue)
> ```
>
> Output:
>
> ```text
> 0.008401062626581447
> 0.009530322558019238
> ```

**4.** Psychologists conducted an experiment to investigate the effect of anxiety on a person's desire to be alone or in the company of others (Schacter 1959; Lehmann 1975). A group of 30 individuals were randomly assigned into two groups; one group was designated the "high anxiety" group and the other the "low anxiety" group. Those in the high-anxiety group were told that in the "upcoming experiment", they would be subjected to painful electric shocks, while those in the low-anxiety group were told that the shocks would be mild and painless. (Individuals were not actually subjected to electric shocks of any kind). All individuals were informed that there would be a 10 minute wait before the experiment began, and that they could choose whether to wait alone or with other participants.

The following table summarizes the results:

|  | Wait Together | Wait Alone | Sum |
| :-- | :-- | :-- | :-- |
| High-Anxiety | 12 | 5 | 17 |
| Low-Anxiety | 4 | 9 | 13 |
| Sum | 16 | 14 | 30 |

**a)** Under the null hypothesis of no association, what are the expected cell counts?

> [!success]- Answer
> Under the null hypothesis of no association, the expected cell counts are 9.07 and 7.93 in the wait together and wait alone groups, respectively, for those considered "high anxiety" and 6.93 and 6.07 in the wait together and wait alone groups, respectively, for those considered "low anxiety".
>
> ```python
> anxiety_table = pd.DataFrame([[12, 5], [4, 9]],
>                              index=["High Anxiety", "Low Anxiety"],
>                              columns=["Wait Together", "Wait Alone"])
> print(stats.chi2_contingency(anxiety_table).expected_freq)
> ```
>
> Output:
>
> ```text
> [[9.06666667 7.93333333]
>  [6.93333333 6.06666667]]
> ```

**b)** Under the assumption that the marginal totals are fixed and the null hypothesis is true, what is the probability of the observed set of results?

> [!success]- Answer
> Use the hypergeometric distribution with parameters $N = 30$, $m = 16$, and $n = 17$; calculate $P(X = 12)$. Consider the "successes" to be the individuals who wait together, and the "number sampled" to be the people randomized to the high-anxiety group. The probability of the observed set of results, assuming the marginal totals are fixed and the null hypothesis is true, is 0.0304.
>
> ```python
> stats.hypergeom.pmf(12, 30, 16, 17)
> ```
>
> Output:
>
> ```text
> np.float64(0.03042455380496886)
> ```

**c)** Enumerate the tables that are more extreme than what was observed, in the same direction.

> [!success]- Answer
> More individuals than expected in the high-anxiety group were observed to wait together; thus, tables that are more extreme in the same direction also consist of those where more people in the high-anxiety group wait together than observed. These are tables in which 13, 14, 15, or 16 individuals in the high-anxiety group wait together.

|  | Wait Together | Wait Alone | Sum |
| :-- | :-- | :-- | :-- |
| High-Anxiety | 13 | 4 | 17 |
| Low-Anxiety | 3 | 10 | 13 |
| Sum | 16 | 14 | 30 |

|  | Wait Together | Wait Alone | Sum |
| :-- | :-- | :-- | :-- |
| High-Anxiety | 14 | 3 | 17 |
| Low-Anxiety | 2 | 11 | 13 |
| Sum | 16 | 14 | 30 |

|  | Wait Together | Wait Alone | Sum |
| :-- | :-- | :-- | :-- |
| High-Anxiety | 15 | 2 | 17 |
| Low-Anxiety | 1 | 12 | 13 |
| Sum | 16 | 14 | 30 |

|  | Wait Together | Wait Alone | Sum |
| :-- | :-- | :-- | :-- |
| High-Anxiety | 16 | 1 | 17 |
| Low-Anxiety | 0 | 13 | 13 |
| Sum | 16 | 14 | 30 |

**d)** Conduct a formal test of association for the results and summarize your findings. Let $\alpha = 0.05$.

> [!success]- Answer
> Let $p_1$ represent the population proportion of individuals waiting together in the high-anxiety group and $p_2$ represent the population proportion of individuals waiting together in the low-anxiety group. Test $H_0: p_1 = p_2$ against $H_A: p_1 \neq p_2$. Let $\alpha = 0.05$. The two-sided $p$-value is 0.063. There is insufficient evidence to reject the null hypothesis; the data do not suggest there is an association between high anxiety and a person's desire to be in the company of others.
>
> Note that the results are borderline; a one-sided $p$-value rejects the null hypothesis with $p = 0.036$. The choice of two-sided hypothesis is more impartial.
>
> ```python
> print(stats.fisher_exact(anxiety_table).pvalue)
> print(stats.fisher_exact(anxiety_table, alternative="greater").pvalue)
> ```
>
> Output:
>
> ```text
> 0.06335837928988722
> 0.03548225887056472
> ```

### Measures of association in two-by-two tables

**5.** Suppose a study is conducted to assess the association between smoking and cardiovascular disease (CVD). Researchers recruited a group of 231 study participants then categorized them according to smoking and disease status: 111 are smokers, while 40 smokers and 32 non-smokers have CVD. Calculate and interpret the relative risk of CVD.

> [!success]- Answer
> The relative risk of CVD comparing smokers to non-smokers is 1.35. Smoking is associated with a 35% increase in the probability of CVD. In other words, the risk of CVD is 35% greater in smokers compared to non-smokers.
>
> ```python
> risk_smokers = 40 / 111
> risk_nonsmokers = 32 / (231 - 111)
> risk_smokers / risk_nonsmokers
> ```
>
> Output:
>
> ```text
> 1.3513513513513513
> ```

**6.** Suppose another study is conducted to assess the association between smoking and CVD, but researchers use a different design: 90 individuals with CVD and 110 individuals without CVD are recruited. 40 of the individuals with CVD are smokers, and 80 of the individuals without CVD are non-smokers.

**a)** Is relative risk an appropriate measure of association for these data? Explain your answer.

> [!success]- Answer
> No, relative risk should not be calculated for these observations. Since the number of individuals with and without CVD is fixed by the study design, the proportion of individuals with CVD within a certain group (smokers or non-smokers) as calculated from the data is not a measure of CVD risk for that population.

**b)** Calculate the odds of CVD among smokers and the odds of CVD among non-smokers.

> [!success]- Answer
> Since there are 110 individuals without CVD and 80 of those are non-smokers, there are 30 individuals without CVD who smoke. Thus, there are $30 + 40 = 70$ individuals who smoke, and $(110 + 90) - 70 = 130$ individuals who do smoke. Of the 130 non-smokers, 80 do not have CVD; thus, 50 non-smokers have CVD.
>
> The odds of CVD among smokers is the number of smokers with CVD divided by the number of smokers without CVD: $40/30 = 1.33$. The odds of CVD among non-smokers is the number of non-smokers with CVD divided by the number of non-smokers without CVD: $50/80 = 0.625$.
>
> ```python
> odds_smokers = 40 / 30
> odds_nonsmokers = 50 / 80
> print(odds_smokers)
> print(odds_nonsmokers)
> ```
>
> Output:
>
> ```text
> 1.3333333333333333
> 0.625
> ```

**c)** Calculate and interpret the odds ratio of CVD, comparing smokers to non-smokers.

> [!success]- Answer
> The odds ratio of CVD, comparing smokers to non-smokers is 2.13. The odds of CVD in smokers are approximately twice as large as the odds of CVD in smokers. The data suggest that smoking is associated with CVD.
>
> ```python
> odds_smokers / odds_nonsmokers
> ```
>
> Output:
>
> ```text
> 2.1333333333333333
> ```

**d)** What would an odds ratio of CVD (comparing smokers to non-smokers) equal to 1 represent, in terms of the association between smoking and CVD? What would an odds ratio of CVD less than 1 represent?

> [!success]- Answer
> An odds ratio equal to 1 would represent no association between smoking and CVD. An odds ratio less than 1 would represent an association between not smoking and CVD; i.e., that the odds of CVD in non-smokers were higher than the odds of CVD in smokers.

---

[← Lab 1: Inference for Binomial Proportions](8-1_proportions.md) · [All labs](labs.md) · [Lab notes →](9-0_lab_notes.md)
