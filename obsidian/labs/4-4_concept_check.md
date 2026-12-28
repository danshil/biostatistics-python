# Inference Concept Check

[← Lab 3: Hypothesis Testing](4-3_hypothesis_testing.md) · [All labs](labs.md) · [Lab notes →](5-0_lab_notes.md)

*Chapter 4: Foundations for inference*

**Topics:** Relationship between hypothesis tests and confidence intervals; One-sided hypothesis tests and confidence intervals; Choosing between one-sided and two-sided tests; Definition of α as the acceptable error probability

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

The previous labs in this unit discussed the mechanics of calculating confidence intervals and conducting hypothesis tests. This lab focuses on examining some conceptual details of inference.

The material in this lab corresponds to Sections 4.3.3 - 4.3.5 of *OpenIntro Biostatistics*.

### Hypothesis Testing and Confidence Intervals

Suppose we would like to assess whether the mean weight in the `yrbss` "population" is different from 60 kilograms, using the information from a random sample. The YRBSS data was introduced in the first lab in this unit (Chapter 4, Lab 1).

Run the following code to take a random sample of size 100 from `yrbss_complete`, the version of `yrbss` that has no missing weight values.

```python
# load the data
yrbss = load_data("yrbss")

# remove rows with a missing weight
yrbss_complete = yrbss.dropna(subset=["weight"])

# choose rows at random
sample_size = 100
rng = book_rng(5011)
sample_rows = rng.choice(len(yrbss_complete), size=sample_size, replace=False)
yrbss_sample = yrbss_complete.iloc[sample_rows]
```

**1.** Calculate a 95% confidence interval for $\mu_{weight}$ using the data in `yrbss_sample`. Does it seem like the population mean weight will be different from 60 kilograms?

> [!success]- Answer
> The 95% confidence level is (63.238, 70.257) kg. It seems like population mean weight will be different from 60 kilograms.
>
> ```python
> stats.ttest_1samp(yrbss_sample["weight"], popmean=0).confidence_interval(0.95)
> ```
>
> Output:
>
> ```text
> ConfidenceInterval(low=np.float64(63.2382621202658), high=np.float64(70.25753787973423))
> ```

**2.** Test $H_0: \mu_{weight} = 60$ kg versus $H_A: \mu_{weight} \neq 60$ kg at the $\alpha = 0.05$ significance level.

**a)** What point on the $t$-distribution (with $df = 99$) has area of 0.025 to the left? What point on the $t$-distribution (with $df = 99$) has area of 0.025 to the right?
    
These points mark off the *rejection region* as defined by $\alpha$; the $t$-statistic calculated from $\overline{x}$ must lie within the tail areas bounded by these points in order to constitute sufficient evidence against $H_0$.

> [!success]- Answer
> The points -1.98 and 1.98 mark the rejection regions for $\alpha = 0.05$ on a $t$-distribution that has 99 degrees of freedom.
>
> ```python
> print(stats.t.ppf(0.975, df=99))
> print(stats.t.ppf(0.025, df=99))
> ```
>
> Output:
>
> ```text
> 1.9842169515864174
> -1.9842169515864176
> ```

**b)** Calculate the $t$-statistic from `yrbss_sample`. Confirm that it lies within the rejection region and that the associated $p$-value is less than $\alpha$.

> [!success]- Answer
> The $t$-statistic calculated from weights in `yrbss_sample` is 3.82, which is within the upper tail, beyond the $t$ point of 1.98. The $p$-value of 0.0002 is much smaller than $\alpha$.
>
> ```python
> stats.ttest_1samp(yrbss_sample["weight"], popmean=60)
> ```
>
> Output:
>
> ```text
> TtestResult(statistic=np.float64(3.8150082790376065), pvalue=np.float64(0.00023712689301961693), df=np.int64(99))
> ```

**3.** The relationship between a hypothesis test and the corresponding confidence interval is defined by $\alpha$. Suppose that a two-sided test is conducted at significance level $\alpha$; the confidence level of the matching interval is (1 - $\alpha$)%. For example, a 95% confidence interval can be compared to a two-sided hypothesis test with $\alpha = 0.05$. 

