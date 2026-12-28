# Hypothesis Testing

[← Lab 2: Confidence Intervals](4-2_confidence_intervals.md) · [All labs](labs.md) · [Lab 4: Inference Concept Check →](4-4_concept_check.md)

*Chapter 4: Foundations for inference*

> [!example]- Setup code
> Run this first. `labkit.py` comes with the notebooks.
>
> ```python
> import matplotlib.pyplot as plt
> import numpy as np
> import pandas as pd
> from scipy import stats
>
> from labkit import book_rng, load_data, plot_style
>
> plot_style()
> ```

The previous labs in this unit discussed the calculation of point estimates and interval estimates for a population mean. An interval estimate produces a range of plausible values for $\mu$ based on the observed data.

Hypothesis testing operates under a different perspective—under the working hypothesis that the population mean is a particular value $\mu_0$, what is the likelihood of observing a sample with mean $\overline{x}$? If there is a very small chance of observing a sample with mean $\overline{x}$ when $\mu = \mu_0$, this represents evidence against the working hypothesis and suggests that the $\mu$ does not equal $\mu_0$.

The material in this lab corresponds to Section 4.3.1 - 4.3.2 of *OpenIntro Biostatistics*.

### Introduction to hypothesis testing

This lab uses data from the National Health and Nutrition Examination Survey (NHANES), a survey conducted annually by the US Centers for Disease Control (CDC). (The dataset was first introduced in Chapter 1, Lab 1 (Introduction to Data).) The complete `NHANES` dataset contains 10,000 observations, which will be the artificial target population. 

*Are American adults getting enough sleep?*

A 2016 study from the CDC reported that more than a third of American adults are not getting enough sleep on a regular basis. (<https://www.cdc.gov/media/releases/2016/p0215-enough-sleep.html>) The National Sleep Foundation recommends that adults need between 7 to 9 hours of sleep per night to function well. Consistent sleep deprivation is known to increase risk of health problems, negatively affect cognitive processes, and contribute to depressive symptoms. 

The dataset `nhanes_samp_adult` contains sleep information for 135 participants ages 21 years or older that were randomly sampled from the `NHANES` population. The variable `SleepHrsNight` contains the self-reported number of hours a participant usually gets at night on weekdays or workdays. 

**1.** Explore the distribution of `SleepHrsNight` in `nhanes_samp_adult`.

**a)** Using numerical and graphical summaries, describe the distribution of nightly sleep hours in `nhanes_samp_adult`.

> [!success]- Answer
> The data are roughly symmetric around the mean at 6.9 hours. There is one very low outlier corresponding to one person who reported getting 2 hours of sleep on weekdays. The middle half of participants report getting between 6 and 8 hours of sleep on weekdays.
>
> ```python
> # load the data
> nhanes_samp_adult = load_data("nhanes.samp.adult")
>
> # numerical summaries
> print(nhanes_samp_adult["SleepHrsNight"].describe())
>
> # graphical summaries
> fig, axes = plt.subplots(1, 2, figsize=(8, 3.5))
> axes[0].hist(nhanes_samp_adult["SleepHrsNight"], bins=10)
> axes[1].boxplot(nhanes_samp_adult["SleepHrsNight"])
> plt.show()
> ```
>
> Output:
>
> ```text
> count    135.000000
> mean       6.896296
> std        1.394414
> min        2.000000
> 25%        6.000000
> 50%        7.000000
> 75%        8.000000
> max       11.000000
> Name: SleepHrsNight, dtype: float64
> ```
>
> ![output of the code above](images/lab-4-3-41.webp)

**b)** Based on the distribution of nightly sleep hours in the sample, does it seem that the population mean nightly sleep hours may be outside the range defined as adequate (7 - 9 hours)?

> [!success]- Answer
> Yes, it seems like the population mean nightly sleep hours will be outside the range defined as adequate; the sample mean at 6.9 hours is just below the lower end of this range.

