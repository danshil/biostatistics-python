# Chapter 5: Inference for numerical data

[← Chapter 4: Foundations for inference](04-foundations-for-inference.md) · [Contents](00-contents.md) · [Chapter 6: Simple linear regression →](06-simple-linear-regression.md)

[Chapter 4](04-foundations-for-inference.md) introduced some primary tools of statistical inference—point estimates, interval estimates, and hypothesis tests. This chapter discusses settings where these tools are often used, including the analysis of paired observations and the comparison of two or more independent groups. The chapter also covers the important topic of estimating an appropriate sample size when a study is being designed. The chapter starts with introducing a new distribution, the $t$-distribution, which can be used for small sample sizes.

## 5.1 Single-sample inference with the ${t}$-distribution

The tools studied in [Chapter 4](04-foundations-for-inference.md) all made use of the $t$-statistic from a sample mean,

$$
t = \frac{\overline{x} - \mu}{s/\sqrt{n}},
$$

where the parameter $\mu$ is a population mean, $\overline{x}$ and $s$ are the sample mean and standard deviation, and $n$ is the sample size. Tests and confidence intervals were restricted to samples of at least 30 independent observations from a population where there was no evidence of strong skewness. This allowed for the Central Limit Theorem to be applied, justifying use of the normal distribution to calculate probabilities associated with the $t$-statistic.

In sample sizes smaller than 30, if the data are approximately symmetric and there are no large outliers, the $t$-statistic has what is called a $t$-distribution. When the normal distribution is used as the sampling distribution of the $t$-statistic, $s$ is essentially being treated as a good replacement for the unknown population standard deviation $\sigma$. However, the sample standard deviation $s$, as an estimate of $\sigma$, has its own inherent variability like $\overline{x}$. The $t$ density function adjusts for the variability in $s$ by having more probability in the left and right tails than the normal distribution.

### 5.1.1 The ${t}$-distribution