**a)** What is the margin of error, $m$, from the confidence interval calculated in Question 1?

```python
# set parameters
x_bar = ...
s = ...
n = ...
t_star = ...

# calculate the margin of error
m = ...
print(m)
print(x_bar - m, x_bar + m)
```

> [!success]- Answer
> The margin of error is half the width of a confidence interval ($\overline{x} \pm m$). Thus, the margin of error in the confidence interval (63.238, 70.257) kg is $(70.257 - 63.238)/2 = 3.510$.
>
> ```python
> # set parameters
> x_bar = yrbss_sample["weight"].mean()
> s = yrbss_sample["weight"].std()
> n = 100
> t_star = stats.t.ppf(0.975, df=99)
>
> # calculate the margin of error
> m = t_star * (s / np.sqrt(n))
> print(m)
>
> # confidence interval
> print(x_bar - m, x_bar + m)
> ```
>
> Output:
>
> ```text
> 3.509637879734213
> 63.2382621202658 70.25753787973423
> ```

**b)** What values of $\overline{x}$ would correspond to the $t$-points that mark off the rejection region? In other words, what weight values for the sample mean would be considered 'extreme' enough to warrant rejecting $H_0$?

```python
# set parameters
mu_0 = ...
s = ...
n = ...
t_upper_bound = ...
t_lower_bound = ...

# calculate the boundaries
x_upper = ...
x_lower = ...
print(x_upper, x_lower)
```

> [!success]- Answer
> The weight values of 63.51 kg and 56.49 kg would correspond to the $t$-points that mark off the rejection regions in the upper and lower tails, respectively. A sample mean would be considered extreme if it were greater than 63.51 or lower than 56.49.
>
> ```python
> # set parameters
> mu_0 = 60
> s = yrbss_sample["weight"].std()
> n = len(yrbss_sample)
> t_upper_bound = stats.t.ppf(0.975, df=99)
> t_lower_bound = stats.t.ppf(0.025, df=99)
>
> # calculate the boundaries of the rejection region
> x_upper = mu_0 + (s / np.sqrt(n)) * t_upper_bound
> x_lower = mu_0 + (s / np.sqrt(n)) * t_lower_bound
> print(x_upper, x_lower)
> ```
>
> Output:
>
> ```text
> 63.509637879734214 56.490362120265786
> ```

**c)** How far apart are the two values calculated in part b) from each other? How does the distance relate to $m$, as calculated in part a)?

> [!success]- Answer
> The two values calculated in part b) are 7.02 units away from each other, which is exactly twice the margin of error $m$ calculated in part a).
>
> The purpose of this question is to illustrate how a hypothesis test and confidence level with the same $\alpha$ have the quantity $m = t^{\star} (s/ \sqrt{n})$ in common.
>
> - **Hypothesis Test.** How far does $\overline{x}$ need to be from $\mu_0$ in order to be considered extreme? For a two-sided test, $m$ units away in either direction. Note how in part b), the $t$-points marking off the rejection region are equal to the $t^{\star}$ value used in the confidence interval; the +/- $t$-points account for the $\pm$ structure in the confidence interval.
>
> - **Confidence Interval.** What are the plausible range of values for $\mu_0$ around $\overline{x}$? The range is defined as $(\overline{x} - m, \text{ } \overline{x} + m)$; if $\mu_0$ is plausible, it can at most be $m$ units away in either direction from $\overline{x}$. Does the interval contain $\mu_0$? If not, $\mu_0$ is implausible according to $\alpha$ and $H_0$ is rejected.
>
> - A matter of perspective: The hypothesis testing approach asks whether $\overline{x}$ is far enough away from $\mu_0$, and the confidence interval approach asks whether $\mu_0$ is close enough to $\overline{x}$. In both cases, "far enough" and "close enough" are defined by $\alpha$, which determines the $t^{\star}$ used in calculating $m$.