**2.** Calculate a 95% confidence interval for nightly sleep hours using `nhanes_samp_adult` and interpret the interval.

> [!success]- Answer
> We are 95% confident that the population average nightly sleep hours is between (6.66, 7.13) hours.
>
> ```python
> stats.ttest_1samp(nhanes_samp_adult["SleepHrsNight"], popmean=0).confidence_interval(0.95)
> ```
>
> Output:
>
> ```text
> ConfidenceInterval(low=np.float64(6.658933450307112), high=np.float64(7.133659142285481))
> ```

**3.** Conduct a hypothesis test to assess whether on average, American adults are getting enough sleep. Let $\mu_0$ be 8 hours, the midpoint of the range defined as adequate.

**a)** Formulate null and alternative hypotheses. The symbol $\mu$ denotes the population mean, while $\mu_0$ refers to the numeric value specified by the null hypothesis.

> [!success]- Answer
> The null hypothesis is that the mean nightly sleep hours in the population equals 8 hours ($H_0: \mu = 8$). Based on prior knowledge that Americans tend to be sleep-deprived, it is reasonable to assume that if $H_0$ is not true, then the population mean sleep hours would be less than 8 hours ($H_A: \mu < 8$).

**b)** Specify a significance level, $\alpha$.

> [!success]- Answer
> The significance level $\alpha$ defines a "rare" event. Typically, $\alpha = 0.05$. An $\alpha$ level of 0.05 means that an event occurring with probability lower than 5% will be considered sufficient evidence against the null hypothesis. For this test, let $\alpha = 0.05$.

**c)** Calculate the test statistic.

$$t = \frac{\overline{x} - \mu_0}{s/\sqrt{n}}$$

```python
# set parameters
x_bar = ...
mu_0 = ...
s = ...
n = len(nhanes_samp_adult["SleepHrsNight"])

# calculate the t-statistic
t = (x_bar - mu_0) / (s / np.sqrt(n))
t
```

> [!success]- Answer
> The test statistic is
>
> $$t = \frac{\overline{x} - \mu_0}{s/\sqrt{n}} = \frac{6.89 - 8}{1.39/\sqrt{135}} = -9.20$$
>
> ```python
> # set parameters
> x_bar = nhanes_samp_adult["SleepHrsNight"].mean()
> mu_0 = 8
> s = nhanes_samp_adult["SleepHrsNight"].std()
> n = len(nhanes_samp_adult["SleepHrsNight"])
>
> # calculate the t-statistic
> t = (x_bar - mu_0) / (s / np.sqrt(n))
> t
> ```
>
> Output:
>
> ```text
> np.float64(-9.196610385185586)
> ```

**d)** Calculate the $p$-value.

```python
stats.t.cdf(..., df=...)
```

> [!success]- Answer
> The $p$-value is extremely small; $P(T \leq -9.20) = 3.16 \times 10^{-16}$.
>
> ```python
> stats.t.cdf(t, df=n - 1)
> ```
>
> Output:
>
> ```text
> np.float64(3.164007709280898e-16)
> ```
>
> ```python
> stats.ttest_1samp(nhanes_samp_adult["SleepHrsNight"], popmean=8, alternative="less")
> ```
>
> Output:
>
> ```text
> TtestResult(statistic=np.float64(-9.196610385185588), pvalue=np.float64(3.164007709280859e-16), df=np.int64(134))
> ```

**e)** Draw a conclusion.

> [!success]- Answer
> The $p$-value is less than $\alpha$; the results are significant at $\alpha = 0.05$. There is sufficient evidence to reject the null hypothesis and accept the alternative that mean nightly sleep hours in the population is less than 8 hours. The chance of drawing a sample with mean nightly sleep hours 6.90 hours if the distribution were actually centered at 8 hours is almost zero! These data support the conclusion that American adults are not getting enough sleep.