[Figure 5.1](#^fig-5-1) shows a $t$-distribution and normal distribution. Like the standard normal distribution, the $t$-distribution is unimodal and symmetric about zero. However, the tails of a $t$-distribution are thicker than for the normal, so observations are more likely to fall beyond two standard deviations from the mean than under the normal distribution.[^1] While the estimate of the standard error will be less accurate with smaller sample sizes, the thick tails of the $t$-distribution correct for the variability in $s$.

![Comparison of a t-distribution (solid line) and a normal distribution (dotted line).|336](images/tdistcomparetonormaldist.webp)

**Figure 5.1:** Comparison of a $t$-distribution (solid line) and a normal distribution (dotted line). ^fig-5-1

The $t$-distribution can be described as a family of symmetric distributions with a single parameter: degrees of freedom, which equals $n - 1$. Several $t$-distributions are shown in [Figure 5.2](#^fig-5-2). When there are more degrees of freedom, the $t$-distribution looks very much like the standard normal distribution. With degrees of freedom of 30 or more, the $t$-distribution is nearly indistinguishable from the normal distribution. Since the $t$-statistics in [Chapter 4](04-foundations-for-inference.md) were associated with sample sizes of at least 30, the degrees of freedom for the corresponding $t$-distributions were large enough to justify use of the normal distribution to calculate probabilities.

![The larger the degrees of freedom, the more closely the t-distribution resembles the standard normal model.|518](images/tdistconvergetonormaldist.webp)

**Figure 5.2:** The larger the degrees of freedom, the more closely the $t$-distribution resembles the standard normal model. ^fig-5-2

> [!abstract] Degrees of freedom (df)
> The degrees of freedom characterize the shape of the $t$-distribution. The larger the degrees of freedom, the more closely the distribution approximates the normal model.

Probabilities for the $t$-distribution can be calculated either by using distribution tables or using statistical software. The use of software has become the preferred method because it is more accurate, allows for complete flexibility in the choice of $t$-values on the horizontal axis, and is not limited to a small range of degrees of freedom. The remainder of this section illustrates the use of a **t-table**, partially shown in [Figure 5.3](#^fig-5-3), in place of the normal probability table. A larger $t$-table is in [Appendix B.2](10-distribution-tables.md#B.2%20%24%20mathbf%7Bt%7D%24-Probability%20Table). The R labs illustrate the use of software to calculate probabilities for the $t$-distribution. Readers intending to use software can skip to the next section.

| one tail | 0.100 | 0.050 | 0.025 | 0.010 | 0.005 |
| --: | --: | --: | --: | --: | --: |
| two tails | 0.200 | 0.100 | 0.050 | 0.020 | 0.010 |
| $df$ 1 | 3.08 | 6.31 | 12.71 | 31.82 | 63.66 |
| 2 | 1.89 | 2.92 | 4.30 | 6.96 | 9.92 |
| 3 | 1.64 | 2.35 | 3.18 | 4.54 | 5.84 |
| $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ |  |
| 17 | 1.33 | 1.74 | 2.11 | 2.57 | 2.90 |
| **18** | **1.33** | **1.73** | **2.10** | **2.55** | **2.88** |
| 19 | 1.33 | 1.73 | 2.09 | 2.54 | 2.86 |
| 20 | 1.33 | 1.72 | 2.09 | 2.53 | 2.85 |
| $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ |  |
| 400 | 1.28 | 1.65 | 1.97 | 2.34 | 2.59 |
| 500 | 1.28 | 1.65 | 1.96 | 2.33 | 2.59 |
| $\infty$ | 1.28 | 1.64 | 1.96 | 2.33 | 2.58 |

**Figure 5.3:** An abbreviated look at the $t$-table. Each row represents a different $t$-distribution. The columns describe the cutoffs for specific tail areas. The row with $df=18$ has been **highlighted**. ^fig-5-3

Each row in the $t$-table represents a $t$-distribution with different degrees of freedom. The columns correspond to tail probabilities. For instance, for a $t$-distribution with $df=18$, row 18 is used (highlighted in [Figure 5.3](#^fig-5-3)). The value in this row that identifies the cutoff for an upper tail of 5% is found in the column where *one tail* is 0.050. This cutoff is 1.73. The cutoff for the lower 5% is -1.73; just like the normal distribution, all $t$-distributions are symmetric. If the area in each tail is 5%, then the area in two tails is 10%; thus, this column can also be described as the column where *two tails* is 0.100.

> [!example] Example 5.1
> **Question.** What proportion of the $t$-distribution with 18 degrees of freedom falls below -2.10?
>
> **Answer.**
>
> Just like for a normal probability problem, it is advisable to start by drawing the distribution and shading the area below -2.10, as shown in [Figure 5.4](#^fig-5-4). From the table, identify the column containing the absolute value of -2.10; it is the third column. Since this is just the probability in one tail, examine the top line of the table; a one tail area for a value in the third column corresponds to 0.025. About 2.5% of the distribution falls below -2.10.

![The t-distribution with 18 degrees of freedom. The area below -2.10 has been shaded.|366](images/tdistdf18lefttail2point10.webp)

**Figure 5.4:** The $t$-distribution with 18 degrees of freedom. The area below -2.10 has been shaded. ^fig-5-4

> [!example] Example 5.2
> **Question.** A $t$-distribution with 20 degrees of freedom is shown in the left panel of [Figure 5.5](#^fig-5-5). Estimate the proportion of the distribution falling above 1.65 and below -1.65.
>
> **Answer.**
>
> Identify the row in the $t$-table using the degrees of freedom: $df-20$. Then, look for 1.65; the value is not listed, and falls between the first and second columns. Since these values bound 1.65, their tail areas will bound the tail area corresponding to 1.65. The two tail area of the first and second columns is between 0.100 and 0.200. Thus, between 10% and 20% of the distribution is more than 1.65 standard deviations from the mean. The precise area can be calculated using statistical software: 0.1146.

![The t-distribution with 20 degrees of freedom, with the area further than 1.65 away from 0 shaded.|366](images/tdistdf20righttail1point65.webp)

**Figure 5.5:** The $t$-distribution with 20 degrees of freedom, with the area further than 1.65 away from 0 shaded. ^fig-5-5

### 5.1.2 Using the ${t}$-distribution for tests and confidence intervals for a population mean

[Chapter 4](04-foundations-for-inference.md) provided formulas for tests and confidence intervals for population means in random samples large enough for the $t$-statistic to have a nearly normal distribution. In samples smaller than 30 from approximately symmetric distributions without large outliers, the $t$-statistic has a $t$-distribution with degrees of freedom equal to $n - 1$. Just like inference in larger samples, inference using the $t$-distribution also requires that the observations in the sample be independent. Random samples from very large populations always produce independent observations; in smaller populations, observations will be approximately independent as long as the size of the sample is no larger than 10% of the population.

Formulas for tests and intervals using the $t-$distribution are very similar to those using the normal distribution. For a sample of size $n$ with sample mean $\overline{x}$ and standard deviation $s$, two-sided confidence intervals with confidence coefficient $100(1 - \alpha)$% have the form

$$
\overline{x} \pm t_{\text{df}}^{\star} \times \text{SE},
$$

where SE is the standard error of the sample mean ($s/\sqrt{n}$) and $t_{\text{df}}^{\star}$ is the point on a $t$-distribution with $n-1$ degrees of freedom and area $(1 - \alpha/2)$ to its left.

A one-sided interval with the same confidence coefficient will have the form

$$
\begin{align*}
\overline{x} &+ t_{\text{df}}^{\star} \times \text{SE} \text{   (one-sided upper confidence interval)}, \text{  or} \\
\overline{x} &- t_{\text{df}}^{\star} \times \text{SE} \text{   (one-sided lower confidence interval)},
\end{align*}
$$

except that in this case $t_{\text{df}}^{\star}$ is the point on a $t$-distribution with $n-1$ degrees of freedom and area $(1 - \alpha)$ to its left.

With the ability to conveniently calculate $t^\star$ for any sample size or associated $\alpha$ via computing software, the $t$-distribution can be used by default over the normal distribution. The rule of thumb that $n > 30$ qualifies as a large enough sample size to use the normal distribution dates back to when it was necessary to rely on distribution tables.

> [!example] Example 5.3
> **Question.** Dolphins are at the top of the oceanic food chain; as a consequence, dangerous substances such as mercury tend to be present in their organs and muscles at high concentrations. In areas where dolphins are regularly consumed, it is important to monitor dolphin mercury levels. This example uses data from a random sample of 19 Risso’s dolphins from the Taiji area in Japan.[^2] Calculate the 95% confidence interval for average mercury content in Risso’s dolphins from the Taiji area using the data in [Figure 5.6](#^fig-5-6).
>
> **Answer.**
>
> The observations are a simple random sample consisting of less than 10% of the population, so independence of the observations is reasonable. The summary statistics in [Figure 5.6](#^fig-5-6) do not suggest any skew or outliers; all observations are within 2.5 standard deviations of the mean. Based on this evidence, the approximate normality assumption seems reasonable.
>
> Use the $t$-distribution to calculate the confidence interval:
>
> $$
> \begin{align*}
> \overline{x} \pm  t^{\star}_{\text{df}} \times \text{SE} &= \overline{x}  \pm  t^{\star}_{18}  \times s/\sqrt{n} \\
> &= 4.4 \pm  2.10 \times 2.3/\sqrt{19} \\
> &= (3.29, 5.51)\,\, \mu\text{g/wet g}.
> \end{align*}
> $$
>
> The $t^{\star}$ point can be read from the $t$-table, in the column with area totaling 0.05 in the two tails (third column) and the row with 18 degrees of freedom. Based on these data, one can be 95% confident the average mercury content of muscles in Risso’s dolphins is between 3.29 and 5.51 $\mu$g/wet gram.
>
> Alternatively, the $t^\star$ point can be calculated in R with the function `qt`, which returns a value of 2.1009.

> [!tip]- Code: t* and a confidence interval (R’s `qt`)
>
> > [!example]+ Python
> > ```python
> > from math import sqrt
> > from scipy.stats import t
> >
> > mean, sd, n = 4.4, 2.3, 19
> > t_star = t.ppf(0.975, df=n - 1)  # R: qt(0.975, df = 18)
> > margin = t_star * sd / sqrt(n)
> >
> > print(f"t* = {t_star:.4f}")
> > print(f"95% CI: ({mean - margin:.2f}, {mean + margin:.2f})")
> > ```
> >
> > Output:
> >
> > ```text
> > t* = 2.1009
> > 95% CI: (3.29, 5.51)
> > ```
>
> > [!example]- TypeScript
> > ```typescript
> > import jStat from "jstat";
> >
> > const [mean, sd, n] = [4.4, 2.3, 19];
> > const tStar = jStat.studentt.inv(0.975, n - 1); // R: qt(0.975, df = 18)
> > const margin = (tStar * sd) / Math.sqrt(n);
> >
> > console.log(`t* = ${tStar.toFixed(4)}`);
> > console.log(`95% CI: (${(mean - margin).toFixed(2)}, ${(mean + margin).toFixed(2)})`);
> > ```
> >
> > Output:
> >
> > ```text
> > t* = 2.1009
> > 95% CI: (3.29, 5.51)
> > ```
>
> > [!example]- Rust
> > ```rust
> > use statrs::distribution::{ContinuousCDF, StudentsT};
> >
> > fn main() {
> >     let (mean, sd, n) = (4.4, 2.3, 19.0_f64);
> >     // location 0, scale 1, then degrees of freedom. R: qt(0.975, df = 18)
> >     let t_star = StudentsT::new(0.0, 1.0, n - 1.0).unwrap().inverse_cdf(0.975);
> >     let margin = t_star * sd / n.sqrt();
> >
> >     println!("t* = {t_star:.4}");
> >     println!("95% CI: ({:.2}, {:.2})", mean - margin, mean + margin);
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > t* = 2.1009
> > 95% CI: (3.29, 5.51)
> > ```
>
> File: `c05_one_sample_t`. [Setup and helper code](11-code-setup.md)

| $n$ | $\overline{x}$ | $s$ | minimum | maximum |
| :-: | :-: | :-: | :-: | :-: |
| 19 | 4.4 | 2.3 | 1.7 | 9.2 |

**Figure 5.6:** Summary of mercury content in the muscle of 19 Risso’s dolphins from the Taiji area. Measurements are in $\mu$g/wet g (micrograms of mercury per wet gram of muscle). ^fig-5-6

> [!question] Guided practice 5.4
> The FDA’s webpage provides some data on mercury content of various fish species.
>
> > [!success]- Answer
> > [www.fda.gov/food/foodborneillnesscontaminants/metals/ucm115644.htm](http://www.openintro.org/redirect.php?go=textbook-fda_mercury_in_fish_2010)
>
> From a sample of 15 white croaker (Pacific), a sample mean and standard deviation were computed as 0.287 and 0.069 ppm (parts per million), respectively. The 15 observations ranged from 0.18 to 0.41 ppm. Assume that these observations are independent. Based on summary statistics, does the normality assumption seem reasonable? If so, calculate a 90% confidence interval for the average mercury content of white croaker (Pacific).
>
> > [!success]- Answer
> > There are no obvious outliers; all observations are within 2 standard deviations of the mean. If there is skew, it is not evident. There are no red flags for the normal model based on this (limited) information. $\overline{x} \ \pm\ t^{\star}_{14} \times SE \ \to\ 0.287 \ \pm\ 1.76\times 0.0178\ \to\ (0.256, 0.318)$. We are 90% confident that the average mercury content of croaker white fish (Pacific) is between 0.256 and 0.318 ppm.

> [!example] Example 5.5
> **Question.** According to the EPA, regulatory action should be taken if fish species are found to have a mercury level of 0.5 ppm or higher. Conduct a formal significance test to evaluate whether the average mercury content of croaker white fish (Pacific) is different from 0.50 ppm. Use $\alpha = 0.05$.
>
> **Answer.**
>
> The FDA regulatory guideline is a ‘one-sided’ statement; fish should not be eaten if the mercury level is larger than a certain value. However, without prior information on whether the mercury in this species tends to be high or low, it is best to do a two-sided test.
>
> State the hypotheses: $H_0: \mu = 0.5$ vs $H_A: \mu \neq 0.5$. Let $\alpha = 0.05$.
>
> Calculate the $t$-statistic:
>
> $$
> t = \frac{\overline{x} - \mu_0}{\text{SE}} = \frac{0.287 - 0.50}{0.069/\sqrt{15}} = -11.96
> $$
>
> The probability that the absolute value of a $t$-statistic with 14 df is smaller than -11.96 is smaller than 0.01. Thus, $p < 0.01$. There is evidence to suggest at the $\alpha = 0.05$ significance level that the average mercury content of this fish species is lower than 0.50 ppm, since $\overline{x}$ is less than 0.50.

## 5.2 Two-sample test for paired data

In the 2000 Olympics, was the use of a new wetsuit design responsible for an observed increase in swim velocities? In a study designed to investigate this question, twelve competitive swimmers swam 1500 meters at maximal speed, once wearing a wetsuit and once wearing a regular swimsuit.[^3] The order of wetsuit versus swimsuit was randomized for each of the 12 swimmers. [Figure 5.7](#^fig-5-7) shows the average velocity recorded for each swimmer, measured in meters per second (m/s).[^4]

|  | swimmer.number | wet.suit.velocity | swim.suit.velocity | velocity.diff |
| --: | --: | --: | --: | --: |
| 1 | 1 | 1.57 | 1.49 | 0.08 |
| 2 | 2 | 1.47 | 1.37 | 0.10 |
| 3 | 3 | 1.42 | 1.35 | 0.07 |
| 4 | 4 | 1.35 | 1.27 | 0.08 |
| 5 | 5 | 1.22 | 1.12 | 0.10 |
| 6 | 6 | 1.75 | 1.64 | 0.11 |
| 7 | 7 | 1.64 | 1.59 | 0.05 |
| 8 | 8 | 1.57 | 1.52 | 0.05 |
| 9 | 9 | 1.56 | 1.50 | 0.06 |
| 10 | 10 | 1.53 | 1.45 | 0.08 |
| 11 | 11 | 1.49 | 1.44 | 0.05 |
| 12 | 12 | 1.51 | 1.41 | 0.10 |

**Figure 5.7:** Paired Swim Suit Data ^fig-5-7

The swimsuit velocity data are an example of **paired data**, in which two sets of observations are uniquely paired so that an observation in one set matches an observation in the other; in this case, each swimmer has two measured velocities, one with a wetsuit and one with a swimsuit. A natural measure of the effect of the wetsuit on swim velocity is the difference between the measured maximum velocities (`velocity.diff = wet.suit.velocity - swim.suit.velocity`). Even though there are two measurements per swimmer, using the difference in velocities as the variable of interest allows for the problem to be approached like those in [Section 5.1](#5.1%20Single-sample%20inference%20with%20the%20%24%7Bt%7D%24-distribution). Although it was not explicitly noted, the data used in [Section 4.3.1](04-foundations-for-inference.md#4.3.1%20The%20Formal%20Approach%20to%20Hypothesis%20Testing) were paired; each respondent had both an actual and desired weight.

Suppose the parameter $\delta$ is the population average of the difference in maximum velocities during a 1500m swim if all competitive swimmers recorded swim velocities with each suit type. A hypothesis test can then be conducted with the null hypothesis that the mean population difference in swim velocities between suit types equals 0 (i.e., there is no difference in population average swim velocities), $H_0: \delta = 0$, against the alternative that the difference is non-zero, $H_A: \delta \neq 0$.

> [!abstract] Stating hypotheses for paired data
> When testing a hypothesis about paired data, compare the groups by testing whether the population mean of the differences between the groups equals 0.
>
> - For a two-sided test, $H_0: \delta = 0$; $H_A: \delta \neq 0$.
> - For a one-sided test, either $H_0: \delta = 0$; $H_A: \delta > 0$ or $H_0: \delta = 0$; $H_A: \delta < 0$.

Some important assumptions are being made. First, it is assumed that the data are a random sample from the population. While the observations are likely independent, it is more difficult to justify that this sample of 12 swimmers is randomly drawn from the entire population of competitive swimmers. Nevertheless, it is often assumed in problems such as these that the participants are reasonably representative of competitive swimmers. Second, it is assumed that the population of differences is normally distributed. This is a small sample, one in which normality would be difficult to confirm. The dot plot for the difference in velocities in [Figure 5.8](#^fig-5-8) shows approximate symmetry.

![A dot plot of differences in swim velocities.|630](images/swimdotplot.webp)

**Figure 5.8:** A dot plot of differences in swim velocities. ^fig-5-8

Let $\overline{x}_{\text{diff}}$ denote the sample average of the differences in maximum velocity, $s_{\text{diff}}$ the sample standard deviation of the differences, and $n$ the number of pairs in the dataset. The $t$-statistic used to test $H_0$ vs. $H_A$ is:

$$
\frac{\overline{x}_{\text{diff}} - \delta_0} {s_{\text{diff}}/\sqrt{n}},
$$

where in this case $\delta_0 = 0$.[^5]

> [!example] Example 5.6
> **Question.** Using the data in [Figure 5.7](#^fig-5-7), conduct a two-sided hypothesis test at $\alpha = 0.05$ to assess whether there is evidence to suggest that wetsuits have an effect on swim velocities during a 1500m swim.
>
> **Answer.**
>
> The hypotheses are $H_0: \delta = 0$ and $H_A: \delta \neq 0$. Let $\alpha = 0.05$.
>
> Calculate the $t$-statistic:
>
> $$
> t = \frac{\overline{x}_{\text{diff}} - \delta_0} {s_{\text{diff}}/\sqrt{n}} = \frac{0.078 - 0}{0.022/\sqrt{12}} = 12.32
> $$
>
> The two-sided $p$-value is
>
> $$
> p = P(T < -12.32) + P(T > 12.32),
> $$
>
> where $t$ has a $t$-distribution with $n-1 = 11$ degrees of freedom. The $t$-table shows that $p < 0.01$. Software can be used to show that $p = 8.9 \times 10^{-8}$, a very small value indeed.
>
> The data support the claim that the wetsuits changed swim velocity in a 1500m swim. The observed average increase of 0.078 m/s is significantly different than the null hypothesis of no change, and suggests that swim velocities are higher when swimmers wear wetsuits as opposed to swimsuits.

Calculating confidence intervals for paired data is also based on the differences between the values in each pair; the same approach as for single-sample data can be applied on the differences. For example, a two-sided 95% confidence interval for paired data has the form:

$$
\left(
  \overline{x}_{\text{diff}} - t^\star_{df} \times \frac{s_{\text{diff}}}{\sqrt{n}},
  \:\: \overline{x}_{\text{diff}} + t^\star_{df} \times \frac{s_{\text{diff}}}{\sqrt{n}} \right),
$$

where $t^\star$ is the point on a $t$-distribution with $df = n - 1$ for $n$ pairs, with area 0.025 to its right.

> [!question] Guided practice 5.7
> Using the data in [Figure 5.7](#^fig-5-7), calculate a 95% confidence interval for the average difference in swim velocities during a 1500m swim. Is the interval consistent with the results of the hypothesis test?
>
> > [!success]- Answer
> > Use the values of $\overline{x}_{\text{diff}}$ and $s_{\text{diff}}$ as calculated previously: 0.078 and 0.022. The $t^\star$ value of 2.20 has $df = 11$ and 0.025 area to the right. The confidence interval is ($0.078 \pm \frac{0.022}{\sqrt{12}}$) $\to$ (0.064, 0.091) m/s. With 95% confidence, $\delta$ lies between 0.064 m/s and 0.09 m/s. The interval does not include 0 (no change), which is consistent with the result of the hypothesis test.

> [!tip]- Code: Paired t-test on the swimsuit data
>
> > [!example]+ Python
> > ```python
> > import numpy as np
> > from scipy.stats import ttest_rel
> >
> > wet = np.array([1.57, 1.47, 1.42, 1.35, 1.22, 1.75, 1.64, 1.57, 1.56, 1.53, 1.49, 1.51])
> > swim = np.array([1.49, 1.37, 1.35, 1.27, 1.12, 1.64, 1.59, 1.52, 1.50, 1.45, 1.44, 1.41])
> >
> > result = ttest_rel(wet, swim)  # the same as ttest_1samp(wet - swim, 0)
> > low, high = result.confidence_interval(0.95)
> >
> > print(f"t = {result.statistic:.2f}, df = {result.df}, p = {result.pvalue:.2g}")
> > print(f"95% CI for the difference: ({low:.3f}, {high:.3f})")
> > ```
> >
> > Output:
> >
> > ```text
> > t = 12.32, df = 11, p = 8.9e-08
> > 95% CI for the difference: (0.064, 0.091)
> > ```
>
> > [!example]- TypeScript
> > ```typescript
> > import jStat from "jstat";
> > import { mean, sd, tTwoSided } from "./lib.ts";
> >
> > const wet = [1.57, 1.47, 1.42, 1.35, 1.22, 1.75, 1.64, 1.57, 1.56, 1.53, 1.49, 1.51];
> > const swim = [1.49, 1.37, 1.35, 1.27, 1.12, 1.64, 1.59, 1.52, 1.5, 1.45, 1.44, 1.41];
> >
> > const diff = wet.map((w, i) => w - swim[i]);
> > const df = diff.length - 1;
> > const se = sd(diff) / Math.sqrt(diff.length);
> > const t = mean(diff) / se;
> > const margin = jStat.studentt.inv(0.975, df) * se;
> >
> > console.log(`t = ${t.toFixed(2)}, df = ${df}, p = ${tTwoSided(t, df).toPrecision(2)}`);
> > console.log(`95% CI for the difference: (${(mean(diff) - margin).toFixed(3)}, ${(mean(diff) + margin).toFixed(3)})`);
> > ```
> >
> > Output:
> >
> > ```text
> > t = 12.32, df = 11, p = 8.9e-8
> > 95% CI for the difference: (0.064, 0.091)
> > ```
>
> > [!example]- Rust
> > ```rust
> > use biostat::{mean, sd, t_dist, t_two_sided};
> > use statrs::distribution::ContinuousCDF;
> >
> > fn main() {
> >     let wet = [1.57, 1.47, 1.42, 1.35, 1.22, 1.75, 1.64, 1.57, 1.56, 1.53, 1.49, 1.51];
> >     let swim = [1.49, 1.37, 1.35, 1.27, 1.12, 1.64, 1.59, 1.52, 1.50, 1.45, 1.44, 1.41];
> >
> >     let diff: Vec<f64> = wet.iter().zip(&swim).map(|(w, s)| w - s).collect();
> >     let n = diff.len() as f64;
> >     let (m, se, df) = (mean(&diff), sd(&diff) / n.sqrt(), n - 1.0);
> >     let t = m / se;
> >     let margin = t_dist(df).inverse_cdf(0.975) * se;
> >
> >     println!("t = {t:.2}, df = {df}, p = {:.1e}", t_two_sided(t, df));
> >     println!("95% CI for the difference: ({:.3}, {:.3})", m - margin, m + margin);
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > t = 12.32, df = 11, p = 8.9e-8
> > 95% CI for the difference: (0.064, 0.091)
> > ```
>
> File: `c05_paired_t`. [Setup and helper code](11-code-setup.md)

The general approach when analyzing paired data is to first calculate the differences between the values in each pair, then use those differences in methods for confidence intervals and tests for a single sample. Any conclusion from an analysis should be stated in terms of the original paired measurements.

## 5.3 Two-sample test for independent data

Does treatment using embryonic stem cells (ESCs) help improve heart function following a heart attack? New and potentially risky treatments are sometimes tested in animals before studies in humans are conducted. In a 2005 paper in *Lancet*, Menard, et al. describe an experiment in which 18 sheep with induced heart attacks were randomly assigned to receive cell transplants containing either ESCs or inert material.[^6] Various measures of cardiac function were measured 1 month after the transplant.

This design is typical of an intervention study. The analysis of such an experiment is an example of drawing inference about the difference in two population means, $\mu_1 - \mu_2$, when the data are independent, i.e., not paired. The point estimate of the difference, $\overline{x}_1 - \overline{x}_2$, is used to calculate a $t$-statistic that is the basis of confidence intervals and tests.

### 5.3.1 Confidence interval for a difference of means

[Figure 5.9](#^fig-5-9) contains summary statistics for the 18 sheep.[^7] Percent change in heart pumping capacity was measured for each sheep. A positive value corresponds to increased pumping capacity, which generally suggests a stronger recovery from the heart attack. Is there evidence for a potential treatment effect of administering stem cells?

|  | $n$ | $\overline{x}$ | $s$ |
| --- | --: | --: | --: |
| ESCs | 9 | 3.50 | 5.17 |
| control | 9 | -4.33 | 2.76 |

**Figure 5.9:** Summary statistics of the embryonic stem cell study. ^fig-5-9

![Histograms for both the embryonic stem cell group and the control group. Higher values are associated with greater improvement.|397](images/stemcelltherapyforhearts.webp)

**Figure 5.10:** Histograms for both the embryonic stem cell group and the control group. Higher values are associated with greater improvement. ^fig-5-10

[Figure 5.10](#^fig-5-10) shows that the distributions of percent change do not have any prominent outliers, which would indicate a deviation from normality; this suggests that each sample mean can be modeled using a $t$-distribution. Additionally, the sheep in the study are independent of each other, and the sheep between groups are also independent. Thus, the $t$-distribution can be used to model the difference of the two sample means.

> [!abstract] Using the $\boldsymbol{t}$-distribution for a difference in means
> The $t$-distribution can be used for inference when working with the standardized difference of two means if (1) each sample meets the conditions for using the $t$-distribution and (2) the samples are independent.

A confidence interval for a difference of two means has the same basic structure as previously discussed confidence intervals:

$$
(\overline{x}_{1} - \overline{x}_{2}) \pm t^\star_{df} \times \text{ SE }.
$$

The following formula is used to calculate the standard error of $\overline{x}_{1} - \overline{x}_{2}$. Since $\sigma$ is typically unknown, the standard error is estimated by using $s$ in place of $\sigma$.

$$
SE_{\overline{x}_{1} - \overline{x}_{2}} = \sqrt{\frac{\sigma_{1}^2}{n_{1}} + \frac{\sigma_{2}^2}{n_{2}}} \approx \sqrt{\frac{s_{1}^2}{n_{1}} + \frac{s_{2}^2}{n_{2}}}.
$$

In this setting, the $t$-distribution has a somewhat complicated formula for the degrees of freedom that is usually calculated with software.[^8] An alternative approach uses the smaller of $n_1 - 1$ and $n_2 - 1$ as the degrees of freedom.[^9]

> [!abstract] Distribution of a difference of sample means
> The sample difference of two means, $\overline{x}_1 - \overline{x}_2$, can be modeled using the $t$-distribution and the standard error
>
> $$
> \begin{align*}
> SE_{\overline{x}_{1} - \overline{x}_{2}} = \sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}} \tag{5.8}
> \end{align*}
> $$
>
> when each sample mean can itself be modeled using a $t$-distribution and the samples are independent. To calculate the degrees of freedom without using software, use the smaller of $n_1 - 1$ and $n_2 - 1$.

> [!example] Example 5.9
> **Question.** Calculate and interpret a 95% confidence interval for the effect of ESCs on the change in heart pumping capacity of sheep following a heart attack.
>
> **Answer.**
>
> The point estimate for the difference is $\overline{x}_1 - \overline{x}_2 = \overline{x}_{\text{esc}} - \overline{x}_{\text{control}} = 7.83$.
>
> The standard error is:
>
> $$
> \sqrt{\frac{s_{1}^2}{n_{1}} + \frac{s_{2}^2}{n_{2}}} = \sqrt{\frac{5.17^2}{9} + \frac{2.76^2}{9}} = 1.95.
> $$
>
> Since $n_1 = n_2 = 9$, use $df = 8$; $t^{\star}_{8} = 2.31$ for a 95% confidence interval. Alternatively, computer software can provide more accurate values: $df = 12.225, t^\star = 2.174$.
>
> The confidence interval is given by:
>
> $$
> (\overline{x}_{1} - \overline{x}_{2}) \pm t^\star_{df} \times \text{ SE } \quad\rightarrow\quad
> 7.83 \ \pm\ 2.31\times 1.95 \quad\rightarrow\quad (3.38, 12.38).
> $$
>
> With 95% confidence, the average amount that ESCs improve heart pumping capacity lies between 3.38% to 12.38%.[^10] The data provide evidence for a treatment effect of administering stem cells.

### 5.3.2 Hypothesis tests for a difference in means

Is there evidence that newborns from mothers who smoke have a different average birth weight than newborns from mothers who do not smoke? The dataset `births` contains data from a random sample of 150 cases of mothers and their newborns in North Carolina over a year; there are 50 cases in the smoking group and 100 cases in the nonsmoking group.[^11]

|  | fAge | mAge | weeks | weight | sexBaby | smoke |
| --: | --: | --: | --: | --: | --- | --- |
| 1 | NA | 13 | 37 | 5.00 | female | nonsmoker |
| 2 | NA | 14 | 36 | 5.88 | female | nonsmoker |
| 3 | 19 | 15 | 41 | 8.13 | male | smoker |
| $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ |  |
| 150 | 45 | 50 | 36 | 9.25 | female | nonsmoker |

**Figure 5.11:** Four cases from the `births` dataset.

> [!example] Example 5.10
> **Question.** Evaluate whether it is appropriate to apply the $t$-distribution to the difference in sample means between the two groups.
>
> **Answer.**
>
> Since the data come from a simple random sample and consist of less than 10% of all such cases, the observations are independent. While each distribution is strongly skewed, the large sample sizes of 50 and 100 allow for the use of the $t$-distribution to model each mean separately. Thus, the difference in sample means may be modeled using a $t$-distribution.

![The top panel represents birth weights for infants whose mothers smoked. The bottom panel represents the birth weights for infa|424](images/babysmokeplotoftwogroupstoexamineskew.webp)

**Figure 5.12:** The top panel represents birth weights for infants whose mothers smoked. The bottom panel represents the birth weights for infants whose mothers who did not smoke. The distributions exhibit moderate-to-strong and strong skew, respectively.

A hypothesis test can be conducted to evaluate whether there is a relationship between mother’s smoking status and average newborn birth weight. The null hypothesis represents the case of no difference between the groups, $H_0: \mu_{ns} - \mu_{s} = 0$, where $\mu_{ns}$ represents the population mean of newborn birthweight for infants with mothers who did not smoke, and $\mu_s$ represents mean newborn birthweight for infants with mothers who smoked. Under the alternative hypothesis, there is some difference in average newborn birth weight between the groups, $H_A: \mu_{ns} - \mu_{s} \neq 0$. The hypotheses can also be written as $H_0: \mu_{ns} = \mu_{s}$ and $H_A: \mu_{ns} \neq \mu_{s}$.

> [!abstract] Stating hypotheses for two-group data
> When testing a hypothesis about two independent groups, directly compare the two population means and state hypotheses in terms of $\mu_1$ and $\mu_2$.
>
> - For a two-sided test, $H_0: \mu_{1} = \mu_{2}$; $H_A: \mu_{1} \neq \mu_{2}$.
> - For a one-sided test, either $H_0: \mu_{1} = \mu_{2}$; $H_A: \mu_{1} > \mu_{2}$ or $H_0: \mu_{1} = \mu_{2}$; $H_A: \mu_{1} < \mu_{2}$.

In this setting, the formula for a $t$-statistic is:

$$
t = \dfrac{(\overline{x}_1 - \overline{x}_2) - (\mu_1 - \mu_2)}{SE_{\overline{x}_{1} - \overline{x}_{2}}} = \dfrac{(\overline{x}_1 - \overline{x}_2) - (\mu_1 - \mu_2)}{\sqrt{\dfrac{s_{1}^{2}}{n_1} + \dfrac{s_{2}^{2}}{n_2}}}.
$$

Under the null hypothesis of no difference between the groups, $H_0: \mu_{1} - \mu_{2} = 0$, the formula simplifies to

$$
t = \dfrac{(\overline{x}_1 - \overline{x}_2)}{\sqrt{\dfrac{s_{1}^{2}}{n_1} + \dfrac{s_{2}^{2}}{n_2}}}.
$$

> [!example] Example 5.11
> **Question.** Using [Figure 5.13](#^fig-5-13), conduct a hypothesis test to evaluate whether there is evidence that newborns from mothers who smoke have a different average birth weight than newborns from mothers who do not smoke.
>
> **Answer.**
>
> The hypotheses are $H_0: \mu_{1} = \mu_{2}$ and $H_A: \mu_{1} \neq \mu_{2}$, where $\mu_{1}$ represents the average newborn birth weight for nonsmoking mothers and $\mu_{2}$ represents average newborn birth weight for mothers who smoke. Let $\alpha = 0.05$.
>
> Calculate the $t$-statistic:
>
> $$
> t = \dfrac{(\overline{x}_1 - \overline{x}_2)}{\sqrt{\dfrac{s_{1}^{2}}{n_1} + \dfrac{s_{2}^{2}}{n_2}}} = \dfrac{7.18 - 6.78}{\sqrt{\frac{1.60^2}{100} + \frac{1.43^2}{50}}} = 1.54.
> $$
>
> Approximate the degrees of freedom as $50 - 1 = 49$. The $t$-score of 1.49 falls between the first and second columns in the $df = 49$ row of the $t$-table, so the two-sided $p$-value is between 0.10 and 0.20.[^12]
>
> This $p$-value is larger than the significance value, 0.05, so the null hypothesis is not rejected. There is insufficient evidence to state there is a difference in average birth weight of newborns from North Carolina mothers who did smoke during pregnancy and newborns from North Carolina mothers who did not smoke during pregnancy.

> [!tip]- Code: Two-sample t-test from summary statistics
>
> > [!example]+ Python
> > ```python
> > from scipy.stats import ttest_ind_from_stats
> >
> > result = ttest_ind_from_stats(
> >     mean1=7.18, std1=1.60, nobs1=100,  # nonsmokers
> >     mean2=6.78, std2=1.43, nobs2=50,   # smokers
> >     equal_var=False,  # Welch: do not assume equal standard deviations
> > )
> > print(f"t = {result.statistic:.2f}, p = {result.pvalue:.3f}")
> >
> > # With raw data instead: scipy.stats.ttest_ind(a, b, equal_var=False)
> > ```
> >
> > Output:
> >
> > ```text
> > t = 1.55, p = 0.124
> > ```
>
> > [!example]- TypeScript
> > ```typescript
> > import { tTwoSided } from "./lib.ts";
> >
> > type Summary = { mean: number; sd: number; n: number };
> >
> > function welch(a: Summary, b: Summary) {
> >   const [va, vb] = [a.sd ** 2 / a.n, b.sd ** 2 / b.n];
> >   const t = (a.mean - b.mean) / Math.sqrt(va + vb);
> >   // The exact degrees of freedom, rather than min(n1 - 1, n2 - 1)
> >   const df = (va + vb) ** 2 / (va ** 2 / (a.n - 1) + vb ** 2 / (b.n - 1));
> >   return { t, df, p: tTwoSided(t, df) };
> > }
> >
> > const { t, df, p } = welch({ mean: 7.18, sd: 1.6, n: 100 }, { mean: 6.78, sd: 1.43, n: 50 });
> > console.log(`t = ${t.toFixed(2)}, df = ${df.toFixed(1)}, p = ${p.toFixed(3)}`);
> > ```
> >
> > Output:
> >
> > ```text
> > t = 1.55, df = 108.5, p = 0.124
> > ```
>
> > [!example]- Rust
> > ```rust
> > use biostat::t_two_sided;
> >
> > struct Summary {
> >     mean: f64,
> >     sd: f64,
> >     n: f64,
> > }
> >
> > fn welch(a: &Summary, b: &Summary) -> (f64, f64, f64) {
> >     let (va, vb) = (a.sd.powi(2) / a.n, b.sd.powi(2) / b.n);
> >     let t = (a.mean - b.mean) / (va + vb).sqrt();
> >     // The exact degrees of freedom, rather than min(n1 - 1, n2 - 1)
> >     let df = (va + vb).powi(2) / (va.powi(2) / (a.n - 1.0) + vb.powi(2) / (b.n - 1.0));
> >     (t, df, t_two_sided(t, df))
> > }
> >
> > fn main() {
> >     let nonsmokers = Summary { mean: 7.18, sd: 1.60, n: 100.0 };
> >     let smokers = Summary { mean: 6.78, sd: 1.43, n: 50.0 };
> >     let (t, df, p) = welch(&nonsmokers, &smokers);
> >     println!("t = {t:.2}, df = {df:.1}, p = {p:.3}");
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > t = 1.55, df = 108.5, p = 0.124
> > ```
>
> TypeScript and Rust use the exact degrees of freedom formula from Section 5.6, as Python does internally. The book’s shortcut of 49 is more conservative.
>
> File: `c05_welch_t`. [Setup and helper code](11-code-setup.md)

|  | smoker | nonsmoker |
| --- | --: | --: |
| mean | 6.78 | 7.18 |
| st. dev. | 1.43 | 1.60 |
| samp. size | 50 | 100 |

**Figure 5.13:** Summary statistics for the `births` dataset. ^fig-5-13

### 5.3.3 The paired test vs. independent group test

In the two-sample setting, students often find it difficult to determine whether a paired test or an independent group test should be used. The paired test applies only in situations where there is a natural pairing of observations between groups, such as in the `swim` data. Pairing can be obvious, such as the two measurements for each swimmer, or more subtle, such as measurements of respiratory function in twins, where one member of the twin pair is treated with an experimental treatment and the other with a control. In the case of two independent groups, there is no natural way to pair observations.

A common error is to overlook pairing in data and assume that two groups are independent. The swimsuit data can be used to illustrate the possible harm in conducting an independent group test rather than a paired test. In [Section 5.2](#5.2%20Two-sample%20test%20for%20paired%20data), the paired $t$-test showed a significant difference in the swim velocities between swimmers wearing wetsuits versus regular swimsuits. Suppose the analysis had been conducted without accounting for the fact that the measurements were paired.

The mean and standard deviation for the 12 wet suit velocities are 1.51 and 0.14 (m/sec), respectively, and 1.43 and 0.14 (m/sec) for the 12 swim suit velocities. A two-group test statistic is:

$$
t = \frac{1.52 - 1.43}{\sqrt{0.14^2/12 + 0.14^2/12}} = 1.37.
$$

If the degrees of freedom are approximated as $11 = 12 - 1$, the two-sided $p$-value as calculated from software is 0.20. According to this method, the null hypothesis of equal mean velocities for the two suit types would not be rejected.

It is not difficult to show that the numerator of the paired test (the average of the within swimmer differences) and the numerator of the two-group test (the difference of the average times for the two groups) are identical. The values of the test statistics differ because the denominators are different—specifically, the standard errors associated with each statistic are different. For the paired test statistic, the standard error uses the standard deviation of the within pair differences (0.22) and has value $0.022/\sqrt{12} = 0.006$. The two-group test statistic combines the standard deviations for the original measurements and has value $\sqrt{0.14^2/12 + 0.14^2/12} = 0.06$. The standard error for the two-group test is 10-fold larger than for the paired test.

This striking difference in the standard errors is caused by the much lower variability of the individual velocity differences compared to the variability of the original measurements. Due to the correlation between swim velocities for a single swimmer, the differences in the two velocity measurements for each swimmer are consistently small, resulting in low variability. Pairing has allowed for increased precision in estimating the difference between groups.

The swim suit data illustrates the importance of context, which distinguishes a statistical problem from a purely mathematical one. While both the paired and two-group tests are numerically feasible to calculate, without an apparent error, the context of the problem dictates that the correct approach is to use a paired test.

> [!question] Guided practice 5.12
> Propose an experimental design for the embryonic stem cell study in sheep that would have required analysis with a paired $t$-test.
>
> > [!success]- Answer
> > The experiment could have been done on pairs of siblings, with one assigned to the treatment group and one assigned to the control group. Alternatively, sheep could be matched up based on particular characteristics relevant to the experiment; for example, sheep could be paired based on similar weight or age. Note that in this study, a design involving two measurements taken on each sheep would be impractical.

### 5.3.4 Case study: discrimination in developmental disability support

[Section 1.7.1](01-introduction-to-data.md#1.7.1%20Case%20study%20discrimination%20in%20developmental%20disability%20support) presented an analysis of the relationship between age, ethnicity, and amount of expenditures for supporting developmentally disabled residents in the state of California, using the `dds.discr` dataset. When the variable `age` is ignored, the expenditures per consumer is larger on average for White non-Hispanics than Hispanics, but [Figure 1.53](01-introduction-to-data.md#^fig-1-53) showed that average differences by ethnicity were much smaller within age cohorts. This section demonstrates the use of $t$-tests to conduct a more formal analysis of possible differences in expenditure by ethnicity, both overall (i.e., ignoring age) and within age cohorts.

#### Comparing expenditures overall

When ignoring age, expenditures within the ethnicity groups Hispanic and White non-Hispanic show substantial right-skewing ([Figure 1.45](01-introduction-to-data.md#^fig-1-45)). A transformation is advisable before conducting a $t$-test. As shown in [Figure 5.14](#^fig-5-14), a natural log transformation effectively eliminates skewing.

![A plot of log(expenditures) by ethnicity.|516](images/ddslogexpethnicityplot.webp)

**Figure 5.14:** A plot of `log(expenditures)` by `ethnicity`. ^fig-5-14

Is there evidence of a difference in mean expenditures by ethnic group? Conduct a $t$-test of the null hypothesis $H_0: \mu_1 = \mu_2$ versus the two-sided alternative $H_A: \mu_1 \neq \mu_2$, where $\mu_1$ is the population mean log expenditure in Hispanics and $\mu_2$ is the population mean log expenditure in White non-Hispanics.

|  | Ethnicity | $n$ | $\overline{x}$ | $s$ |
| --: | --- | --: | --: | --: |
| 1 | Hispanic | 376 | 8.56 | 1.17 |
| 2 | White non Hispanic | 401 | 9.47 | 1.35 |

**Figure 5.15:** Summary statistics for the transformed variable `log(expenditures)` in the `dds.discr` data. ^fig-5-15

The summary statistics required to calculate the $t$-statistic are shown in [Figure 5.15](#^fig-5-15). The $t$-statistic for the test is

$$
t = \frac{9.47 - 8.56}{\sqrt{1.35^2/401 + 1.17^2/376}} = 10.1.
$$

The degrees of freedom of the test can be approximated as $376 - 1 = 375$; the $p$-value can be calculated using a normal approximation. Regardless of whether a $t$ or normal distribution is used, the probability of a test statistic with absolute value larger than 10 is vanishingly small—the $p$-value is less than 0.001. When ignoring age, there is significant evidence of a difference in mean expenditures between Hispanics and White non-Hispanics. It appears that on average, White non-Hispanics receive a higher amount of developmental disability support from the state of California ($\overline{x}_1 < \overline{x}_2$).

However, as indicated in [Section 1.7.1](01-introduction-to-data.md#1.7.1%20Case%20study%20discrimination%20in%20developmental%20disability%20support), this is a misleading result. The analysis as conducted does not account for the confounding effect of age, which is associated with both expenditures and ethnicity. As individuals age, they typically require more support from the government. In this dataset, White non-Hispanics tend to be older than Hispanics; this difference in age distribution contributes to the apparent difference in expenditures between two groups.

#### Comparing expenditures within age cohorts

One way to account for the effect of age is to compare mean expenditures within age cohorts. When comparing individuals of similar ages but different ethnic groups, are the differences in mean expenditures larger than would be expected by chance alone?

[Figure 1.52](01-introduction-to-data.md#^fig-1-52) shows that the age cohort 13-17 is the largest among the Hispanic consumers, while the cohort 22-50 is the largest among White non-Hispanics. This section will examine the evidence against the null hypothesis of no difference in mean expenditures within these two cohorts.

[Figure 5.16](#^fig-5-16) shows that within both the age cohorts of 13-17 years and 22-50 years, the distribution of `expenditures` is reasonably symmetric; there is no need to apply a transformation before conducting a $t$-test. The skewing evident when age was ignored is due to the differing distributions of age within ethnicities.

(a)

![(a)A plot of expenditures by ethnicity in the age cohort 13 - 17. (b) A plot of expenditures by ethnicity in the age cohort 22|291](images/ddsexpethnicityage13.webp)

(b)

![(a)A plot of expenditures by ethnicity in the age cohort 13 - 17. (b) A plot of expenditures by ethnicity in the age cohort 22|291](images/ddsexpethnicityage22.webp)

**Figure 5.16:** (a)A plot of `expenditures` by `ethnicity` in the age cohort 13 - 17. (b) A plot of `expenditures` by `ethnicity` in the age cohort 22 - 50. ^fig-5-16

[Figure 5.17](#^fig-5-17) contains the summary statistics for computing the test statistic to compare expenditures in the two groups within this age cohort. The test statistic has value $t = 0.318$, with degrees of freedom 66. The two-sided $p$-value is 0.75. There is not evidence of a difference between mean expenditures in Hispanics and White non-Hispanics ages 13-17.

|  | Ethnicity | $n$ | $\overline{x}$ | $s$ |
| --: | --- | --: | --: | --: |
| 1 | Hispanic | 103 | 3955.28 | 938.82 |
| 2 | White not Hispanic | 67 | 3904.36 | 1071.02 |

**Figure 5.17:** Summary statistics for `expenditures`, Ages 13-17. ^fig-5-17

The analysis of the age cohort 22 - 50 years shows the same qualitative result. The $t$-statistic calculated from the summary statistics in [Figure 5.18](#^fig-5-18) has value $t = 0.659$ and $p$-value 0.51. Just as in the 13-17 age cohort, there is insufficient evidence to reject the null hypothesis of no difference between the means.

|  | Ethnicity | $n$ | $\overline{x}$ | $s$ |
| --: | --- | --: | --: | --: |
| 1 | Hispanic | 43 | 40924.12 | 6467.09 |
| 2 | White not Hispanic | 133 | 40187.62 | 6081.33 |

**Figure 5.18:** Summary statistics for `expenditures`, Ages 22 - 50. ^fig-5-18

The inference-based analyses for these two age cohorts support the conclusions reached through the exploratory approach used in [Section 1.7.1](01-introduction-to-data.md#1.7.1%20Case%20study%20discrimination%20in%20developmental%20disability%20support)—comparing individuals of similar ages shows that there are not large differences between mean expenditures for White non-Hispanics versus Hispanics. An analysis that accounts for age as a confounding variable does not suggest there is evidence of ethnic discrimination in developmental disability support provided by the State of California.

### 5.3.5 Pooled standard deviation estimate

Occasionally, two populations will have standard deviations that are so similar that they can be treated as identical. For example, historical data or a well-understood biological mechanism may justify this strong assumption. In such cases, it can be more precise to use a pooled standard deviation to make inferences about the difference in population means.

The **pooled standard deviation** of two groups uses data from both samples to estimate the common standard deviation and standard error. If there are good reasons to believe that the population standard deviations are equal, an improved estimate of the group variances can be obtained by pooling the data from the two groups:

$$
\begin{align*}
s_{\text{pooled}}^2 = \frac{s_1^2 (n_1-1) + s_2^2 (n_2-1)}{n_1 + n_2 - 2},
\end{align*}
$$

where $n_1$ and $n_2$ are the sample sizes, and $s_1$ and $s_2$ represent the sample standard deviations. In this setting, the $t$-statistic uses $s_{\text{pooled}}^2$ in place of $s_1^2$ and $s_2^2$ in the standard error formula, and the degrees of freedom for the $t-$statistic is the sum of the degrees of freedom for the two sample variances:

$$
\text{df} = (n_1 - 1) + (n_2 - 1) = n_1 + n_2 - 2.
$$

The $t$-statistic for testing the null hypothesis of no difference between population means becomes

$$
t = \frac{\overline{x}_1 - \overline{x}_2}{s_{\text{pooled}}\sqrt{\frac{1}{n_1} + \frac{1}{n_2}}}.
$$

The formula for the two-sided confidence interval for the difference in population means is

$$
(\overline{x}_1 - \overline{x}_2) \pm t^{\star} \times s_{\text{pooled}} \sqrt{\frac{1}{n_1} + \frac{1}{n_2}},
$$

where $t^{\star}$ is the point on a $t$-distribution with $n_1 + n_2 -2$ degrees of freedom chosen according to the confidence coefficient.

The benefits of pooling the standard deviation are realized through obtaining a better estimate of the standard deviation for each group and using a larger degrees of freedom parameter for the $t$-distribution. Both of these changes may permit a more accurate model of the sampling distribution of $\overline{x}_1 - \overline{x}_2$, if the standard deviations of the two groups are indeed equal. In most applications, however, it is difficult to verify the assumption of equal population standard deviations, and thus safer to use the methods discussed in [Sections 5.3.1](#5.3.1%20Confidence%20interval%20for%20a%20difference%20of%20means) and [5.3.2](#5.3.2%20Hypothesis%20tests%20for%20a%20difference%20in%20means).

## 5.4 Power calculations for a difference of means

Designing a study often involves many complex issues; perhaps the most important statistical issue in study design is the choice of an appropriate sample size. The **power** of a statistical test is the probability that the test will reject the null hypothesis when the alternative hypothesis is true; sample sizes are chosen to make that probability sufficiently large, typically between 80% and 90%.

Two competing considerations arise when choosing a sample size. The sample size should be sufficiently large to allow for important group differences to be detected in a hypothesis test. Practitioners often use the term ‘detecting a difference’ to mean correctly rejecting a null hypothesis, i.e., rejecting a null hypothesis when the alternative is true. If a study is so small that detecting a statistically significant difference is unlikely even when there are potentially important differences, enrolling participants might be unethical, since subjects could potentially be exposed to a dangerous experimental treatment. However, it is also unethical to conduct studies with an overly large sample size, since more participants than necessary would be exposed to an intervention with uncertain value. Additionally, collecting data is typically expensive and time consuming; it would be a waste of valuable resources to design a study with an overly large sample size.

This section begins by illustrating relevant concepts in the context of a hypothetical clinical trial, where the goal is to calculate a sufficient sample size for being 80% likely to detect practically important effects.[^13] Afterwards, formulas are provided for directly calculating sample size, as well as references to software that can perform the calculations.

### 5.4.1 Reviewing the concepts of a test

> [!example] Example 5.13
> **Question.** A company would like to run a clinical trial with participants whose systolic blood pressures are between 140 and 180 mmHg. Suppose previously published studies suggest that the standard deviation of patient blood pressures will be about 12 mmHg, with an approximately symmetric distribution.[^14] What would be the approximate standard error for $\overline{x}_{ \text{trmt}} - \overline{x}_{ \text{ctrl}}$ if 100 participants were enrolled in each treatment group?
>
> **Answer.**
>
> The standard error is calculated as follows:
>
> $$
> \begin{align*}
> SE_{\overline{x}_{ \text{trmt}} - \overline{x}_{ \text{ctrl}}}
>   = \sqrt{\frac{s_{ \text{trmt}}^2}{n_{ \text{trmt}}} + \frac{s_{ \text{ctrl}}^2}{n_{ \text{ctrl}}}}
>   = \sqrt{\frac{12^2}{100} + \frac{12^2}{100}}
>   = 1.70.
> \end{align*}
> $$
>
> This may be an imperfect estimate of $SE_{\overline{x}_{ \text{trmt}} - \overline{x}_{\text{ctrl}}}$, since the standard deviation estimate of 12 mmHg from prior data may not be correct. However, it is sufficient for getting started, and making an assumption like this is often the only available option.

Since the degrees of freedom are greater than 30, the distribution of $\overline{x}_{ \text{trmt}} - \overline{x}_{ \text{ctrl}}$ will be approximately normal. Under the null hypothesis, the mean is 0 and the standard deviation is 1.70 (from the standard error).

![Null distribution for the t-statistic in Example 5.14.|612](images/power-null-a-0-1-7.webp)

**Figure 5.19:** Null distribution for the t-statistic in [Example 5.14](#^eq-5-14).

> [!example] Example 5.14
> **Question.** For what values of $\overline{x}_{\text{trmt}} - \overline{x}_{\text{ctrl}}$ would the null hypothesis be rejected, using $\alpha = 0.05$?
>
> **Answer.**
>
> If the observed difference is in the far left or far right tail of the null distribution, there is sufficient evidence to reject the null hypothesis. For $\alpha = 0.05$, $H_0$ is rejected if the difference is in the lower 2.5% or upper 2.5% tail:
>
> - **Lower 2.5%:** For the normal model, this is 1.96 standard errors below 0, so any difference smaller than $-1.96 \times 1.70 = -3.332$ mmHg.
> - **Upper 2.5%:** For the normal model, this is 1.96 standard errors above 0, so any difference larger than $1.96 \times 1.70 = 3.332$ mmHg.
>
> The boundaries of these **rejection regions** are shown below. Note that if the new treatment is effective, mean blood pressure should be lower in the treatment group than in the control group; i.e., the difference should be in the lower tail.
>
> ![|612](images/power-null-b-0-1-7-with-rejection-region.webp)

^eq-5-14

The next step is to perform some hypothetical calculations to determine the probability of rejecting the null hypothesis if the alternative hypothesis were true.

### 5.4.2 Computing the power for a 2-sample test

If there is a real effect from an intervention, and the effect is large enough to have practical value, the probability of detecting that effect is referred to as the **power**. Power can be computed for different sample sizes or different effect sizes.

There is no easy way to define when an effect size is large enough to be of value; this is not a statistical issue. For example, in a clinical trial, the scientifically significant effect is the incremental value of the intervention that would justify changing current clinical recommendations from an existing intervention to a new one. In such a setting, the effect size is usually determined from long discussions between the research team and study sponsors.

Suppose that for this hypothetical blood pressure medication study, the researchers are interested in detecting any effect on blood pressure that is 3 mmHg or larger than the standard medication. Here, 3 mmHg is the minimum **population effect size** of interest.

> [!example] Example 5.15
> **Question.** Suppose the study proceeded with 100 patients per treatment group and the new drug does reduce average blood pressure by an additional 3 mmHg relative to the standard medication. What is the probability of detecting this effect?
>
> **Answer.**
>
> Determine the sampling distribution for $\overline{x}_{\text{trmt}} - \overline{x}_{\text{ctrl}}$ when the true difference is $-3$ mmHg; this has the same standard deviation of 1.70 as the null distribution, but the mean is shifted 3 units to the left. Then, calculate the fraction of the distribution for $\overline{x}_{\text{trmt}} - \overline{x}_{\text{ctrl}}$ that falls within the rejection region for the null distribution, as shown in [Figure 5.20](#^fig-5-20).
>
> The probability of being in the left side of the rejection region ($x < -3.332$) can be calculated by converting to a $Z$-score and using either the normal probability table or statistical software.[^15]
>
> $$
> Z = \frac{-3.332 - (-3)}{1.7}= -0.20 \quad \to \quad P(Z \leq -0.20) = 0.4207.
> $$
>
> The power for the test is about 42% when $\mu_{\text{trmt}} - \mu_{\text{ctrl}} = -3$ mm/Hg and each group has a sample size of 100.

![The rejection regions are outside of the dotted lines. Recall that the boundaries for  alpha = 0.05 were calculated to be  pm 3|626](images/power-null-d-0-1-7-with-alt-at-3-and-shaded.webp)

**Figure 5.20:** The rejection regions are outside of the dotted lines. Recall that the boundaries for $\alpha = 0.05$ were calculated to be $\pm 3.332$ mmHg. ^fig-5-20

### 5.4.3 Determining a proper sample size

The last example demonstrated that with a sample size of 100 in each group, there is a probability of about 0.42 of detecting an effect size of 3 mmHg. If the study were conducted with this sample size, even if the new medication reduced blood pressure by 3 mmHg compared to the control group, there is a less than 50% chance of concluding that the medication is beneficial. Studies with low power are often inconclusive, and there are important reasons to avoid such a situation:

- Participants were subjected to a drug for a study that may have little scientific value.
- The company may have invested hundreds of millions of dollars in developing the new drug, and may now be left with uncertainty about its potential.
- Another clinical trial may need to be conducted to obtain a more conclusive answer as to whether the drug does hold any practical value, and that would require substantial time and expense.

To ensure a higher probability of detecting a clinically important effect, a larger sample size should be chosen. What about a study with 500 patients per group?

> [!question] Guided practice 5.16
> Calculate the power to detect a change of -3 mmHg using a sample size of 500 per group. Recall that the standard deviation of patient blood pressures was expected to be about 12 mmHg.
>
> > [!success]- Answer
> > (a) The standard error will now be $SE = \sqrt{\frac{12^2}{500} + \frac{12^2}{500}} = 0.76$.
> > (b) The null distribution, rejection boundaries, and alternative distribution are shown below. The rejection regions are the areas outside the two dotted lines at $\overline{x}_{trmt} - \overline{x}_{ctrl} \pm 0.76 \times 1.96 = \pm 1.49$.
> > ![|576](images/power-null-0-0-76-with-alt-at-3-and-shaded.webp)
> > (c) Compute the $Z$-score and find the tail area, $Z = \frac{-1.49 - (-3)}{0.76} = 1.99 \to P(Z \leq 1.99) = 0.9767$, which is the power of the test for a difference of 3 mmHg. With 500 patients per group, the study would be 97.7% likely to detect an effect size of 3 mmHg.
>
> - (a) Determine the standard error.
> - (b) Identify the null distribution and rejection regions, as well as the alternative distribution when $\mu_{trmt} - \mu_{ctrl} = -3$.
> - (c) Compute the probability of rejecting the null hypothesis.

With a sample size of 500 per group, the power of the test is much larger than necessary. Not only does this lead to a study that would be overly expensive and time consuming, it also exposes more patients than necessary to the experimental drug.

Sample sizes are generally chosen such that power is around 80%, although in some cases 90% is the target. Other values may be reasonable for a specific context, but 80% and 90% are most commonly chosen as a good balance between high power and limiting the number of patients exposed to a new treatment (as well as reducing experimental costs).

> [!example] Example 5.17
> **Question.** Identify the sample size that would lead to a power of 80%.
>
> **Answer.**
>
> The $Z$-score that defines a lower tail area of 0.80 is about $Z = 0.84$. In other words, 0.84 standard errors from -3, the mean of the alternative distribution.
>
> ![|670](images/power-best-sample-size.webp)
>
> For $\alpha = 0.05$, the rejection region always extends 1.96 standard errors from 0, the center of the null distribution.
>
> The distance between the centers of the null and alternative distributions can be expressed in terms of the standard error:
>
> $$
> \begin{align*}
> (0.84 \times SE) + (1.96 \times SE) = 2.8 \times SE.
> \end{align*}
> $$
>
> This quantity necessarily equals the minimum effect size of interest, 3 mmHg, which is the distance between -3 and 0. It is then possible to solve for $n$:
>
> $$
> \begin{align*}
> 3 &= 2.8 \times SE \\
> 3 &= 2.8 \times \sqrt{\frac{12^2}{n} + \frac{12^2}{n}} \\
> n &= \frac{2.8^2}{3^2} \times \left( 12^2 + 12^2 \right) = 250.88
> \end{align*}
> $$
>
> The study should enroll at least 251 patients per group for 80% power. Note that sample size should always be rounded up in order to achieve the desired power. Even if the calculation had yielded a number closer to 250 (e.g., 250.25), the study should still enroll 251 patients per grou, since having 250 patients per group would result in a power lower than 80%.

> [!tip]- Code: Power and sample size
>
> > [!example]+ Python
> > ```python
> > from math import ceil, sqrt
> > from scipy.stats import norm
> > from statsmodels.stats.power import TTestIndPower
> >
> > sd, effect, alpha = 12, 3, 0.05
> > z_crit = norm.ppf(1 - alpha / 2)
> >
> > def power(n_per_group):
> >     se = sqrt(2 * sd**2 / n_per_group)
> >     return norm.cdf(effect / se - z_crit)
> >
> > print(f"power with 100 per group: {power(100):.3f}")
> > print(f"power with 500 per group: {power(500):.3f}")
> >
> > n = 2 * sd**2 * (z_crit + norm.ppf(0.80)) ** 2 / effect**2
> > print(f"n per group for 80% power: {ceil(n)}")
> >
> > # Library version, using the t-distribution (so slightly larger)
> > n_t = TTestIndPower().solve_power(effect_size=effect / sd, alpha=alpha, power=0.80)
> > print(f"n per group, t-based:      {ceil(n_t)}")
> > ```
> >
> > Output:
> >
> > ```text
> > power with 100 per group: 0.424
> > power with 500 per group: 0.977
> > n per group for 80% power: 252
> > n per group, t-based:      253
> > ```
>
> > [!example]- TypeScript
> > ```typescript
> > import jStat from "jstat";
> >
> > const [sd, effect, alpha] = [12, 3, 0.05];
> > const z = (p: number) => jStat.normal.inv(p, 0, 1);
> > const zCrit = z(1 - alpha / 2);
> >
> > const power = (nPerGroup: number) =>
> >   jStat.normal.cdf(effect / Math.sqrt((2 * sd ** 2) / nPerGroup) - zCrit, 0, 1);
> >
> > console.log(`power with 100 per group: ${power(100).toFixed(3)}`);
> > console.log(`power with 500 per group: ${power(500).toFixed(3)}`);
> >
> > const n = (2 * sd ** 2 * (zCrit + z(0.8)) ** 2) / effect ** 2;
> > console.log(`n per group for 80% power: ${Math.ceil(n)}`);
> > ```
> >
> > Output:
> >
> > ```text
> > power with 100 per group: 0.424
> > power with 500 per group: 0.977
> > n per group for 80% power: 252
> > ```
>
> > [!example]- Rust
> > ```rust
> > use statrs::distribution::{ContinuousCDF, Normal};
> >
> > fn main() {
> >     let dist = Normal::standard();
> >     let (sd, effect, alpha) = (12.0_f64, 3.0_f64, 0.05);
> >     let z_crit = dist.inverse_cdf(1.0 - alpha / 2.0);
> >
> >     let power = |n_per_group: f64| {
> >         let se = (2.0 * sd.powi(2) / n_per_group).sqrt();
> >         dist.cdf(effect / se - z_crit)
> >     };
> >     println!("power with 100 per group: {:.3}", power(100.0));
> >     println!("power with 500 per group: {:.3}", power(500.0));
> >
> >     let n = 2.0 * sd.powi(2) * (z_crit + dist.inverse_cdf(0.80)).powi(2) / effect.powi(2);
> >     println!("n per group for 80% power: {}", n.ceil());
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > power with 100 per group: 0.424
> > power with 500 per group: 0.977
> > n per group for 80% power: 252
> > ```
>
> The book gets 251 per group because it rounds 1.96 + 0.84 to 2.8. Unrounded values give 252.
>
> File: `c05_power`. [Setup and helper code](11-code-setup.md)

> [!question] Guided practice 5.18
> Suppose the targeted power is 90% and $\alpha = 0.01$. How many standard errors should separate the centers of the null and alternative distributions, where the alternative distribution is centered at the minimum effect size of interest? Assume the test is two-sided.
>
> > [!success]- Answer
> > Find the $Z$-score such that 90% of the distribution is below it: $Z = 1.28$. Next, find the cutoffs for the rejection regions: $\pm 2.58$. Thus, the centers of the null and alternative distributions should be about $1.28 + 2.58 = 3.86$ standard errors apart.

[Figure 5.21](#^fig-5-21) shows the power for sample sizes from 20 participants to 5,000 participants when $\alpha = 0.05$ and the true difference is -3 mmHg. While power increases with sample size, having more than 250-300 participants provides little additional value towards detecting an effect.

![The curve shows the power for different sample sizes in the context of the blood pressure example when the true difference is -|566](images/power-curve-neg-3.webp)

**Figure 5.21:** The curve shows the power for different sample sizes in the context of the blood pressure example when the true difference is -3. ^fig-5-21

### 5.4.4 Formulas for power and sample size

The previous sections have illustrated how power and sample size can be calculated from first principles, using the fundamental ideas behind distributions and testing. In practice, power and sample size calculations are so important that statistical software should be the method of choice; there are many commercially available and public domain programs for performing such calculations. However, hand calculations using formulas can provide quick estimates in the early stages of planning a study.

Use the following formula to calculate sample size for comparing two means, assuming each group will have $n$ participants:

$$
n = \frac{(\sigma_1^2 + \sigma_2^2)( z_{1-\alpha/2} + z_{1-\beta})^2}
{\Delta^2}.
$$

In this formula:

- $\mu_1, \mu_2, \sigma_1, \text{ and } \sigma_2$ are the population means and standard deviations of the two groups.
- $\Delta = \mu_1 - \mu_2$ is the minimally important difference that investigators wish to detect.
- The null and alternative hypotheses are $H_0: \Delta = 0$ (i.e., no difference between the means) and $H_A: \Delta \neq 0$, i.e., a two-sided alternative.
- The two-sided significance level is $\alpha$, and $z_{1-\alpha/2}$ is the point on a standard normal distribution with area $1-\alpha/2$ to its left and $\alpha/2$ area to its right.
- $\beta$ is the probability of incorrectly failing to reject $H_0$ for a specified value of $\Delta$; $1- \beta$ is the power. The value $z_{1-\beta}$ is the point on a standard normal distribution with area $1 - \beta$ to its left.

For a study with sample size $n$ per group, where $Z$ is a normal random variable with mean 0 and standard deviation 1, power is given by:

$$
\text{Power } = P\left(  Z <-z_{1 - \alpha/2} + \frac{\Delta}
    {\sqrt{\sigma_1^2/n + \sigma_2^2/n}}\right).
$$

These formulas could have been used to do the earlier power and sample size calculations for the hypothetical study of blood pressure lowering medication. To calculate the sample size needed for 80% power in detecting a change of 3 mmHg, $\alpha = 0.05$, $1 - \beta = 0.80$, $\Delta = 3$ mmHg, and $\sigma_1 = \sigma_2 = 12$ mmHg. The formula yields a sample size $n$ per group of

$$
n = \frac{(12^2 + 12^2)(1.96 + 0.84)^2}{(-3.0)^2} = 250.88,
$$

which can be rounded up to 251.

The formula for power can be used to verify the sample size of 251:

$$
\begin{align*}
\text{Power } &= P\left(Z < -1.96 + \frac{3}
    {\sqrt{12^2/251 + 12^2/251}}\right) \\
&= P(Z < 1.25) \\
&= 0.85.
\end{align*}
$$

The calculated power is slightly larger than 80% because of the rounding to 251.

The sample size calculations done before any data are collected are one of the most critical aspects of conducting a study. If an analysis is done incorrectly, it can be redone once the error is discovered. However, if data were collected for a sample size that is either too large or too small, it can be impossible to correct the error, especially in studies with human subjects. As a result, sample size calculations are nearly always done using software. For two-sample $t$-tests, the R function `power.t.test` is both freely available and easy to use.

## 5.5 Comparing means with ANOVA

In some settings, it is useful to compare means across several groups. It might be tempting to do pairwise comparisons between groups; for example, if there are three groups ($A, B, C$), why not conduct three separate $t$-tests ($A$ vs. $B$, $A$ vs. $C$, $B$ vs. $C$)? Conducting multiple tests on the same data increases the rate of Type I error, making it more likely that a difference will be found by chance, even if there is no difference among the population means. Multiple testing is discussed further in [Section 5.5.3](#5.5.3%20Multiple%20comparisons%20and%20controlling%20Type%20I%20Error%20rate).

Instead, the methodology behind a $t$-test can be generalized to a procedure called **analysis of variance (ANOVA)**, which uses a single hypothesis test to assess whether the means across several groups are equal. Strong evidence favoring the alternative hypothesis in ANOVA is described by unusually large differences among the group means.

- The mean outcome is the same across all $k$ groups. In statistical notation, $\mu_1 = \mu_2 = \cdots = \mu_k$ where $\mu_i$ represents the mean of the outcome for observations in category $i$.
- At least one mean is different.

There are three conditions on the data that must be checked before performing ANOVA: 1) observations are independent within and across groups, 2) the data within each group are nearly normal, and 3) the variability across the groups is about equal.

> [!example] Example 5.19
> **Question.** Examine [Figure 5.22](#^fig-5-22). Compare groups I, II, and III. Is it possible to visually determine if the differences in the group centers is due to chance or not? Now compare groups IV, V, and VI. Do the differences in these group centers appear to be due to chance?
>
> **Answer.**
>
> It is difficult to discern a difference in the centers of groups I, II, and III, because the data within each group are quite variable relative to any differences in the average outcome. However, there appear to be differences in the centers of groups IV, V, and VI. For instance, group V appears to have a higher mean than that of the other two groups. The differences in centers for groups IV, V, and VI are noticeable because those differences are large relative to the variability in the individual observations within each group.

![Side-by-side dot plot for the outcomes for six groups.|485](images/toyanova.webp)

**Figure 5.22:** Side-by-side dot plot for the outcomes for six groups. ^fig-5-22

### 5.5.1 Analysis of variance (ANOVA) and the ${F}$-test

The `famuss` dataset was introduced in [Chapter 1](01-introduction-to-data.md), [Section 1.2.2](01-introduction-to-data.md#1.2.2%20Types%20of%20variables). In the FAMuSS study, researchers examined the relationship between muscle strength and genotype at a location on the ACTN3 gene. The measure for muscle strength is percent change in strength in the non-dominant arm (`ndrm.ch`). Is there a difference in muscle strength across the three genotype categories (`CC`, `CT`, `TT`)?

> [!question] Guided practice 5.20
> The null hypothesis under consideration is the following: $\mu_{\texttt{CC}} = \mu_{\texttt{CT}} = \mu_{\texttt{TT}}$. Write the null and corresponding alternative hypotheses in plain language.
>
> > [!success]- Answer
> > $H_0$: The average percent change in non-dominant arm strength is equal across the three genotypes. $H_A$: The average percent change in non-dominant arm strength varies across some (or all) groups.

[Figure 5.23](#^fig-5-23) provides summary statistics for each group. A side-by-side boxplot for the change in non-dominant arm strength is shown in [Figure 5.24](#^fig-5-24); [Figure 5.25](#^fig-5-25) shows the Q-Q plots by each genotype. Notice that the variability appears to be approximately constant across groups; nearly constant variance across groups is an important assumption that must be satisfied for using ANOVA. Based on the Q-Q plots, there is evidence of moderate right skew; the data do not follow a normal distribution very closely, but could be considered to ’loosely’ follow a normal distribution.[^16] It is reasonable to assume that the observations are independent within and across groups; it is unlikely that participants in the study were related, or that data collection was carried out in a way that one participant’s change in arm strength could influence another’s.

|  | `CC` | `CT` | `TT` |
| --- | --: | --: | --: |
| Sample size ($n_i$) | 173 | 261 | 161 |
| Sample mean ($\bar{x}_i$) | 48.89 | 53.25 | 58.08 |
| Sample SD ($s_i$) | 29.96 | 33.23 | 35.69 |

**Figure 5.23:** Summary statistics of change in non-dominant arm strength, split by genotype. ^fig-5-23

![Side-by-side box plot of the change in non-dominant arm strength for 595 participants across three groups.|306](images/famussboxplot-2.webp)

**Figure 5.24:** Side-by-side box plot of the change in non-dominant arm strength for 595 participants across three groups. ^fig-5-24

![Q-Q plots of the change in non-dominant arm strength for 595 participants across three groups.|712](images/famussnormal.webp)

**Figure 5.25:** Q-Q plots of the change in non-dominant arm strength for 595 participants across three groups. ^fig-5-25

> [!example] Example 5.21
> **Question.** The largest difference between the sample means is between the `CC` and `TT` groups. Consider again the original hypotheses:
>
> - $\mu_{\texttt{CC}} = \mu_{\texttt{CT}} = \mu_{\texttt{TT}}$
> - The average percent change in non-dominant arm strength ($\mu_i$) varies across some (or all) groups.
>
> Why might it be inappropriate to run the test by simply estimating whether the difference of $\mu_{\texttt{CC}}$ and $\mu_{\texttt{TT}}$ is statistically significant at a 0.05 significance level?
>
> **Answer.**
>
> It is inappropriate to informally examine the data and decide which groups to formally test. This is a form of **data fishing**; choosing the groups with the largest differences for the formal test will lead to an increased chance of incorrectly rejecting the null hypothesis (i.e., an inflation in the Type I error rate). Instead, all the groups should be tested using a single hypothesis test.

Analysis of variance focuses on answering one question: is the variability in the sample means large enough that it seems unlikely to be from chance alone? The variation between groups is referred to as the **mean square between groups ($MSG$)**; the $MSG$ is a measure of how much each group mean varies from the overall mean. Let $\overline{x}$ represent the mean of outcomes across all groups, where $\overline{x}_i$ is the mean of outcomes in a particular group $i$ and $n_i$ is the sample size of group $i$. The mean square between groups is:

$$
MSG = \frac{1}{k-1}\sum_{i=1}^{k} n_{i}\left(\overline{x}_{i} - \overline{x}\right)^{2} = \frac{1}{\text{df}_{G}}SSG,
$$

where $SSG$ is the **sum of squares between groups**, $\sum_{i=1}^{k} n_{i}\left(\overline{x}_{i} - \overline{x}\right)^{2}$, and $\text{df}_{G}=k-1$ is the degrees of freedom associated with the $MSG$ when there are $k$ groups.

Under the null hypothesis, any observed variation in group means is due to chance and there is no real difference between the groups. In other words, the null hypothesis assumes that the groupings are non-informative, such that all observations can be thought of as belonging to a single group. If this scenario is true, then it is reasonable to expect that the variability between the group means should be equal to the variability observed within a single group. The **mean square error ($MSE$)** is a pooled variance estimate with associated degrees of freedom $\text{df}_E=n-k$ that provides a measure of variability within the groups. The mean square error is computed as:

$$
MSE = \frac{1}{n-k}\sum_{i=1}^{k} (n_i-1)s_i^{2} = \frac{1}{\text{df}_{E}}SSE,
$$

where the $SSE$ is the **sum of squared errors**, $n_i$ is the sample size of group $i$, and $s_i$ is the standard deviation of group $i$.

Under the null hypothesis that all the group means are equal, any differences among the sample means are only due to chance; thus, the $MSG$ and $MSE$ should also be equal. ANOVA is based on comparing the $MSG$ and $MSE$. The test statistic for ANOVA, the **F-statistic**, is the ratio of the between-group variability to the within-group variability:

$$
\begin{align*}
F = \frac{MSG}{MSE}. \tag{5.22}
\end{align*}
$$

> [!example] Example 5.23
> **Question.** Calculate the $F$-statistic for the `famuss` data summarized in [Figure 5.23](#^fig-5-23). The overall mean $\overline{x}$ across all observations is 53.29.
>
> **Answer.**
>
> First, calculate the $MSG$ and $MSE$.
>
> $$
> \begin{align*}
> MSG =& \frac{1}{k-1}\sum_{i=1}^{k} n_{i}\left(\bar{x}_{i} - \bar{x}\right)^{2} \\
> =& \frac{1}{3-1} [(173)(48.89 - 53.29)^{2} + (261)(53.25 - 53.29)^{2} + (161)(58.08 - 53.29)^{2} ] \\
> =& 3521.69 \\
> MSE =& \frac{1}{n-k}\sum_{i=1}^{k} (n_i-1)s_i^{2} \\
> =& \frac{1}{595-3}[(173-1)(29.96^2) + (261-1)(33.23^2) + (161-1)(35.69^2)] \\
> =& 1090.02
> \end{align*}
> $$
>
> The $F$-statistic is the ratio:
>
> $$
> \dfrac{MSG}{MSE} = \dfrac{3521.69}{1090.02} = 3.23.
> $$

A $p$-value can be computed from the $F$-statistic using an $F$-distribution, which has two associated parameters: $\text{df}_{1}$ and $\text{df}_{2}$. For the $F$-statistic in ANOVA, $\text{df}_{1} = \text{df}_{G}$ and $\text{df}_{2}= \text{df}_{E}$. An $F$ distribution with 2 and 592 degrees of freedom, corresponding to the $F$-statistic for the genotype and muscle strength hypothesis test, is shown in [Figure 5.26](#^fig-5-26).

![An F-distribution with  text{df}_1=2 and  text{df}_2=592. The tail area greater than F = 3.23 is shaded.|411](images/fdist2and592shaded.webp)

**Figure 5.26:** An $F$-distribution with $\text{df}_1=2$ and $\text{df}_2=592$. The tail area greater than $F = 3.23$ is shaded. ^fig-5-26

The larger the observed variability in the sample means ($MSG$) relative to the within-group variability ($MSE$), the larger $F$ will be. Larger values of $F$ represent stronger evidence against the null hypothesis. The upper tail of the distribution is used to compute a $p$-value, which is typically done using statistical software.

> [!example] Example 5.24
> **Question.** The $p$-value corresponding to the test statistic is equal to about 0.04. Does this provide strong evidence against the null hypothesis at significance level $\alpha = 0.05$?
>
> **Answer.**
>
> The $p$-value is smaller than 0.05, indicating the evidence is strong enough to reject the null hypothesis at a significance level of 0.05. The data suggest that average change in strength in the non-dominant arm varies by participant genotype.

> [!abstract] The $\boldsymbol{F}$-statistic and the $\boldsymbol{F}$-test
> Analysis of variance (ANOVA) is used to test whether the mean outcome differs across two or more groups. ANOVA uses a test statistic $F$, which represents a standardized ratio of variability in the sample means relative to the variability within the groups. If $H_0$ is true and the model assumptions are satisfied, the statistic $F$ follows an $F$ distribution with parameters $\text{df}_{1}=k-1$ and $\text{df}_{2}=n-k$. The upper tail of the $F$-distribution is used to calculate the $p$-value.

### 5.5.2 Reading an ANOVA table from software

The calculations required to perform an ANOVA by hand are tedious and prone to human error. Instead, it is common to use statistical software to calculate the $F$-statistic and associated $p$-value. The results of an ANOVA can be summarized in a table similar to that of a regression summary, which will be discussed in [Chapters 6](06-simple-linear-regression.md) and [7](07-multiple-linear-regression.md).

[Figure 5.27](#^fig-5-27) shows an ANOVA summary to test whether the mean change in non-dominant arm strength varies by genotype. Many of these values should look familiar; in particular, the $F$-statistic and $p$-value can be retrieved from the last two columns.

|  | Df | Sum Sq | Mean Sq | F value | Pr($>$F) |
| --- | --: | --: | --: | --: | --: |
| famuss\$actn3.r577x | 2 | 7043 | 3522 | 3.231 | 0.0402 |
| Residuals | 592 | 645293 | 1090 |  |  |

**Figure 5.27:** ANOVA summary for testing whether the mean change in non-dominant arm strength varies by genotype at the `actn3.r577x` location on the ACTN3 gene. ^fig-5-27

### 5.5.3 Multiple comparisons and controlling Type I Error rate

Rejecting the null hypothesis in an ANOVA analysis only allows for a conclusion that there is evidence for a difference in group means. In order to identify the groups with different means, it is necessary to perform further testing. For example, in the `famuss` analysis, there are three comparisons to make: `CC` to `CT`, `CC` to `TT`, and `CT` to `TT`. While these comparisons can be made using two sample $t$-tests, it is important to control the Type I error rate. One of the simplest ways to reduce the overall probability of identifying a significant difference by chance in a multiple comparisons setting is to use the Bonferroni correction procedure.

In the Bonferroni correction procedure, the $p$-value from a two-sample $t$-test is compared to a modified significance level, $\alpha^\star$; $\alpha^\star = \alpha/K$, where $K$ is the total number of comparisons being considered. For $k$ groups, $K=\frac{k(k-1)}{2}$. When calculating the $t$-statistic, use the pooled estimate of standard deviation between groups (which equals $\sqrt{MSE}$); to calculate the $p$-value, use a $t$-distribution with $\text{df}_2$. It is typically more convenient to do these calculations using software.

> [!abstract] Bonferroni correction
> The **Bonferroni correction** suggests that a more stringent significance level is appropriate when conducting multiple tests:
>
> $$
> \begin{align*}
> \alpha^\star = \alpha / K
> \end{align*}
> $$
>
> where $K$ is the number of comparisons being considered. For $k$ groups, $K=\frac{k(k-1)}{2}$.

> [!example] Example 5.25
> **Question.** The ANOVA conducted on the `famuss` dataset showed strong evidence of differences in the mean strength change in the non-dominant arm between the three genotypes. Complete the three possible pairwise comparisons using the Bonferroni correction and report any differences.
>
> **Answer.**
>
> Use a modified significance level of $\alpha^\star = 0.05/3 = 0.0167$. The pooled estimate of the standard deviation is $\sqrt{MSE} = \sqrt{1090.02} = 33.02$.
>
> Genotype `CC` versus Genotype `CT`:
>
> $$
> t = \frac{\overline{x}_1 - \overline{x}_2}{s_{\text{pooled}}\sqrt{\frac{1}{n_1} + \frac{1}{n_2}}}
>  = \dfrac{48.89 - 53.25}{33.02 \sqrt{\frac{1}{173} + \frac{1}{261}}} = -1.35.
> $$
>
> This results in a $p$-value of 0.18 on $df =592$. This $p$-value is larger than $\alpha^\star = 0.0167$, so there is not evidence of a difference in the means of genotypes `CC` and `CT`.
>
> Genotype `CC` versus Genotype `TT`:
>
> $$
> t = \frac{\overline{x}_1 - \overline{x}_2}{s_{\text{pooled}}\sqrt{\frac{1}{n_1} + \frac{1}{n_2}}}
>  = \dfrac{48.89 - 58.08}{33.02 \sqrt{\frac{1}{173} + \frac{1}{161}}} = -2.54.
> $$
>
> This results in a $p$-value of 0.01 on $df =592$. This $p$-value is smaller than $\alpha^\star = 0.0167$, so there is evidence of a difference in the means of genotypes `CC` and `TT`.
>
> Genotype `CT` versus Genotype `TT`:
>
> $$
> t = \frac{\overline{x}_1 - \overline{x}_2}{s_{\text{pooled}}\sqrt{\frac{1}{n_1} + \frac{1}{n_2}}}
>  = \dfrac{53.25 - 58.08}{33.02 \sqrt{\frac{1}{261} + \frac{1}{161}}} = -1.46.
> $$
>
> This results in a $p$-value of 0.14 on $df =592$. This $p$-value is larger than $\alpha^\star = 0.0167$, so there is not evidence of a difference in the means of genotypes `CT` and `TT`.
>
> In summary, the mean percent strength change in the non-dominant arm for genotype `CT` individuals is not statistically distinguishable from those of genotype `CC` and `TT` individuals. However, there is evidence that mean percent strength change in the non-dominant arm differs between individuals of genotype `CC` and `TT` are different.

> [!tip]- Code: ANOVA with Bonferroni-corrected comparisons
>
> > [!example]+ Python
> > ```python
> > from itertools import combinations
> > from math import sqrt
> > import pandas as pd
> > from scipy.stats import f, t
> >
> > famuss = pd.read_csv("../data/famuss.csv")
> > groups = {name: g["ndrm.ch"] for name, g in famuss.groupby("actn3.r577x")}
> >
> > n, k = len(famuss), len(groups)
> > grand_mean = famuss["ndrm.ch"].mean()
> > msg = sum(len(g) * (g.mean() - grand_mean) ** 2 for g in groups.values()) / (k - 1)
> > mse = sum((len(g) - 1) * g.var() for g in groups.values()) / (n - k)
> > print(f"F = {msg / mse:.2f}, p = {f.sf(msg / mse, k - 1, n - k):.3f}")
> > # Shortcut for this step: scipy.stats.f_oneway(*groups.values())
> >
> > pairs = list(combinations(groups, 2))
> > for a, b in pairs:
> >     ga, gb = groups[a], groups[b]
> >     stat = (ga.mean() - gb.mean()) / sqrt(mse * (1 / len(ga) + 1 / len(gb)))
> >     p = 2 * t.sf(abs(stat), n - k)
> >     print(f"{a} vs {b}: adjusted p = {min(1, p * len(pairs)):.2f}")
> > ```
> >
> > Output:
> >
> > ```text
> > F = 3.23, p = 0.040
> > CC vs CT: adjusted p = 0.54
> > CC vs TT: adjusted p = 0.03
> > CT vs TT: adjusted p = 0.43
> > ```
>
> > [!example]- TypeScript
> > ```typescript
> > import jStat from "jstat";
> > import { mean, readCsv, sum, tTwoSided, variance } from "./lib.ts";
> >
> > const famuss = readCsv("famuss");
> > const all = famuss.map((r) => Number(r["ndrm.ch"]));
> > const groups = [...Map.groupBy(famuss, (r) => r["actn3.r577x"])]
> >   .map(([name, rows]) => ({ name, x: rows.map((r) => Number(r["ndrm.ch"])) }))
> >   .sort((a, b) => a.name.localeCompare(b.name));
> >
> > const [n, k, grandMean] = [all.length, groups.length, mean(all)];
> > const msg = sum(groups.map((g) => g.x.length * (mean(g.x) - grandMean) ** 2)) / (k - 1);
> > const mse = sum(groups.map((g) => (g.x.length - 1) * variance(g.x))) / (n - k);
> > const F = msg / mse;
> > console.log(`F = ${F.toFixed(2)}, p = ${(1 - jStat.centralF.cdf(F, k - 1, n - k)).toFixed(3)}`);
> >
> > const pairs = groups.flatMap((a, i) => groups.slice(i + 1).map((b) => [a, b] as const));
> > for (const [a, b] of pairs) {
> >   const se = Math.sqrt(mse * (1 / a.x.length + 1 / b.x.length));
> >   const p = tTwoSided((mean(a.x) - mean(b.x)) / se, n - k);
> >   console.log(`${a.name} vs ${b.name}: adjusted p = ${Math.min(1, p * pairs.length).toFixed(2)}`);
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > F = 3.23, p = 0.040
> > CC vs CT: adjusted p = 0.54
> > CC vs TT: adjusted p = 0.03
> > CT vs TT: adjusted p = 0.43
> > ```
>
> > [!example]- Rust
> > ```rust
> > use biostat::{mean, read_csv, t_two_sided, variance};
> > use statrs::distribution::{ContinuousCDF, FisherSnedecor};
> > use std::collections::BTreeMap;
> >
> > fn main() {
> >     let mut groups: BTreeMap<String, Vec<f64>> = BTreeMap::new();
> >     let mut all = Vec::new();
> >     for row in read_csv("famuss") {
> >         let change: f64 = row["ndrm.ch"].parse().unwrap();
> >         groups.entry(row["actn3.r577x"].clone()).or_default().push(change);
> >         all.push(change);
> >     }
> >     let (n, k, grand_mean) = (all.len() as f64, groups.len() as f64, mean(&all));
> >     let msg = groups.values()
> >         .map(|g| g.len() as f64 * (mean(g) - grand_mean).powi(2)).sum::<f64>() / (k - 1.0);
> >     let mse = groups.values()
> >         .map(|g| (g.len() - 1) as f64 * variance(g)).sum::<f64>() / (n - k);
> >     let f = msg / mse;
> >     println!("F = {f:.2}, p = {:.3}", FisherSnedecor::new(k - 1.0, n - k).unwrap().sf(f));
> >
> >     let list: Vec<_> = groups.iter().collect();
> >     let pairs = list.len() * (list.len() - 1) / 2;
> >     for (i, (a, ga)) in list.iter().enumerate() {
> >         for (b, gb) in &list[i + 1..] {
> >             let se = (mse * (1.0 / ga.len() as f64 + 1.0 / gb.len() as f64)).sqrt();
> >             let p = t_two_sided((mean(ga) - mean(gb)) / se, n - k);
> >             println!("{a} vs {b}: adjusted p = {:.2}", (p * pairs as f64).min(1.0));
> >         }
> >     }
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > F = 3.23, p = 0.040
> > CC vs CT: adjusted p = 0.54
> > CC vs TT: adjusted p = 0.03
> > CT vs TT: adjusted p = 0.43
> > ```
>
> File: `c05_anova`. [Setup and helper code](11-code-setup.md)

### 5.5.4 Reading the results of pairwise ${t}$-tests from software

Statistical software can be used to calculate the $p$-values associated with each possible pairwise comparison of the groups in ANOVA. The results of the pairwise tests are summarized in a table that shows the $p$-value for each two-group test.

[Figure 5.28](#^fig-5-28) shows the $p$-values from the three possible two-group $t$-tests comparing change in non-dominant arm strengths between individuals with genotypes `CC`, `CT`, and `TT`. For example, the table indicates that when comparing mean change in non-dominant arm strength between `TT` and `CC` individuals, the $p$-value is 0.01. This coheres with the calculations above, and these unadjusted $p$-values should be compared to $\alpha^\star = 0.0167$.

|  | CC | CT |
| --: | --: | --: |
| CT | 0.18 | - |
| TT | 0.01 | 0.14 |

**Figure 5.28:** Unadjusted $p$-values for pairwise comparisons testing whether the mean change in non-dominant arm strength varies by genotype at the `actn3.r577x` location on ACTN3 gene. ^fig-5-28

The use of statistical software makes it easier to apply corrections for multiple testing, such that it is not necessary to explicitly calculate the value of $\alpha^\star$. [Figure 5.29](#^fig-5-29) shows the Bonferroni-adjusted $p$-values from the three possible tests. When statistical software applies the Bonferroni correction, the unadjusted $p$-value is multiplied by $K$, the number of comparisons, allowing for the values to be directly compared to $\alpha$, not $\alpha^\star$. Comparing an unadjusted $p$-value to $\alpha/K$ is equivalent to comparing the quantity $(K \times p\text{-value})$ to $\alpha$.

|  | CC | CT |
| --: | --: | --: |
| CT | 0.54 | - |
| TT | 0.03 | 0.43 |

**Figure 5.29:** Bonferroni-adjusted $p$-values for pairwise comparisons testing whether the mean change in non-dominant arm strength varies by genotype at the `actn3.r577x` location on ACTN3 gene. ^fig-5-29

## 5.6 Notes

The material in this chapter is particularly important. For many applications, $t$-tests and Analysis of Variance (ANOVA) are an essential part of the core of statistics in medicine and the life sciences. The comparison of two or more groups is often the primary aim of experiments both in the laboratory and in studies with human subjects. More generally, the approaches to interpreting and drawing conclusions from testing demonstrated in this chapter are used throughout the rest of the text and, indeed, in much of statistics.

While it is important to master the details of the techniques of testing for differences in two or more groups, it is even more critical to not lose sight of the fundamental principles behind the tests. A statistically significant difference in group means does not necessarily imply that group membership is the reason for the observed association. A significant association does not necessarily imply causation, even if it is highly significant; confounding variables may be involved. In most cases, causation can only be inferred in controlled experiments when interventions have been assigned randomly. It is also essential to carefully consider the context of a problem. For instance, students often find the distinction between paired and independent group comparisons confusing; understanding the problem context is the only reliable way to choose the correct approach.

It is generally prudent to use the form of the $t$-test that does not assume equal standard deviations, but the power calculations described in [Section 5.4](#5.4%20Power%20calculations%20for%20a%20difference%20of%20means) assume models with equal standard deviations. The formulas are simpler when standard deviations are equal, and software is more widely available for that case. The differences in sample sizes are usually minor and less important than assumptions about target differences or the values of the standard deviations. If the standard deviations are expected to be very different, then more specialized software for computing sample size and power should be used. The analysis done after the study has been completed should then use the $t$-test for unequal standard deviations.

Tests for significant differences are sometimes overused in science, with not enough attention paid to estimates and confidence intervals. Confidence intervals for the difference of two population means show a range of underlying differences in means that are consistent with the data, and often lead to insights not possible from only the test statistic and $p$-value. Wide confidence intervals may show that a non-significant test is the result of high variability in the test statistic, perhaps caused by a sample size that was too small. Conversely, a highly significant $p$-value may be the result of such a large sample size that the observed differences are not scientifically meaningful; that may be evident from confidence intervals with very narrow width.

Finally, the formula used to approximate degrees of freedom $\nu$ for the independent two-group $t$-test that does not assume equal variance is

$$
\nu = \dfrac{\left[(s_1^2/n_1) + (s_2^2/n_2)\right]^2}{\left[(s_1^2/n_1)^2/(n_1 - 1) + (s_2^2/n_2)^2/(n_2 - 1)\right]},
$$

where $n_1, s_1$ are the sample size and standard deviation for the first sample, and $n_2, s_2$ are the corresponding values for the second sample. Since $\nu$ is routinely provided in the output from statistical software, there is rarely any need to calculate it by hand. The approximate formula $\text{df} = \min(n_1 - 1, n_2 - 1)$ always produces a smaller value for degrees of freedom and hence a larger $p$-value.

The labs for this chapter are structured around particularly important problems in practice: comparing two groups, such as a treatment and control group (Lab 1); assessing before starting a study whether a sample size is large enough to make it likely that important differences will be detected (Lab 2); comparing more than two groups using analysis of variance (Lab 3); controlling error rates when looking at many comparisons in a dataset (Lab 4); and thinking about hypothesis testing in the larger context of reproducibility (Lab 5). The first four labs provide guidance on how to conduct and interpret specific types of analyses. Students may find the last lab particularly useful in understanding the distinction between a $p$-value and other probabilities relevant in an inferential setting, such as power.

## 5.7 Exercises

### 5.7.1 Single-sample inference with the ${t}$-distribution

#### 5.1 Identify the critical $\boldsymbol{t}$

An independent random sample is selected from an approximately normal population with unknown standard deviation. Find the degrees of freedom and the critical $t$-value (t$^\star$) for the given sample size and confidence level.

- (a) $n = 6$, CL = 90%
- (b) $n = 21$, CL = 98%
- (c) $n = 29$, CL = 95%
- (d) $n = 12$, CL = 99%

[Solution](09-exercise-solutions.md#Solution%205.1)

#### 5.2 Find the p-value, Part I

An independent random sample is selected from an approximately normal population with an unknown standard deviation. Find the p-value for the given sets of alternative hypothesis and test statistic, and determine if the null hypothesis would be rejected at $\alpha = 0.05$.

- (a) $H_A: \mu > \mu_0$, $n = 11$, $T = 1.91$
- (b) $H_A: \mu < \mu_0$, $n = 17$, $T = -3.45$
- (c) $H_A: \mu \ne \mu_0$, $n = 7$, $T = 0.83$
- (d) $H_A: \mu > \mu_0$, $n = 28$, $T = 2.13$

#### 5.3 Cutoff values

The following are cutoff values for the upper 5% of a $t$-distribution with either degrees of freedom 10, 50, or 100: 2.23, 1.98, and 2.01. Identify which value belongs to which distribution and explain your reasoning.

[Solution](09-exercise-solutions.md#Solution%205.3)

#### 5.4 Find the p-value, Part II

An independent random sample is selected from an approximately normal population with an unknown standard deviation. Find the p-value for the given sets of alternative hypothesis and test statistic, and determine if the null hypothesis would be rejected at $\alpha = 0.01$.

- (a) $H_A: \mu > 0.5$, $n = 26$, $T = 2.485$
- (b) $H_A: \mu < 3$, $n = 18$, $T = 0.5$

#### 5.5 Working backwards, Part I

A 95% confidence interval for a population mean, $\mu$, is given as (18.985, 21.015). This confidence interval is based on a simple random sample of 36 observations. Calculate the sample mean and standard deviation. Assume that all conditions necessary for inference are satisfied. Use the $t$-distribution in any calculations.

[Solution](09-exercise-solutions.md#Solution%205.5)

#### 5.6 Working backwards, Part II

A 90% confidence interval for a population mean is (65, 77). The population distribution is approximately normal and the population standard deviation is unknown. This confidence interval is based on a simple random sample of 25 observations. Calculate the sample mean, the margin of error, and the sample standard deviation.

#### 5.7 Sleep habits of New Yorkers

New York is known as "the city that never sleeps". A random sample of 25 New Yorkers were asked how much sleep they get per night. Statistical summaries of these data are shown below. Do these data provide strong evidence that New Yorkers sleep less than 8 hours a night on average?

| n | $\bar{x}$ | s | min | max |
| --: | --: | --: | --: | --: |
| 25 | 7.73 | 0.77 | 6.17 | 9.78 |

- (a) Write the hypotheses in symbols and in words.
- (b) Check conditions, then calculate the test statistic, $T$, and the associated degrees of freedom.
- (c) Find and interpret the p-value in this context. Drawing a picture may be helpful.
- (d) What is the conclusion of the hypothesis test?
- (e) If you were to construct a 90% confidence interval that corresponded to this hypothesis test, would you expect 8 hours to be in the interval?

[Solution](09-exercise-solutions.md#Solution%205.7)

#### 5.8 Heights of adults

Researchers studying anthropometry collected body girth measurements and skeletal diameter measurements, as well as age, weight, height and gender, for 507 physically active individuals. The histogram below shows the sample distribution of heights in centimeters. [^17]  
![|643](images/adult-heights-hist-2.webp)

| Min | 147.2 |
| --- | --: |
| Q1 | 163.8 |
| Median | 170.3 |
| Mean | 171.1 |
| SD | 9.4 |
| Q3 | 177.8 |
| Max | 198.1 |

- (a) What is the point estimate for the average height of active individuals? What about the median?
- (b) What is the point estimate for the standard deviation of the heights of active individuals? What about the IQR?
- (c) Is a person who is 1m 80cm (180 cm) tall considered unusually tall? And is a person who is 1m 55cm (155cm) considered unusually short? Explain your reasoning.
- (d) The researchers take another random sample of physically active individuals. Would you expect the mean and the standard deviation of this new sample to be the ones given above? Explain your reasoning.
- (e) The sample means obtained are point estimates for the mean height of all active individuals, if the sample of individuals is equivalent to a simple random sample. What measure do we use to quantify the variability of such an estimate? Compute this quantity using the data from the original sample under the condition that the data are a simple random sample.

#### 5.9 Find the mean

You are given the following hypotheses:

$$
\begin{align*}
H_0&: \mu = 60 \\
H_A&: \mu < 60
\end{align*}
$$

We know that the sample standard deviation is 8 and the sample size is 20. For what sample mean would the p-value be equal to 0.05? Assume that all conditions necessary for inference are satisfied.

[Solution](09-exercise-solutions.md#Solution%205.9)

#### 5.10 $\boldsymbol{t}^\star$ vs. $\boldsymbol{z}^\star$

For a given confidence level, $t^{\star}_{df}$ is larger than $z^{\star}$. Explain how $t^{*}_{df}$ being slightly larger than $z^{*}$ affects the width of the confidence interval.

#### 5.11 Play the piano

Georgianna claims that in a small city renowned for its music school, the average child takes less than 5 years of piano lessons. We have a random sample of 20 children from the city, with a mean of 4.6 years of piano lessons and a standard deviation of 2.2 years.

- (a) Evaluate Georgianna’s claim using a hypothesis test.
- (b) Construct a 95% confidence interval for the number of years students in this city take piano lessons, and interpret it in context of the data.
- (c) Do your results from the hypothesis test and the confidence interval agree? Explain your reasoning.

[Solution](09-exercise-solutions.md#Solution%205.11)

#### 5.12 Auto exhaust and lead exposure

Researchers interested in lead exposure due to car exhaust sampled the blood of 52 police officers subjected to constant inhalation of automobile exhaust fumes while working traffic enforcement in a primarily urban environment. The blood samples of these officers had an average lead concentration of 124.32 $\mu$g/l and a SD of 37.74 $\mu$g/l; a previous study of individuals from a nearby suburb, with no history of exposure, found an average blood level concentration of 35 $\mu$g/l.[^18]

- (a) Write down the hypotheses that would be appropriate for testing if the police officers appear to have been exposed to a higher concentration of lead.
- (b) Explicitly state and check all conditions necessary for inference on these data.
- (c) Test the hypothesis that the downtown police officers have a higher lead exposure than the group in the previous study. Interpret your results in context.
- (d) Based on your preceding result, without performing a calculation, would a 99% confidence interval for the average blood concentration level of police officers contain 35 $\mu$g/l?
- (e) Based on your preceding result, without performing a calculation, would a 99% confidence interval for this difference contain 0? Explain why or why not.

#### 5.13 Car insurance savings

A market researcher wants to evaluate car insurance savings at a competing company. Based on past studies he is assuming that the standard deviation of savings is \$100. He wants to collect data such that he can get a margin of error of no more than \$10 at a 95% confidence level. How large of a sample should he collect?

[Solution](09-exercise-solutions.md#Solution%205.13)

### 5.7.2 Two-sample test for paired data

#### 5.14 Air quality

Air quality measurements were collected in a random sample of 25 country capitals in 2013, and then again in the same cities in 2014. We would like to use these data to compare average air quality between the two years. Should we use a paired or non-paired test? Explain your reasoning.

#### 5.15 Paired or not, Part I

In each of the following scenarios, determine if the data are paired.

- (a) Compare pre- (beginning of semester) and post-test (end of semester) scores of students.
- (b) Assess gender-related salary gap by comparing salaries of randomly sampled men and women.
- (c) Compare artery thicknesses at the beginning of a study and after 2 years of taking Vitamin E for the same group of patients.
- (d) Assess effectiveness of a diet regimen by comparing the before and after weights of subjects.

[Solution](09-exercise-solutions.md#Solution%205.15)

#### 5.16 Paired or not, Part II

In each of the following scenarios, determine if the data are paired.

- (a) We would like to know if Intel’s stock and Southwest Airlines’ stock have similar rates of return. To find out, we take a random sample of 50 days, and record Intel’s and Southwest’s stock on those same days.
- (b) We randomly sample 50 items from Target stores and note the price for each. Then we visit Walmart and collect the price for each of those same 50 items.
- (c) A school board would like to determine whether there is a difference in average SAT scores for students at one high school versus another high school in the district. To check, they take a simple random sample of 100 students from each high school.

#### 5.17 Global warming, Part I

Let’s consider a limited set of climate data, examining temperature differences in 1948 vs 2018. We sampled 197 locations from the National Oceanic and Atmospheric Administration’s (NOAA) historical data, where the data was available for both years of interest. We want to know: were there more days with temperatures exceeding 90°F in 2018 or in 1948?[^19] The difference in number of days exceeding 90°F (number of days in 2018 - number of days in 1948) was calculated for each of the 197 locations. The average of these differences was 2.9 days with a standard deviation of 17.2 days. We are interested in determining whether these data provide strong evidence that there were more days in 2018 that exceeded 90°F from NOAA’s weather stations.

- (a) Is there a relationship between the observations collected in 1948 and 2018? Or are the observations in the two groups independent? Explain.
- (b) Write hypotheses for this research in symbols and in words.
- (c) Check the conditions required to complete this test. A histogram of the differences is given to the right.
- (d) Calculate the test statistic and find the p-value.
- (e) Use $\alpha = 0.05$ to evaluate the test, and interpret your conclusion in context.
- (f) What type of error might we have made? Explain in context what the error means.
- (g) Based on the results of this hypothesis test, would you expect a confidence interval for the average difference between the number of days exceeding 90°F from 1948 and 2018 to include 0? Explain your reasoning.

![|700](images/global-warming-v2-1-diffs.webp)

[Solution](09-exercise-solutions.md#Solution%205.17)

#### 5.18 High School and Beyond, Part I

The National Center of Education Statistics conducted a survey of high school seniors, collecting test data on reading, writing, and several other subjects. Here we examine a simple random sample of 200 students from this survey. Side-by-side box plots of reading and writing scores as well as a histogram of the differences in scores are shown below.

![|291](images/hs-beyond-read-write-box.webp) ![|386](images/hs-beyond-diff-hist.webp)

- (a) Is there a clear difference in the average reading and writing scores?
- (b) Are the reading and writing scores of each student independent of each other?
- (c) The average observed difference in scores is $\bar{x}_{read-write} = -0.545$, and the standard deviation of the differences is 8.887 points. Do these data provide convincing evidence of a difference between the average scores on the two exams? Conduct a hypothesis test; interpret your conclusions in context.
- (d) Based on the results of this hypothesis test, would you expect a confidence interval for the average difference between the reading and writing scores to include 0? Explain your reasoning.

#### 5.19 Global warming, Part II

We considered the change in the number of days exceeding 90°F from 1948 and 2018 at 197 randomly sampled locations from the NOAA database in [Exercise 5.17](#5.17%20Global%20warming,%20Part%20I). The mean and standard deviation of the reported differences are 2.9 days and 17.2 days.

- (a) Calculate a 90% confidence interval for the average difference between number of days exceeding 90°F between 1948 and 2018. We’ve already checked the conditions for you.
- (b) Interpret the interval in context.
- (c) Does the confidence interval provide convincing evidence that there were more days exceeding 90°F in 2018 than in 1948 at NOAA stations? Explain.

[Solution](09-exercise-solutions.md#Solution%205.19)

#### 5.20 High school and beyond, Part II

We considered the differences between the reading and writing scores of a random sample of 200 students who took the High School and Beyond Survey in [Exercise 5.18](#5.18%20High%20School%20and%20Beyond,%20Part%20I). The mean and standard deviation of the differences are $\bar{x}_{read-write} = -0.545$ and 8.887 points.

- (a) Calculate a 95% confidence interval for the average difference between the reading and writing scores of all students.
- (b) Interpret this interval in context.
- (c) Does the confidence interval provide convincing evidence that there is a real difference in the average scores? Explain.

#### 5.21 Gifted children

Researchers collected a simple random sample of 36 children who had been identified as gifted in a large city. The following histograms show the distributions of the IQ scores of mothers and fathers of these children. Also provided are some sample statistics.[^20]

![|710](images/gifted-children-iq-hist.webp)

|  | Mother | Father | Diff. |
| --: | :-: | :-: | :-: |
| Mean | 118.2 | 114.8 | 3.4 |
| SD | 6.5 | 3.5 | 7.5 |
| n | 36 | 36 | 36 |

- (a) Are the IQs of mothers and the IQs of fathers in this data set related? Explain.
- (b) Conduct a hypothesis test to evaluate if the scores are equal on average. Make sure to clearly state your hypotheses, check the relevant conditions, and state your conclusion in the context of the data.

[Solution](09-exercise-solutions.md#Solution%205.21)

#### 5.22 DDT exposure

Suppose that you are interested in determining whether exposure to the organochloride DDT, which has been used extensively as an insecticide for many years, is associated with breast cancer in women. As part of a study that investigated this issue, blood was drawn from a sample of women diagnosed with breast cancer over a six-year period and a sample of healthy control subjects matched to the cancer patients on age, menopausal status, and date of blood donation. Each woman’s blood level of DDE (an important byproduct of DDT in the human body) was measured, and the difference in levels for each patient and her matched control calculated. A sample of 171 such differences has mean $\overline{d} = 2.7$ ng/mL and standard deviation $s_{d} = 15.9$ ng/mL. Differences were calculated as $DDE_{cancer} - DDE_{control}$.

- (a) Test the null hypothesis that the mean blood levels of DDE are identical for women with breast cancer and for healthy control subjects. What do you conclude?
- (b) Would you expect a 95% confidence interval for the true difference in population mean DDE levels to contain the value 0?

#### 5.23 Blue-green eggshells

It is hypothesized that the blue-green color of the eggshells of many avian species represents an informational signal as to the health of the female that laid the eggs. To investigate this hypothesis, researchers conducted a study in which birds assigned to the treatment group were provided with supplementary food before and during laying; they predict that if eggshell coloration is related to female health at laying, females given supplementary food will lay more intensely blue-green eggs than control females. Nests were paired according to when nest construction began, and the study examined 16 nest pairs.

- (a) The blue-green chroma (BGC) of eggs was measured on the day of laying; BGC refers to the proportion of total reflectance that is in the blue-green region of the spectrum, with a higher value representing a deeper blue-green color. In the food supplemented group, BGC chroma had $\overline{x} = 0.594$ and $s = 0.010$; in the control group, BGC chroma had $\overline{x} = 0.586$ and $s = 0.009$. A paired $t$-test resulted in $t = 2.28$ and $p = 0.038$. Interpret the results in the context of the data.
- (b) In general, healthier birds are also known to lay heavier eggs. Egg mass was also measured for both groups. In the food supplemented group, egg mass had $\overline{x} = 1.70$ grams and $s = 0.11$ grams; in the control group, egg mass had $\overline{x} = 0.586$ grams and $s = 0.009$ grams. The test statistic from a paired $t$-test was 2.64 with $p$-value 0.019. Compute and interpret a 95% confidence interval for $\delta$, the population mean difference in egg mass between the groups.

[Solution](09-exercise-solutions.md#Solution%205.23)

### 5.7.3 Two-sample test for independent data

#### 5.24 Diamond prices, Part I

A diamond’s price is determined by various measures of quality, including carat weight. The price of diamonds increases as carat weight increases. While the difference between the size of a 0.99 carat diamond and a 1 carat diamond is undetectable to the human eye, the price difference can be substantial.[^21]

|  | 0.99 carats | 1 carat |
| --- | :-: | :-: |
| Mean | \$ 44.51 | \$ 56.81 |
| SD | \$ 13.32 | \$ 16.13 |
| n | 23 | 23 |

![|503](images/diamonds-box.webp)

- (a) Use the data to assess whether there is a difference between the average standardized prices of 0.99 and 1 carat diamonds.
- (b) Construct a 95% confidence interval for the average difference between the standardized prices of 0.99 and 1 carat diamonds.

#### 5.25 Friday the 13$^{\text{th}}$, Part I

In the early 1990’s, researchers in the UK collected data on traffic flow, number of shoppers, and traffic accident related emergency room admissions on Friday the 13$^{\text{th}}$ and the previous Friday, Friday the 6$^{\text{th}}$. The histograms below show the distribution of number of cars passing by a specific intersection on Friday the 6$^{\text{th}}$ and Friday the 13$^{\text{th}}$ for many such date pairs. Also given are some sample statistics, where the difference is the number of cars on the 6$^{\text{th}}$ minus the number of cars on the 13$^{\text{th}}$.[^22]

![|697](images/friday-13th-traffic-hist.webp)  
$\:$

|  | 6$^{\text{th}}$ | 13$^{\text{th}}$ | Diff. |
| --- | :-: | :-: | :-: |
| $\bar{x}$ | 128,385 | 126,550 | 1,835 |
| $s$ | 7,259 | 7,664 | 1,176 |
| $n$ | 10 | 10 | 10 |

- (a) Are there any underlying structures in these data that should be considered in an analysis? Explain.
- (b) What are the hypotheses for evaluating whether the number of people out on Friday the 6$^{\text{th}}$ is different than the number out on Friday the 13$^{\text{th}}$?
- (c) Check conditions to carry out the hypothesis test from part (b).
- (d) Calculate the test statistic and the p-value.
- (e) What is the conclusion of the hypothesis test?
- (f) Interpret the p-value in this context.
- (g) What type of error might have been made in the conclusion of your test? Explain.

[Solution](09-exercise-solutions.md#Solution%205.25)

#### 5.26 Egg volume

In a study examining 131 collared flycatcher eggs, researchers measured various characteristics in order to study their relationship to egg size (assayed as egg volume, in $mm^3$). These characteristics included nestling sex and survival. A single pair of collared flycatchers generally lays around 6 eggs per breeding season; laying order of the eggs was also recorded.

- (a) Is there evidence at the $\alpha = 0.10$ significance level to suggest that egg size differs between male and female chicks? If so, do heavier eggs tend to contain males or females? For male chicks, $\overline{x} = 1619.95$, $s = 127.54$, and $n = 80$. For female chicks, $\overline{x} = 1584.20$, $s = 102.51$, and $n = 48$. Sex was only recorded for eggs that hatched.
- (b) Construct a 95% confidence interval for the difference in egg size between chicks that successfully fledged (developed capacity to fly) and chicks that died in the nest. From the interval, is there evidence of a size difference in eggs between these two groups? For chicks that fledged, $\overline{x} = 1605.87$, $s = 126.32$, and $n = 89$. For chicks that died in the nest, $\overline{x} = 1606.91$, $s = 103.46$, $n = 42$.
- (c) Are eggs that are laid first a significantly different size compared to eggs that are laid sixth? For eggs laid first, $\overline{x} = 1581.98$, $s = 155.95$, and $n = 22$. For eggs laid sixth, $\overline{x} = 1659.62$, $s = 124.59$, and $n = 20$.

#### 5.27 Friday the 13$^{\text{th}}$, Part II

The Friday the $13^{th}$ study reported in [Exercise 5.25](#5.25%20Friday%20the%2013%24%20%7B%20text%7Bth%7D%7D%24,%20Part%20I) also provides data on traffic accident related emergency room admissions. The distributions of these counts from Friday the 6$^{\text{th}}$ and Friday the 13$^{\text{th}}$ are shown below for six such paired dates along with summary statistics. You may assume that conditions for inference are met.

![|617](images/friday-13th-accident-hist.webp)  
$\:$

|  | 6$^{\text{th}}$ | 13$^{\text{th}}$ | diff |
| --- | :-: | :-: | :-: |
| Mean | 7.5 | 10.83 | -3.33 |
| SD | 3.33 | 3.6 | 3.01 |
| n | 6 | 6 | 6 |

- (a) Conduct a hypothesis test to evaluate if there is a difference between the average numbers of traffic accident related emergency room admissions between Friday the 6$^{\text{th}}$ and Friday the 13$^{\text{th}}$.
- (b) Calculate a 95% confidence interval for the difference between the average numbers of traffic accident related emergency room admissions between Friday the 6$^{\text{th}}$ and Friday the 13$^{\text{th}}$.
- (c) The conclusion of the original study states, “Friday 13th is unlucky for some. The risk of hospital admission as a result of a transport accident may be increased by as much as 52%. Staying at home is recommended.” Do you agree with this statement? Explain your reasoning.

[Solution](09-exercise-solutions.md#Solution%205.27)

#### 5.28 Avian influenza, Part I

In recent years, widespread outbreaks of avian influenza have posed a global threat to both poultry production and human health. One strategy being explored by researchers involves developing chickens that are genetically resistant to infection. In 2011, a team of investigators reported in *Science* that they had successfully generated transgenic chickens that are resistant to the virus. As a part of assessing whether the genetic modification might be hazardous to the health of the chicks, hatch weights between transgenic chicks and non-transgenic chicks were collected. Does the following data suggest that there is a difference in hatch weights between transgenic and non-transgenic chickens?

|  | transgenic chicks (g) | non-transgenic chicks (g) |
| --- | :-: | :-: |
| $\bar{x}$ | 45.14 | 44.99 |
| $s$ | 3.32 | 4.57 |
| $n$ | 54 | 54 |

#### 5.29 Chicken diet and weight, Part I

Chicken farming is a multi-billion dollar industry, and any methods that increase the growth rate of young chicks can reduce consumer costs while increasing company profits, possibly by millions of dollars. An experiment was conducted to measure and compare the effectiveness of various feed supplements on the growth rate of chickens. Newly hatched chicks were randomly allocated into six groups, and each group was given a different feed supplement. Below are some summary statistics from this data set along with box plots showing the distribution of weights by feed type. [^23]

![|666](images/chick-wts-box.webp)

|  | Mean | SD | n |
| --- | :-: | :-: | :-: |
| casein | 323.58 | 64.43 | 12 |
| horsebean | 160.20 | 38.63 | 10 |
| linseed | 218.75 | 52.24 | 12 |
| meatmeal | 276.91 | 64.90 | 11 |
| soybean | 246.43 | 54.13 | 14 |
| sunflower | 328.92 | 48.84 | 12 |

- (a) Describe the distributions of weights of chickens that were fed linseed and horsebean.
- (b) Do these data provide strong evidence that the average weights of chickens that were fed linseed and horsebean are different? Use a 5% significance level.
- (c) What type of error might we have committed? Explain.
- (d) Would your conclusion change if we used $\alpha = 0.01$?

[Solution](09-exercise-solutions.md#Solution%205.29)

#### 5.30 Fuel efficiency of manual and automatic cars, Part I

Each year the US Environmental Protection Agency (EPA) releases fuel economy data on cars manufactured in that year. Below are summary statistics on fuel efficiency (in miles/gallon) from random samples of cars with manual and automatic transmissions manufactured in 2012. Do these data provide strong evidence of a difference between the average fuel efficiency of cars with manual and automatic transmissions in terms of their average city mileage? Assume that conditions for inference are satisfied. [^24]

|  | City MPG |  |
| --- | :-: | :-: |
|  | Automatic | Manual |
| Mean | 16.12 | 19.85 |
| SD | 3.58 | 4.51 |
| n | 26 | 26 |

![|425](images/fuel-eff-city-box.webp)

#### 5.31 Chicken diet and weight, Part II

Casein is a common weight gain supplement for humans. Does it have an effect on chickens? Using data provided in [Exercise 5.29](#5.29%20Chicken%20diet%20and%20weight,%20Part%20I), test the hypothesis that the average weight of chickens that were fed casein is different than the average weight of chickens that were fed soybean. If your hypothesis test yields a statistically significant result, discuss whether or not the higher average weight of chickens can be attributed to the casein diet. Assume that conditions for inference are satisfied.

[Solution](09-exercise-solutions.md#Solution%205.31)

#### 5.32 Fuel efficiency of manual and automatic cars, Part II

The table provides summary statistics on highway fuel economy of cars manufactured in 2012 (from [Exercise 5.30](#5.30%20Fuel%20efficiency%20of%20manual%20and%20automatic%20cars,%20Part%20I)). Use these statistics to calculate a 98% confidence interval for the difference between average highway mileage of manual and automatic cars, and interpret this interval in the context of the data.[^25]

|  | Hwy MPG |  |
| --- | :-: | :-: |
|  | Automatic | Manual |
| Mean | 22.92 | 27.88 |
| SD | 5.29 | 5.01 |
| n | 26 | 26 |

![|455](images/fuel-eff-hway-box.webp)

#### 5.33 Gaming and distracted eating

A group of researchers are interested in the possible effects of distracting stimuli during eating, such as an increase or decrease in the amount of food consumption. To test this hypothesis, they monitored food intake for a group of 44 patients who were randomized into two equal groups. The treatment group ate lunch while playing solitaire, and the control group ate lunch without any added distractions. Patients in the treatment group ate 52.1 grams of biscuits, with a standard deviation of 45.1 grams, and patients in the control group ate 27.1 grams of biscuits, with a standard deviation of 26.4 grams. Do these data provide convincing evidence that the average food intake (measured in amount of biscuits consumed) is different for the patients in the treatment group? Assume that conditions for inference are satisfied.[^26]

[Solution](09-exercise-solutions.md#Solution%205.33)

#### 5.34 Placebos without deception

While placebo treatment can influence subjective symptoms, it is typically believed that patient response to placebo requires concealment or deception; in other words, a patient must believe that they are receiving an effective treatment in order to experience the benefits of being treated with an inert substance. Researchers recruited patients suffering from irritable bowel syndrome (IBS) to test whether placebo responses are neutralized by awareness that the treatment is a placebo.

Patients were randomly assigned to either the treatment arm or control arm. Those in the treatment arm were given placebo pills, which were described as "something like sugar pills, which have been shown in rigorous clinical testing to produce significant mind-body self-healing processes". Those in the control arm did not receive treatment. At the end of the study, all participants answered a questionnaire called the IBS Global Improvement Scale (IBS-GIS) which measures whether IBS symptoms have improved; higher scores are indicative of more improvement.

At the end of the study, the 37 participants in the open placebo group had IBS-GIS scores with $\overline{x} = 5.0$ and $s = 1.5$, while the 43 participants in the no treatment group had IBS-GIS scores with $\overline{x} = 3.9$ and $s = 1.3$.

Based on an analysis of the data, summarize whether the study demonstrates evidence that placebos administered without deception may be an effective treatment for IBS.

#### 5.35 Prison isolation experiment, Part I

Subjects from Central Prison in Raleigh, NC, volunteered for an experiment involving an “isolation” experience. The goal of the experiment was to find a treatment that reduces subjects’ psychopathic deviant T scores. This score measures a person’s need for control or their rebellion against control, and it is part of a commonly used mental health test called the Minnesota Multiphasic Personality Inventory (MMPI) test. The experiment had three treatment groups:

1. Four hours of sensory restriction plus a 15 minute “therapeutic" tape advising that professional help is available.
2. Four hours of sensory restriction plus a 15 minute “emotionally neutral” tape on training hunting dogs.
3. Four hours of sensory restriction but no taped message.

Forty-two subjects were randomly assigned to these treatment groups, and an MMPI test was administered before and after the treatment. Distributions of the differences between pre and post treatment scores (pre - post) are shown below, along with some sample statistics. Use this information to independently test the effectiveness of each treatment. Make sure to clearly state your hypotheses, check conditions, and interpret results in the context of the data.[^27]

![|697](images/prison-isolation-hist.webp)  
$\:$

|  | Tr 1 | Tr 2 | Tr 3 |
| --- | --: | --: | --: |
| Mean | 6.21 | 2.86 | -3.21 |
| SD | 12.3 | 7.94 | 8.57 |
| n | 14 | 14 | 14 |

[Solution](09-exercise-solutions.md#Solution%205.35)

### 5.7.4 Power calculations for a difference of means

#### 5.36 Email outreach efforts

A medical research group is recruiting people to complete short surveys about their medical history. For example, one survey asks for information on a person’s family history in regards to cancer. Another survey asks about what topics were discussed during the person’s last visit to a hospital. So far, as people sign up, they complete an average of just 4 surveys, and the standard deviation of the number of surveys is about 2.2. The research group wants to try a new interface that they think will encourage new enrollees to complete more surveys, where they will randomize each enrollee to either get the new interface or the current interface. How many new enrollees do they need for each interface to detect an effect size of 0.5 surveys per enrollee, if the desired power level is 80%?

#### 5.37 Increasing corn yield

A large farm wants to try out a new type of fertilizer to evaluate whether it will improve the farm’s corn production. The land is broken into plots that produce an average of 1,215 pounds of corn with a standard deviation of 94 pounds per plot. The owner is interested in detecting any average difference of at least 40 pounds per plot. How many plots of land would be needed for the experiment if the desired power level is 90%? Assume each plot of land gets treated with either the current fertilizer or the new fertilizer.

[Solution](09-exercise-solutions.md#Solution%205.37)

### 5.7.5 Comparing means with ANOVA

#### 5.38 Fill in the blank

When doing an ANOVA, you observe large differences in means between groups. Within the ANOVA framework, this would most likely be interpreted as evidence strongly favoring the   hypothesis.

#### 5.39 Chicken diet and weight, Part III

In [Exercises 5.29](#5.29%20Chicken%20diet%20and%20weight,%20Part%20I) and [5.31](#5.31%20Chicken%20diet%20and%20weight,%20Part%20II) we compared the effects of two types of feed at a time. A better analysis would first consider all feed types at once: casein, horsebean, linseed, meat meal, soybean, and sunflower. The ANOVA output below can be used to test for differences between the average weights of chicks on different diets.

|  | Df | Sum Sq | Mean Sq | F value | Pr($>$F) |
| --- | --: | --: | --: | --: | --: |
| feed | 5 | 231,129.16 | 46,225.83 | 15.36 | 0.0000 |
| Residuals | 65 | 195,556.02 | 3,008.55 |  |  |

Conduct a hypothesis test to determine if these data provide convincing evidence that the average weight of chicks varies across some (or all) groups. Make sure to check relevant conditions. Figures and summary statistics are shown below.

![|585](images/chick-wts-box-2.webp)

|  | Mean | SD | n |
| --- | :-: | :-: | :-: |
| casein | 323.58 | 64.43 | 12 |
| horsebean | 160.20 | 38.63 | 10 |
| linseed | 218.75 | 52.24 | 12 |
| meatmeal | 276.91 | 64.90 | 11 |
| soybean | 246.43 | 54.13 | 14 |
| sunflower | 328.92 | 48.84 | 12 |

[Solution](09-exercise-solutions.md#Solution%205.39)

#### 5.40 Teaching descriptive statistics

A study compared five different methods for teaching descriptive statistics. The five methods were traditional lecture and discussion, programmed textbook instruction, programmed text with lectures, computer instruction, and computer instruction with lectures. 45 students were randomly assigned, 9 to each method. After completing the course, students took a 1-hour exam.

- (a) What are the hypotheses for evaluating if the average test scores are different for the different teaching methods?
- (b) What are the degrees of freedom associated with the $F$-test for evaluating these hypotheses?
- (c) Suppose the p-value for this test is 0.0168. What is the conclusion?

#### 5.41 Coffee, depression, and physical activity

Caffeine is the world’s most widely used stimulant, with approximately 80% consumed in the form of coffee. Participants in a study investigating the relationship between coffee consumption and exercise were asked to report the number of hours they spent per week on moderate (e.g., brisk walking) and vigorous (e.g., strenuous sports and jogging) exercise. Based on these data the researchers estimated the total hours of metabolic equivalent tasks (MET) per week, a value always greater than 0. The table below gives summary statistics of MET for women in this study based on the amount of coffee consumed.[^28]

**Caffeinated coffee consumption**

|  | $\le$ 1 cup/week | 2-6 cups/week | 1 cup/day | 2-3 cups/day | $\ge$ 4 cups/day | Total |
| --- | --: | --: | --: | --: | --: | --: |
| Mean | 18.7 | 19.6 | 19.3 | 18.9 | 17.5 |  |
| SD | 21.1 | 25.5 | 22.5 | 22.0 | 22.0 |  |
| n | 12,215 | 6,617 | 17,234 | 12,290 | 2,383 | 50,739 |

- (a) Write the hypotheses for evaluating if the average physical activity level varies among the different levels of coffee consumption.
- (b) Check conditions and describe any assumptions you must make to proceed with the test.
- (c) Below is part of the output associated with this test. Fill in the empty cells.

  |  | Df | Sum Sq | Mean Sq | F value | Pr($>$F) |
  | --- | --: | --: | --: | --: | --: |
  | coffee | XXXXX | XXXXX | XXXXX | XXXXX | 0.0003 |
  | Residuals | XXXXX | 25,564,819 | XXXXX |  |  |
  | Total | XXXXX | 25,575,327 |  |  |  |
- (d) What is the conclusion of the test?

[Solution](09-exercise-solutions.md#Solution%205.41)

#### 5.42 Student performance across discussion sections

A professor who teaches a large introductory statistics class (197 students) with eight discussion sections would like to test if student performance differs by discussion section, where each discussion section has a different teaching assistant. The summary table below shows the average final exam score for each discussion section as well as the standard deviation of scores and the number of students in each section.

|  | Sec 1 | Sec 2 | Sec 3 | Sec 4 | Sec 5 | Sec 6 | Sec 7 | Sec 8 |
| --: | --: | --: | --: | --: | --: | --: | --: | --: |
| $n_i$ | 33 | 19 | 10 | 29 | 33 | 10 | 32 | 31 |
| $\bar{x}_i$ | 92.94 | 91.11 | 91.80 | 92.45 | 89.30 | 88.30 | 90.12 | 93.35 |
| $s_i$ | 4.21 | 5.58 | 3.43 | 5.92 | 9.32 | 7.27 | 6.93 | 4.57 |

The ANOVA output below can be used to test for differences between the average scores from the different discussion sections.

|  | Df | Sum Sq | Mean Sq | F value | Pr($>$F) |
| --- | --: | --: | --: | --: | --: |
| section | 7 | 525.01 | 75.00 | 1.87 | 0.0767 |
| Residuals | 189 | 7584.11 | 40.13 |  |  |

Conduct a hypothesis test to determine if these data provide convincing evidence that the average score varies across some (or all) groups. Check conditions and describe any assumptions you must make to proceed with the test.

#### 5.43 GPA and major

Undergraduate students taking an introductory statistics course at Duke University conducted a survey about GPA and major. The side-by-side box plots show the distribution of GPA among three groups of majors. Also provided is the ANOVA output.

![|473](images/gpa-major.webp)

|  | Df | Sum Sq | Mean Sq | F value | Pr($>$F) |
| --- | --: | --: | --: | --: | --: |
| major | 2 | 0.03 | 0.015 | 0.185 | 0.8313 |
| Residuals | 195 | 15.77 | 0.081 |  |  |

- (a) Write the hypotheses for testing for a difference between average GPA across majors.
- (b) What is the conclusion of the hypothesis test?
- (c) How many students answered these questions on the survey, i.e. what is the sample size?

[Solution](09-exercise-solutions.md#Solution%205.43)

#### 5.44 Work hours and education

The General Social Survey collects data on demographics, education, and work, among many other characteristics of US residents. [^29] Using ANOVA, we can consider educational attainment levels for all 1,172 respondents at once. Below are the distributions of hours worked by educational attainment and relevant summary statistics that will be helpful in carrying out this analysis.

**Educational attainment**

|  | Less than HS | HS | Jr Coll | Bachelor’s | Graduate | Total |
| --- | --: | --: | --: | --: | --: | --: |
| Mean | 38.67 | 39.6 | 41.39 | 42.55 | 40.85 | 40.45 |
| SD | 15.81 | 14.97 | 18.1 | 13.62 | 15.51 | 15.17 |
| n | 121 | 546 | 97 | 253 | 155 | 1,172 |

![|688](images/work-hours-education.webp)

- (a) Write hypotheses for evaluating whether the average number of hours worked varies across the five groups.
- (b) Check conditions and describe any assumptions you must make to proceed with the test.
- (c) Below is part of the output associated with this test. Fill in the empty cells.

  |  | Df | Sum Sq | Mean Sq | F value | Pr($>$F) |
  | --- | --: | --: | --: | --: | --: |
  | degree | XXXXX | XXXXX | 501.54 | XXXXX | 0.0682 |
  | Residuals | XXXXX | 267,382 | XXXXX |  |  |
  | Total | XXXXX | XXXXX |  |  |  |
- (d) What is the conclusion of the test?

#### 5.45 True / False: ANOVA, Part I

Determine if the following statements are true or false in ANOVA, and explain your reasoning for statements you identify as false.

- (a) As the number of groups increases, the modified significance level for pairwise tests increases as well.
- (b) As the total sample size increases, the degrees of freedom for the residuals increases as well.
- (c) The constant variance condition can be somewhat relaxed when the sample sizes are relatively consistent across groups.
- (d) The independence assumption can be relaxed when the total sample size is large.

[Solution](09-exercise-solutions.md#Solution%205.45)

#### 5.46 Child care hours

The China Health and Nutrition Survey aims to examine the effects of the health, nutrition, and family planning policies and programs implemented by national and local governments.[^30] It, for example, collects information on number of hours Chinese parents spend taking care of their children under age 6. The side-by-side box plots below show the distribution of this variable by educational attainment of the parent. Also provided below is the ANOVA output for comparing average hours across educational attainment categories.

![|650](images/child-care-hours.webp)

|  | Df | Sum Sq | Mean Sq | F value | Pr($>$F) |
| --- | --: | --: | --: | --: | --: |
| education | 4 | 4142.09 | 1035.52 | 1.26 | 0.2846 |
| Residuals | 794 | 653047.83 | 822.48 |  |  |

- (a) Write the hypotheses for testing for a difference between the average number of hours spent on child care across educational attainment levels.
- (b) What is the conclusion of the hypothesis test?

#### 5.47 Prison isolation experiment, Part II

[Exercise 5.35](#5.35%20Prison%20isolation%20experiment,%20Part%20I) introduced an experiment that was conducted with the goal of identifying a treatment that reduces subjects’ psychopathic deviant T scores, where this score measures a person’s need for control or his rebellion against control. In [Exercise 5.35](#5.35%20Prison%20isolation%20experiment,%20Part%20I) you evaluated the success of each treatment individually. An alternative analysis involves comparing the success of treatments. The relevant ANOVA output is given below.

|  | Df | Sum Sq | Mean Sq | F value | Pr($>$F) |
| --- | --: | --: | --: | --: | --: |
| treatment | 2 | 639.48 | 319.74 | 3.33 | 0.0461 |
| Residuals | 39 | 3740.43 | 95.91 |  |  |
| $s_{pooled} = 9.793$ on $df=39$ |  |  |  |  |  |

- (a) What are the hypotheses?
- (b) What is the conclusion of the test? Use a 5% significance level.
- (c) If in part (b) you determined that the test is significant, conduct pairwise tests to determine which groups are different from each other. If you did not reject the null hypothesis in part (b), recheck your answer.

[Solution](09-exercise-solutions.md#Solution%205.47)

#### 5.48 True / False: ANOVA, Part II

Determine if the following statements are true or false, and explain your reasoning for statements you identify as false.

If the null hypothesis that the means of four groups are all the same is rejected using ANOVA at a 5% significance level, then ...

- (a) we can then conclude that all the means are different from one another.
- (b) the standardized variability between groups is higher than the standardized variability within groups.
- (c) the pairwise analysis will identify at least one pair of means that are significantly different.
- (d) the appropriate $\alpha$ to be used in pairwise comparisons is 0.05 / 4 = 0.0125 since there are four groups.

[^1]: The standard deviation of the $t$-distribution is actually a little more than 1. However, it is useful to think of the $t$-distribution as having a standard deviation of 1 in the context of using it to conduct inference.
[^2]: Taiji is a significant source of dolphin and whale meat in Japan. Thousands of dolphins pass through the Taiji area annually; assume that these 19 dolphins represent a simple random sample. Data reference: Endo T and Haraguchi K. 2009. High mercury levels in hair samples from residents of Taiji, a Japanese whaling town. Marine Pollution Bulletin 60(5):743-747.
[^3]: De Lucas et. al, The effects of wetsuits on physiological and biomechanical indices during swimming. *Journal of Science and Medicine in Sport,* 2000; 3(1): 1-8
[^4]: The data are available as `swim` in the `oibiostat` R package. The data are also used in Lock et. al *Statistics, Unlocking the Power of Data*, Wiley, 2013.
[^5]: This value is specified by the null hypothesis of no difference.
[^6]: Menard C, et al., Transplantation of cardiac-committed mouse embryonic stem cells to infarcted sheep myocardium: a preclinical 2005; 366:1005-12, doi <https://doi.org/10.1016/S0140-6736(05)67380-1>
[^7]: The data are accessible as the dataset `stem.cells` in the `openintro` R package.
[^8]: See [Section 5.6](#5.6%20Notes) for the formula.
[^9]: This technique for degrees of freedom is conservative with respect to a Type 1 Error; it is more difficult to reject the null hypothesis using this approach for degrees of freedom.
[^10]: From software, the confidence interval is (3.58, 12.08).
[^11]: This dataset is available in the `openintro` R package.
[^12]: From R, $df = 89.277$ and $p = 0.138$.
[^13]: While sample size planning is also important for observational studies, those techniques are not discussed here.
[^14]: In many studies like this one, each participant’s blood pressure would be measured at the beginning and end of the study, and the outcome measurement for the study would be the average difference in blood pressure in each of the treatment groups. For this hypothetical study, we assume for simplicity that blood pressure is measured at only the end of the study, and that the randomization ensures that blood pressures at the beginning of the study are equal (on average) between the two groups.
[^15]: The probability of being in the right side of the rejection region is negligible and can be ignored.
[^16]: In a more advanced course, it can be shown that the ANOVA procedure still holds with deviations from normality when sample sizes are moderately large. Additionally, a more advanced course would discuss appropriate transformations to induce normality.
[^17]: G. Heinz et al. “Exploring relationships in body dimensions”. *Journal of Statistics Education* 11.2 (2003). [(link)](http://www.openintro.org/redirect.php?go=textbook-body_dim_2003)
[^18]: WI Mortada et al. “Study of lead exposure from automobile exhaust as a risk for nephrotoxicity among traffic policemen”. *American journal of nephrology* 21.4 (2000), pp. 274-279.
[^19]: NOAA, www.ncdc.noaa.gov/cdo-web/datasets, April 24, 2019. [(link)](http://www.openintro.org/redirect.php?go=textbook-noaa_1948_2018)
[^20]: F. A. Graybill and H. K. Iyer. “Regression Analysis: Concepts and Applications”. (1994), pp. 511-516, Duxbury Press.
[^21]: H. Wickham. “ggplot2: elegant graphics for data analysis”. (2009), Springer New York. [(link)](http://www.openintro.org/redirect.php?go=textbook-ggplot2_book)
[^22]: T. J. Scanlon et al. “Is Friday the 13th Bad For Your Health?” *BMJ* 307 (1993), pp. 1584-1586. [(link)](http://www.openintro.org/redirect.php?go=textbook-Friday13_1993)
[^23]: Chicken Weights by Feed Type, from the datasets package in R. [(link)](http://www.openintro.org/redirect.php?go=textbook-feed_and_chicken_weights)
[^24]: U.S. Department of Energy, Fuel Economy Data, 2012 Datafile. [(link)](http://www.openintro.org/redirect.php?go=textbook-fuel_economy_data_2012)
[^25]: U.S. Department of Energy, Fuel Economy Data, 2012 Datafile. [(link)](http://www.openintro.org/redirect.php?go=textbook-fuel_economy_data_2012)
[^26]: R. E. Oldham-Cooper et al. “Playing a computer game during lunch affects fullness, memory for lunch, and later snack intake”. *The American Journal of Clinical Nutrition* 93.2 (2011), pp. 308. [(link)](http://www.openintro.org/redirect.php?go=textbook-playing_computer_games_2011)
[^27]: Prison isolation experiment, stat.duke.edu/resources/datasets/prison-isolation. [(link)](http://www.openintro.org/redirect.php?go=textbook-prison_isolation_exp)
[^28]: M. Lucas et al. “Coffee, caffeine, and risk of depression among women”. *Archives of internal medicine* 171.17 (2011), pp. 1571. [(link)](http://www.openintro.org/redirect.php?go=textbook-coffee_caffeine_depression_2011)
[^29]: National Opinion Research Center, General Social Survey, 2010. [(link)](http://www.openintro.org/redirect.php?go=textbook-gss_2010)
[^30]: UNC Carolina Population Center, China Health and Nutrition Survey, 2006. [(link)](http://www.openintro.org/redirect.php?go=textbook-china_health_nut_survey_2006)

---

[← Chapter 4: Foundations for inference](04-foundations-for-inference.md) · [Contents](00-contents.md) · [Chapter 6: Simple linear regression →](06-simple-linear-regression.md)