### One-sided hypothesis tests and confidence intervals

One-sided confidence intervals for a population mean provide either a lower bound or upper bound, but not both. One-sided confidence intervals have the form:

$$(\overline{x} - m, \infty) \text{ or } (-\infty, \overline{x} + m), \text{where } m = \dfrac{s}{\sqrt{n}}t^{\star}.$$

In general, for a confidence interval of $(1 - \alpha)100$%, $t^\star$ is the point on a $t$ distribution with $n-1$ degrees of freedom that has area 1 - $\alpha$ to the left. For a 95% confidence interval, $\alpha = 0.05$; $t^{\star}$ is the point on a $t$ distribution with area $1 - 0.05 = 0.95$ to the left.

A one-sided hypothesis test with $\alpha = 0.05$ and $H_A: \mu > \mu_0$ corresponds to a one-sided 95% confidence interval that has a lower bound, but no upper bound: $(\overline{x} - m, \infty)$. If instead, $H_A: \mu < \mu_0$, the test corresponds to a one-sided 95% interval with no lower bound: $(-\infty, \overline{x} + m)$.

**4.** Suppose that in a random sample of 150 adults from the US population, the average amount of nightly sleep is 6.80 hours, with standard deviation 1.60 hours. 

**a)** Is there evidence that on average, American adults sleep less than 7 hours per night? Use $\alpha = 0.10$.

> [!success]- Answer
> The null hypothesis is that American adults sleep 7 hours a night, $H_0: \mu = 7.0$ hours. The alternative hypothesis is that American adults sleep less than 7 hours a night, $H_A: \mu < 7.0$ hours. The $t$-statistic is -1.53, and the associated $p$-value is $P(T \leq -1.53) = 0.06$. Since the one-sided alternative hypothesis is $\mu < \mu_0$, the $p$-value is the lower tail area; i.e., the area to the left of the $t$-statistic.
>
> Since $p$ is less than $\alpha$, there is sufficient evidence to reject the null hypothesis and accept the alternative that American adults sleep less than 7 hours per night. The low $p$-value indicates that if the true mean hours of sleep per night in the American population were 7 hours, then it would be unusual to observe a sample with mean 6.80 hours.
>
> ```python
> # set parameters
> x_bar = 6.80
> mu_0 = 7
> s = 1.60
> n = 150
>
> # calculate the t-statistic
> t = (x_bar - mu_0) / (s / np.sqrt(n))
> print(t)
>
> # calculate the p-value
> print(stats.t.cdf(t, df=n - 1))
> ```
>
> Output:
>
> ```text
> -1.5309310892394874
> 0.0639533969231343
> ```

**b)** Calculate a one-sided lower 90% confidence interval for the average amount of sleep per night among US adults; i.e., of the form ($-\infty, \overline{x} + m$). Compare the information obtained from a confidence interval versus a hypothesis test and assess whether the results of the test are practically significant, as opposed to statistically significant.

> [!success]- Answer
> The upper 90% bound is 6.97 hours. Based on the data in this sample, we can be 90% confident that the population mean hours of sleep per night among US adults is at most 6.97 hours.
>
> The interval does not contain the $\mu_0$ value of 7.0 hours; 7.0 hours is not a plausible value for $\mu_0$ according to the confidence interval, which agrees with the conclusion from part a). While the interval provides a plausible range of values for the population mean hours sleep per night, the $p$-value from the test gives a measure of the strength of the evidence against $H_0$.
>
> Note that while the results of the test are statistically significant, but not necessarily practically significant. 6.97 hours is only about 2 minutes less than 7 hours. Thus, from a practical standpoint that 2 minutes of sleep is a negligible amount, this sample does not provide convincing evidence that American adults sleep a meaningful amount less than 7 hours per night.
>
> ```python
> # set parameters
> x_bar = 6.80
> s = 1.60
> n = 150
> t_star = stats.t.ppf(0.90, df=n - 1)
>
> # calculate the upper bound
> m = s / np.sqrt(n) * t_star
> ci_upper_bound = x_bar + m
> ci_upper_bound
> ```
>
> Output:
>
> ```text
> np.float64(6.96816682925186)
> ```