### Hypothesis Testing: Cholesterol Level

High cholesterol is a major controllable risk factor for coronary heart disease, heart attack, and stroke. According to general guidelines, a total cholesterol level below 5.2 mmol/L is desirable, in the 5.2 - 6.2 mmol/L range is borderline high, and above 6.2 mmol/L is high. 

**4.** Describe the distribution of total cholesterol in `nhanes_samp_adult`. Does it seem that most individuals have a cholesterol level considered desirable?

> [!success]- Answer
> The distribution shows some right skew, with a few individuals having very high total cholesterol levels. The median is at 5.08 mmol/L; thus, at least 50% of individuals in the sample have a cholesterol level considered desirable (i.e., below 5.2 mmol/L).
>
> ```python
> # numerical summaries
> print(nhanes_samp_adult["TotChol"].describe())
>
> # graphical summaries
> tot_chol = nhanes_samp_adult["TotChol"].dropna()
> fig, axes = plt.subplots(1, 2, figsize=(8, 3.5))
> axes[0].hist(tot_chol, bins=12)
> axes[1].boxplot(tot_chol)
> plt.show()
> ```
>
> Output:
>
> ```text
> count    132.000000
> mean       5.162576
> std        1.045627
> min        3.180000
> 25%        4.400000
> 50%        5.080000
> 75%        5.802500
> max        8.770000
> Name: TotChol, dtype: float64
> ```
>
> ![output of the code above](images/lab-4-3-42.webp)

**5.** Conduct a hypothesis test to assess whether mean total cholesterol in the `NHANES` "population" is equal to 5.2 mmol/L, using the data in `nhanes_samp_adult`.

**a)** Choose whether to conduct a one-sided or two-sided test. Formulate null and alternative hypotheses.

> [!success]- Answer
> Conduct a two-sided test to assess whether there is a difference in either direction; $H_0: \mu = 5.2$ mmol/L versus $H_A: \mu \neq 5.2$ mmol/L.

**b)** Specify a significance level, $\alpha$.

> [!success]- Answer
> Let $\alpha = 0.05$.

**c)** Calculate the test statistic. (Note: Be careful of missing data values.)

```python
# set parameters
x_bar = ...
mu_0 = ...
s = ...
n = ...

# calculate the t-statistic
t = (x_bar - mu_0) / (s / np.sqrt(n))
t
```

> [!success]- Answer
> The test statistic is -0.411.
>
> ```python
> # set parameters
> x_bar = nhanes_samp_adult["TotChol"].mean()  # missing values are skipped
> mu_0 = 5.2
> s = nhanes_samp_adult["TotChol"].std()
> n = nhanes_samp_adult["TotChol"].count()  # counts only the values present
>
> # calculate the t-statistic
> t = (x_bar - mu_0) / (s / np.sqrt(n))
> t
> ```
>
> Output:
>
> ```text
> np.float64(-0.4112093633375072)
> ```

**d)** Calculate the $p$-value.

> [!success]- Answer
> For a two-sided hypothesis test, the $p$-value is the total area from both tails of the $t$ distribution that are beyond the absolute value of the observed $t$-statistic. Here, $2 \times P(T \leq -0.411) = 0.682$.
>
> ```python
> 2 * stats.t.cdf(t, df=n - 1)
> ```
>
> Output:
>
> ```text
> np.float64(0.6815909511296105)
> ```

**e)** Confirm your calculations in parts c) and d) using `stats.ttest_1samp()`.

```python
stats.ttest_1samp(..., popmean=..., alternative=...)
```

> [!success]- Code
> ```python
> result = stats.ttest_1samp(nhanes_samp_adult["TotChol"].dropna(), popmean=5.2)
> print(result)
> print(result.confidence_interval(0.95))
> ```
>
> Output:
>
> ```text
> TtestResult(statistic=np.float64(-0.4112093633374974), pvalue=np.float64(0.6815909511296179), df=np.int64(131))
> ConfidenceInterval(low=np.float64(4.982535891595436), high=np.float64(5.34261562355608))
> ```