**c)** Suppose we were instead interesting in testing whether American adults sleep more than 7 hours per night on average. Calculate the $p$-value for the test and the corresponding 90% confidence interval.

> [!success]- Answer
> The $t$-statistic remains the same: -1.53. However, the $p$-value is in the upper tail since the direction of the alternative has changed; the area corresponding to the $p$-value is in the direction specified by the alternative. Thus, $p = P(T \geq -1.53) = 0.94$.
>
> The upper 90% bound is 6.63 hours. We can be 90% confident that the population mean hours of sleep per night among American adults is at least 6.63 hours.
>
> ```python
> # p-value
> print(stats.t.sf(t, df=n - 1))
>
> # lower bound
> ci_lower_bound = x_bar - m
> print(ci_lower_bound)
> ```
>
> Output:
>
> ```text
> 0.9360466030768657
> 6.6318331707481395
> ```

### Choosing between one-sided and two-sided tests

**5.** A standard test for diabetes involves measuring blood sugar levels after an overnight fast. Someone without diabetes typically has a fasting blood sugar level of around 5.31 mmol/L. High fasting blood sugar levels are indicative of diabetes or prediabetes.

Neighborhood and community-level factors are known to influence diabetes risk. People living in poorer neighborhoods tend to be at higher risk of diabetes; these neighborhoods often lack grocery stores, recreational facilities, and green space.
    

**a)** For the following scenarios, choose whether to conduct a one-sided or two-sided test. Formulate null and alternative hypotheses.
    
**i.** Suppose that you are interested in learning whether mean fasting blood sugar levels in Neighborhood A, a middle-class neighborhood, is different from 5.31 mmol/L.

> [!success]- Answer
> A two-sided alternative seems reasonable; there is not information to suggest that population fasting blood sugar levels in this neighborhood is higher or lower than normal.
>
> $H_0: \mu = 5.31$ mmol/L, $H_A: \mu \neq 5.31$ mmol/L.

**ii.** Neighborhood B is primarily inhabited by low-income families. If the mean fasting blood sugar level in Neighborhood B is higher than normal, you will start recruiting participants for an antidiabetic drug trial from the neighborhood.

> [!success]- Answer
> It is reasonable to expect that if the null hypothesis is not true, then the mean fasting blood sugar level in this neighborhood is higher than 5.31 mmol/L.
>
> $H_0: \mu = 5.31$ mmol/L, $H_A: \mu > 5.31$ mmol/L.
>
> Additionally, the consequences in this scenario are the same whether we fail to reject $H_0$ or if it is actually the case that mean fasting blood sugar level is less than 5.31 mmol/L; we will not choose to recruit participants for an antidiabetic drug trial.

**b)** The dataset `sugar_levels_A` contains simulated fasting blood sugar levels for 100 individuals from Neighborhood A; `sugar_levels_B` contain the simulated data from Neighborhood B. Both datasets are.
    
**i.** Use `stats.ttest_1samp()` to test the hypotheses from part a). Use $\alpha = 0.05$. Summarize your conclusions.

> [!success]- Answer
> The $p$-value for the Neighborhood A data is 0.06; there is not sufficient evidence at the $\alpha = 0.05$ significance level to reject the null hypothesis that the mean fasting blood sugar in this neighborhood is 5.31 mmol/L.
>
> The $p$-value for the Neighborhood B data is 0.03, which is less than $\alpha = 0.05$. There is sufficient evidence to reject the null and accept the alternative hypothesis that the mean fasting blood sugar in this neighborhood is higher than 5.31 mmol/L.
>
> ```python
> # load the data
> sugar_levels_A = load_data("sugar.levels.A").squeeze()
> sugar_levels_B = load_data("sugar.levels.B").squeeze()
>
> # conduct the tests
> for name, x, alternative in [("A", sugar_levels_A, "two-sided"), ("B", sugar_levels_B, "greater")]:
>     result = stats.ttest_1samp(x, popmean=5.31, alternative=alternative)
>     ci = result.confidence_interval(0.95)
>     print(f"{name}: mean = {x.mean():.4f}, t = {result.statistic:.3f}, df = {result.df}, "
>           f"p = {result.pvalue:.4f}, 95% CI ({ci.low:.3f}, {ci.high:.3f})")
> ```
>
> Output:
>
> ```text
> A: mean = 5.6268, t = 1.912, df = 99, p = 0.0587, 95% CI (5.298, 5.956)
> B: mean = 5.6268, t = 1.912, df = 99, p = 0.0294, 95% CI (5.352, inf)
> ```

**ii.** The values in the two datasets are actually identical. Why are the $p$-values from the two tests different from each other?

> [!success]- Answer
> The $p$-value for a one-sided test is exactly half the $p$-value for a two-sided test conducted at the same significance level. For a two-sided test, $p = P(T \geq |t|) = 2 P(T \geq t)$. The $p$-value for a one-sided test is only $P(T \geq t)$ or $P(T \leq t)$, depending on the direction of the alternative. A result needs to be more extreme to be within the rejection region of a two-sided test.

#### The definition of $\alpha$ as the acceptable error probability

The significance level $\alpha$ can be thought of as the value that quantifies how rare or unlikely an event must be in order to represent sufficient evidence against the null hypothesis. For example, an $\alpha$ level of 0.05 means that an event occurring with probability lower than 5% will be considered sufficient evidence against $H_0$.

It is also possible to think about $\alpha$ in the context of decision errors. Hypothesis tests can potentially result in incorrect decisions. Rejecting the null hypothesis when the null is true is referred to as a **Type I** error. A Type I error occurs with probability $\alpha$, since $\alpha$ determines the cutoff point for rejecting the null hypothesis. If $\alpha = 0.05$, there is a 5% chance of incorrectly rejecting $H_0$.

To explore this idea, let's return to the `yrbss` repeated sampling simulation. 

Recall that `yrbss_complete` is our artificial "population", where the mean weight, $\mu_{weight}$, is 67.91 kg. Let 67.91 kg be $\mu_0$ and test $H_0: \mu = 67.91$ kg versus $H_A: \mu \neq 67.91$ kg. A simulation can be run in which a hypothesis test is performed on each sample drawn from the population; since in this setting, it is known that $\mu$ truly is 67.91 kg, each instance of rejecting $H_0$ represents an instance of making a Type I error. 

**6.** Run the code shown below to take 1,000 random samples of size 100 from `yrbss_complete`. The code calculates the $t$-statistics from each sample and returns `True` if the $t$-statistic from a sample is within the rejection region.

```python
# set parameters
sample_size = 100
replicates = 1000
alpha = 0.05

# set the seed
rng = book_rng(2017)

# create an empty array to store results
t_stat = np.empty(replicates)

# calculate the t-statistic for each sample
mu_0 = yrbss_complete["weight"].mean()
for k in range(replicates):
    sample_rows = rng.choice(len(yrbss_complete), size=sample_size, replace=False)
    weights = yrbss_complete["weight"].iloc[sample_rows]
    t_stat[k] = (weights.mean() - mu_0) / (weights.std() / np.sqrt(sample_size))

# define the upper and lower bounds of the rejection region
reject_ub = stats.t.ppf(1 - alpha / 2, df=sample_size - 1)
reject_lb = stats.t.ppf(alpha / 2, df=sample_size - 1)

# is the t-statistic in the rejection region?
in_rejection_region = (t_stat >= reject_ub) | (t_stat <= reject_lb)
pd.Series(in_rejection_region).value_counts()
```

Output:

```text
False    947
True      53
Name: count, dtype: int64
```

**a)** With $\alpha = 0.05$, what percentage of samples result in the (incorrect) conclusion that the population mean is not 67.91 kg?

> [!success]- Answer
> $53/1000 = 5.3\%$ of the samples result in the incorrect conclusion that the population mean is not 67.91 kg.