**f)** Draw a conclusion.

> [!success]- Answer
> The $p$-value is greater than $\alpha$; there is insufficient evidence to reject the null hypothesis in favor of the alternative. Based on these data, the population mean total cholesterol level may not be different from 5.2 mmol/L. Note that it would be inappropriate to conclude that the population mean total cholesterol level *is* 5.2 mmol/L; failure to reject the null does not imply that the null is true.

### Hypothesis Testing: Body Temperature

Mean body temperature is commonly accepted to be 98.6 degrees Fahrenheit. The origin of this benchmark value is credited to Carl Wunderlich, a scientist working in clinical thermometry in the late 19th century. A study was conducted in 1992 to evaluate whether population mean body temperature among healthy adults is really 98.6 F. Data were collected from healthy volunteers who had agreed to participate in a separate set of vaccine trials; these data are in the dataset `thermometry`.

**6.** Conduct a formal hypothesis test to evaluate if mean body temperature is really 98.6 F. Be sure to clearly specify the hypotheses and report the conclusions.

> [!success]- Answer
> It is reasonable to conduct a two-sided test since there is no prior knowledge as to the nature of the difference. Test $H_0: \mu = 98.6$ F versus $H_A: \mu \neq 98.6$ F. Let $\alpha = 0.05$. The $t$-statistic is -5.45, which results in a $p$-value of $2.41 \times 10^{-7}$. Since $p < \alpha$, there is sufficient evidence to reject the null hypothesis and conclude that population mean body temperature is not equal to 98.6 F. Since the sample mean (98.2 F) is lower than 98.6 F, the data suggests that population mean body temperature is lower than 98.6 F.
>
> ```python
> thermometry = load_data("thermometry")
>
> result = stats.ttest_1samp(thermometry["body_temp"], popmean=98.6)
> print(result)
> print(result.confidence_interval(0.95))
> ```
>
> Output:
>
> ```text
> TtestResult(statistic=np.float64(-5.454823292364077), pvalue=np.float64(2.4106320415610054e-07), df=np.int64(129))
> ConfidenceInterval(low=np.float64(98.12200290560672), high=np.float64(98.37645863285483))
> ```

**7.** Calculate a 99% confidence interval for mean body temperature in healthy adults. Does the interval contain 98.6 F?

> [!success]- Answer
> The 99% confidence interval (98.08, 98.42) F does not contain 98.6 F.
>
> ```python
> stats.ttest_1samp(thermometry["body_temp"], popmean=98.6).confidence_interval(0.99)
> ```
>
> Output:
>
> ```text
> ConfidenceInterval(low=np.float64(98.08110824238227), high=np.float64(98.41735329607928))
> ```

**8.** Briefly summarize the conclusions of this analysis in language accessible to a general audience. What is a possible reason for the observed discrepancy between the 1992 data and Wunderlich's data?

> [!success]- Answer
> Based on this analysis, there is sufficient evidence to conclude that mean body temperature is actually lower than 98.6 F. In a group of 130 healthy adults, mean body temperature was about 98.2 F; it would be very unlikely to observe a mean of 98.2 F in a randomly drawn group of individuals if in the population, mean body temperature is actually 98.6 F.
>
> One possible reason for the discrepancy between the 1992 data and Wunderlich's data is that today's thermometers are more reliable. In the paper reporting the results of this study, the authors discussed that thermometers of Wunderlich's time required 15-20 minutes to equilibrate, and that Wunderlich also preferred measuring body temperature via the underarm. In modern medicine, the preferred sites for measuring body temperature are the mouth or rectum.

---

[← Lab 2: Confidence Intervals](4-2_confidence_intervals.md) · [All labs](labs.md) · [Lab 4: Inference Concept Check →](4-4_concept_check.md)