**b)** What happens when $\alpha$ is changed? Test $\alpha = 0.10$ and $\alpha = 0.01$. Compare your results to those in part a).

> [!success]- Answer
> When $\alpha = 0.10$, 10.2% of the samples result in rejecting $H_0$. When $\alpha = 0.01$, 1.1% of the samples result in rejecting $H_0$. (Note that the observed proportion 1.1% is different from 1% only due to random chance; with a larger number of simulations, the observed proportion will approach 1%.) As $\alpha$ decreases, the percentage of samples that return an incorrect conclusion decreases.
>
> This is directly related to what was observed in the confidence interval simulation from Lab 2 of this unit: $\alpha$ is the percentage of confidence intervals that did not contain the population mean $\mu_{weight}$. Thus, $\alpha$ can be thought of as the error probability for both hypothesis tests and confidence intervals.
>
> ```python
> # set parameters
> sample_size = 100
> replicates = 1000
> alpha = 0.10
>
> # set the seed
> rng = book_rng(2017)
>
> # create an empty array to store results
> t_stat = np.empty(replicates)
>
> # calculate the t-statistic for each sample
> mu_0 = yrbss_complete["weight"].mean()
> for k in range(replicates):
>     sample_rows = rng.choice(len(yrbss_complete), size=sample_size, replace=False)
>     weights = yrbss_complete["weight"].iloc[sample_rows]
>     t_stat[k] = (weights.mean() - mu_0) / (weights.std() / np.sqrt(sample_size))
>
> # define the upper and lower bounds of the rejection region
> reject_ub = stats.t.ppf(1 - alpha / 2, df=sample_size - 1)
> reject_lb = stats.t.ppf(alpha / 2, df=sample_size - 1)
>
> # is the t-statistic in the rejection region?
> in_rejection_region = (t_stat >= reject_ub) | (t_stat <= reject_lb)
> pd.Series(in_rejection_region).value_counts()
> ```
>
> Output:
>
> ```text
> False    898
> True     102
> Name: count, dtype: int64
> ```
>
> ```python
> # set parameters
> sample_size = 100
> replicates = 1000
> alpha = 0.01
>
> # set the seed
> rng = book_rng(2017)
>
> # create an empty array to store results
> t_stat = np.empty(replicates)
>
> # calculate the t-statistic for each sample
> mu_0 = yrbss_complete["weight"].mean()
> for k in range(replicates):
>     sample_rows = rng.choice(len(yrbss_complete), size=sample_size, replace=False)
>     weights = yrbss_complete["weight"].iloc[sample_rows]
>     t_stat[k] = (weights.mean() - mu_0) / (weights.std() / np.sqrt(sample_size))
>
> # define the upper and lower bounds of the rejection region
> reject_ub = stats.t.ppf(1 - alpha / 2, df=sample_size - 1)
> reject_lb = stats.t.ppf(alpha / 2, df=sample_size - 1)
>
> # is the t-statistic in the rejection region?
> in_rejection_region = (t_stat >= reject_ub) | (t_stat <= reject_lb)
> pd.Series(in_rejection_region).value_counts()
> ```
>
> Output:
>
> ```text
> False    989
> True      11
> Name: count, dtype: int64
> ```

**c)** Why not eliminate the chance of Type I error completely by letting $\alpha = 0$? What implications would this have for hypothesis testing?

> [!success]- Answer
> If $\alpha$ were equal to 0, then the null hypothesis would never be rejected, no matter how far the sample mean was from the hypothesized population mean $\mu_0$. Hypothesis testing simply wouldn't work -- there would be no "testing" happening!
>
> It is necessary to balance the significance level such that the chance of a Type I error occurring is relatively rare, but $\alpha$ remains large enough to prevent the null hypothesis from almost never being rejected.

---

[← Lab 3: Hypothesis Testing](4-3_hypothesis_testing.md) · [All labs](labs.md) · [Lab notes →](5-0_lab_notes.md)
