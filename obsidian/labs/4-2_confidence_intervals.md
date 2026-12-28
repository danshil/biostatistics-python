# Confidence Intervals

[← Lab 1: Sampling Variability](4-1_sampling_variability.md) · [All labs](labs.md) · [Lab 3: Hypothesis Testing →](4-3_hypothesis_testing.md)

*Chapter 4: Foundations for inference*

**Topics:** Interval estimates; Simulation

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

The previous lab discussed calculating point estimates from samples drawn from a population. This lab introduces the calculation of interval estimates, i.e. **confidence intervals**. While a point estimate consists of a single value, a confidence interval gives a plausible range of values for a parameter.

The material in this lab corresponds to Section 4.2 of *OpenIntro Biostatistics*.

### Background information

This lab uses data from the Youth Risk Behavioral Surveillance System (YRBSS), a yearly survey conducted by the US Centers for Disease Control to measure health-related activity in high-school aged youth. The dataset `yrbss` contains responses from the 13,572 participants in 2013 for a subset of the variables included in the complete survey data.

Variables in `yrbss` include:

- `age`: age in years
- `gender`: gender of participant, recorded as either `female` or `male`
- `grade`: grade in high school (9-12)
- `height`: height, in meters (1 m = 3.28 ft)
- `weight`: weight, in kilograms (1 kg = 2.2 lbs)

The CDC used the response from the 13,572 students to estimate the health behaviors of the target population: the 21.2 million high school aged students in the United States in 2013.

The goal in this lab is to observe the effect of sampling by treating the 13,572 individuals in `yrbss` as a target population and drawing random samples. How do interval estimates of mean weight, $(\overline{x}_{weight} - m, \overline{x}_{weight} + m)$, calculated from random samples compare to the population parameter, $\mu_{weight}$?

### Calculating confidence intervals

Run the following code to take a random sample of 30 individuals from `yrbss` and store the subset as `yrbss_sample`. The code includes a section that removes any rows from `yrbss` where there are no data recorded for `weight`. The version of `yrbss` without missing weight values is stored as `yrbss_complete`.

```python
# load the data
yrbss = load_data("yrbss")

# remove rows with a missing weight
yrbss_complete = yrbss.dropna(subset=["weight"])

# set parameters
sample_size = 30

# choose rows at random
rng = book_rng(5011)
sample_rows = rng.choice(len(yrbss_complete), size=sample_size, replace=False)

# create yrbss_sample
yrbss_sample = yrbss_complete.iloc[sample_rows]
```

**1.** A confidence interval is calculated from four quantities: the sample mean $\overline{x}$, the sample standard deviation $s$, the sample size $n$, and the critical $z$-value $z^\star$.

**a)** Calculate $\overline{x}_{weight}$ and $s_{weight}$, the mean and standard deviation of weight in the sample.

> [!success]- Answer
> The sample mean $\overline{x}_{weight}$ is 69.63 kg and the sample standard deviation $s_{weight}$ is 18.26 kg.
>
> ```python
> print(yrbss_sample["weight"].mean())
> print(yrbss_sample["weight"].std())
> ```
>
> Output:
>
> ```text
> 69.628
> 18.264243643306692
> ```

**b)** For a 95% confidence interval, $z^\star$ is the point on a standard normal distribution that has area 0.975 to the left (and area 0.025 to the right). Calculate the value of $z^\star$ for a 95% confidence interval.

> [!success]- Answer
> The $z^\star$ value for a 95% confidence interval is 1.96.
>
> ```python
> stats.norm.ppf(0.975)
> ```
>
> Output:
>
> ```text
> np.float64(1.959963984540054)
> ```

**c)** Calculate a 95% confidence interval based on the sampled weights. The quantity $(z^\star \times \frac{s}{\sqrt{n}})$ is known as the margin of error, $m$.

$$\overline{x} \pm z^\star \times \frac{s}{\sqrt{n}}  \rightarrow  \left( \overline{x} - z^\star \frac{s}{\sqrt{n}}, \ \overline{x} + z^\star \frac{s}{\sqrt{n}} \right)$$

> [!success]- Answer
> $$\left( 69.628 - 1.96 \frac{18.264}{\sqrt{30}}, \ 69.628 + 1.96 \frac{18.264}{\sqrt{30}} \right) \rightarrow (63.09, 76.16) \text{ kg}$$
>
> ```python
> x_bar = yrbss_sample["weight"].mean()
> s = yrbss_sample["weight"].std()
> n = 30
> z_star = stats.norm.ppf(0.975)
> m = s / np.sqrt(n) * z_star
>
> ci_lower_bound = x_bar - m
> ci_upper_bound = x_bar + m
> ci_lower_bound, ci_upper_bound
> ```
>
> Output:
>
> ```text
> (np.float64(63.09234444679447), np.float64(76.16365555320553))
> ```

**d)** The standard deviation of weight in the sample is 18.26 kg. Suppose that the standard deviation in the sample were 20 kg or 25 kg, but that $\overline{x}$ and $n$ remain constant. Re-run the calculation from part c) and describe the effect of larger (sample) standard deviation on the confidence interval.

> [!success]- Answer
> For $s = 20$, the 95% confidence interval is (62.47, 76.78) kg, while for $s = 25$, the 95% confidence interval is (60.68, 78.58) kg. As sample standard deviation increases, the confidence intervals become wider. In comparison, the original interval with $s = 18.26$ kg was about 13 kg wide; this increased to 14.3 kg and 18 kg. Intuitively, one would expect that observing less variability in a sample allows for a more precise estimate of the population parameter. This effect can also be determined through examining the formula for $m$, the margin of error; as $s$ increases, the margin of error increases since the numerator of the standard error ($s/\sqrt{n}$) increases.
>
> ```python
> x_bar = yrbss_sample["weight"].mean()
> n = 30
> z_star = stats.norm.ppf(0.975)
>
> for s in [20, 25]:
>     m = s / np.sqrt(n) * z_star
>     print(f"s = {s}: ({x_bar - m:.2f}, {x_bar + m:.2f})")
> ```
>
> Output:
>
> ```text
> s = 20: (62.47, 76.78)
> s = 25: (60.68, 78.57)
> ```

**2.** In general, for a confidence interval of $(1 - \alpha)(100)\%$, $z^\star$ is the point on a standard normal distribution that has area $1 - (\alpha/2)$ to the left (and area $\alpha/2$ to the right). For a 95% confidence interval, $\alpha = 0.05$; $z^\star$ is the point on a standard normal distribution with area $1 - (0.05/2) = 0.975$ to the left.

**a)** Calculate a 90% confidence interval for mean weight based on the sample data.

> [!success]- Answer
> $$\left( 69.628 - 1.64 \frac{18.264}{\sqrt{30}}, \ 69.628 + 1.64 \frac{18.264}{\sqrt{30}} \right) \rightarrow (64.14, 75.11) \text{ kg}$$
>
> ```python
> x_bar = yrbss_sample["weight"].mean()
> s = yrbss_sample["weight"].std()
> n = 30
> z_star = stats.norm.ppf(0.950)
> m = s / np.sqrt(n) * z_star
>
> ci_lower_bound = x_bar - m
> ci_upper_bound = x_bar + m
> ci_lower_bound, ci_upper_bound
> ```
>
> Output:
>
> ```text
> (np.float64(64.14310495805442), np.float64(75.11289504194558))
> ```

**b)** Calculate a 99% confidence interval for mean weight based on the sample data.

> [!success]- Answer
> $$\left( 69.628 - 2.58 \frac{18.264}{\sqrt{30}}, \ 69.628 + 2.58 \frac{18.264}{\sqrt{30}} \right) \rightarrow (61.04, 78.22) \text{ kg}$$
>
> ```python
> x_bar = yrbss_sample["weight"].mean()
> s = yrbss_sample["weight"].std()
> n = 30
> z_star = stats.norm.ppf(0.995)
> m = s / np.sqrt(n) * z_star
>
> ci_lower_bound = x_bar - m
> ci_upper_bound = x_bar + m
> ci_lower_bound, ci_upper_bound
> ```
>
> Output:
>
> ```text
> (np.float64(61.0386926328039), np.float64(78.2173073671961))
> ```

**c)** Compare the 95% confidence interval calculated in the previous question to the 90% and 99% confidence intervals. Describe the relationship between confidence level and width of the interval.

> [!success]- Answer
> The 95% confidence interval of (63.09, 76.16) kg is an intermediate width; wider than the 90% confidence interval but more narrow than the 99% confidence interval. As confidence level increases, the width of the interval increases.

**d)** Which of the intervals calculated (90%, 95%, 99%) do you find to be the most informative as an estimate of the mean weight of high school age students in the US? Explain your answer.

> [!success]- Answer
> The 99% confidence interval is the widest and thus, the least informative; it provides a less precise estimate of the population mean weight. The 90% confidence interval offers the most precise estimate.
>
> Consider an extreme case—a theoretical "100%" confidence interval that captures the population mean with absolute certainty would be $(0, +\infty)$ kg. Such a wide interval is completely uninformative for providing an plausible range of values for $\mu$.

**3.** The `stats.ttest_1samp()` command can be used to calculate confidence intervals. It requires a value for `popmean`, the null hypothesis mean, but that value does not affect the interval. For example, the command to calculate a 95% confidence interval for `height` in `yrbss_complete` is

```python
stats.ttest_1samp(yrbss_complete["height"], popmean=0).confidence_interval(0.95)
```

Output:

```text
ConfidenceInterval(low=np.float64(1.689411163542561), high=np.float64(1.6930707507590528))
```

**a)** Calculate a 95% confidence interval for mean weight using `stats.ttest_1samp()`. 
    
The answer will differ slightly from the one in Question 1 because `scipy` calculates confidence intervals using a critical value from the $t$ distribution rather than from the standard normal distribution; the $t$ distribution will be introduced in Unit 5.

> [!success]- Answer
> The confidence interval is (62.80, 76.45) kg.
>
> ```python
> stats.ttest_1samp(yrbss_sample["weight"], popmean=0).confidence_interval(0.95)
> ```
>
> Output:
>
> ```text
> ConfidenceInterval(low=np.float64(62.80801934034417), high=np.float64(76.44798065965584))
> ```

**b)** Examine the effect of larger sample sizes on the confidence interval by re-running the code for sample sizes of 50, 100, and 300. Describe your observations.

> [!success]- Answer
> As the sample size increases, the confidence intervals become more narrow. The interval with sample size 300 is about 4 kg wide and provides a fairly precise estimate. In comparison, the interval with sample size 30 was about 11 kg wide. Intuitively, one would expect that having more data from the population allows for a more precise estimate of the population parameter. This effect can also be predicted by examining the formula for $m$, the margin of error; as $n$ increases, the margin of error decreases since the denominator $\sqrt{n}$ increases.

```python
# set parameters
sample_size = 50

# choose rows at random
rng = book_rng(5011)
sample_rows = rng.choice(len(yrbss_complete), size=sample_size, replace=False)
yrbss_sample = yrbss_complete.iloc[sample_rows]

# calculate the confidence interval
stats.ttest_1samp(yrbss_sample["weight"], popmean=0).confidence_interval(0.95)
```

Output:

```text
ConfidenceInterval(low=np.float64(63.59813990201355), high=np.float64(74.09826009798643))
```

> [!success]- Code
> ```python
> # set parameters
> sample_size = 100
>
> # choose rows at random
> rng = book_rng(5011)
> sample_rows = rng.choice(len(yrbss_complete), size=sample_size, replace=False)
> yrbss_sample = yrbss_complete.iloc[sample_rows]
>
> # calculate the confidence interval
> stats.ttest_1samp(yrbss_sample["weight"], popmean=0).confidence_interval(0.95)
> ```
>
> Output:
>
> ```text
> ConfidenceInterval(low=np.float64(63.2382621202658), high=np.float64(70.25753787973423))
> ```
>
> ```python
> # set parameters
> sample_size = 300
>
> # choose rows at random
> rng = book_rng(5011)
> sample_rows = rng.choice(len(yrbss_complete), size=sample_size, replace=False)
> yrbss_sample = yrbss_complete.iloc[sample_rows]
>
> # calculate the confidence interval
> stats.ttest_1samp(yrbss_sample["weight"], popmean=0).confidence_interval(0.95)
> ```
>
> Output:
>
> ```text
> ConfidenceInterval(low=np.float64(66.89920267826291), high=np.float64(71.18906398840376))
> ```

### The interpretation of "confidence"

**4.** The method discussed for computing an $x\%$ confidence interval will produce an interval that $x$ times out of 100 (on average) contains the population mean.

**a)** Consider the individuals in `yrbss_complete` as the target population. Calculate the population mean weight, $\mu_{weight}$.

> [!success]- Answer
> The population mean weight $\mu_{weight}$ for `yrbss_complete` is 67.91 kg.
>
> ```python
> yrbss_complete["weight"].mean()
> ```
>
> Output:
>
> ```text
> np.float64(67.9065029016615)
> ```

**b)** Does the 95% interval calculated in part b) of Question 3 for $n = 100$ contain $\mu_{weight}$?

> [!success]- Answer
> Yes, the interval (63.24, 70.26) kg contains $\mu_{weight}$.

**5.** Run the following code to take 1,000 random samples of size 100 from `yrbss_complete`. For each sample, the code calculates mean weight for participants in the sample and stores the value in the array `sample_means`. The margin of error $m$ is calculated according to the defined confidence level and stored in the array `m`. The logical variable `contains_mu` records `True` if a confidence interval contains $\mu_{weight}$ and `False` otherwise.

```python
# set parameters
sample_size = 100
conf_level = 0.95
replicates = 1000

# set the seed for pseudo-random sampling
rng = book_rng(2017)

# create empty arrays to store results
sample_means = np.empty(replicates)
m = np.empty(replicates)

# calculate sample means and margins of error
z_star = stats.norm.ppf(1 - (1 - conf_level) / 2)
for k in range(replicates):
    sample_rows = rng.choice(len(yrbss_complete), size=sample_size, replace=False)
    weights = yrbss_complete["weight"].iloc[sample_rows]
    sample_means[k] = weights.mean()
    m[k] = z_star * (weights.std() / np.sqrt(sample_size))

# define lower and upper bounds of the confidence intervals
ci_lb = sample_means - m
ci_ub = sample_means + m

# does the interval contain mu?
mu = yrbss_complete["weight"].mean()
contains_mu = (ci_lb < mu) & (ci_ub > mu)
pd.Series(contains_mu).value_counts()
```

Output:

```text
True     945
False     55
Name: count, dtype: int64
```

**a)** How many intervals contain the population mean $\mu_{weight}$?

> [!success]- Answer
> 945 intervals contained $\mu_{weight}$.

**b)** Re-run the simulation with confidence levels of 0.90 and 0.99. What happens to the number of intervals that contain $\mu_{weight}$?

> [!success]- Answer
> When the confidence level is decreased to 0.90, 89.8% of the intervals contain $\mu$. When the confidence level is increased to 0.99, 98.9% of the intervals contain $\mu$.
>
> ```python
> # set parameters
> sample_size = 100
> conf_level = 0.90
> replicates = 1000
>
> # set the seed for pseudo-random sampling
> rng = book_rng(2017)
>
> # create empty arrays to store results
> sample_means = np.empty(replicates)
> m = np.empty(replicates)
>
> # calculate sample means and margins of error
> z_star = stats.norm.ppf(1 - (1 - conf_level) / 2)
> for k in range(replicates):
>     sample_rows = rng.choice(len(yrbss_complete), size=sample_size, replace=False)
>     weights = yrbss_complete["weight"].iloc[sample_rows]
>     sample_means[k] = weights.mean()
>     m[k] = z_star * (weights.std() / np.sqrt(sample_size))
>
> # define lower and upper bounds of the confidence intervals
> ci_lb = sample_means - m
> ci_ub = sample_means + m
>
> # does the interval contain mu?
> mu = yrbss_complete["weight"].mean()
> contains_mu = (ci_lb < mu) & (ci_ub > mu)
> pd.Series(contains_mu).value_counts()
> ```
>
> Output:
>
> ```text
> True     898
> False    102
> Name: count, dtype: int64
> ```
>
> ```python
> # set parameters
> sample_size = 100
> conf_level = 0.99
> replicates = 1000
>
> # set the seed for pseudo-random sampling
> rng = book_rng(2017)
>
> # create empty arrays to store results
> sample_means = np.empty(replicates)
> m = np.empty(replicates)
>
> # calculate sample means and margins of error
> z_star = stats.norm.ppf(1 - (1 - conf_level) / 2)
> for k in range(replicates):
>     sample_rows = rng.choice(len(yrbss_complete), size=sample_size, replace=False)
>     weights = yrbss_complete["weight"].iloc[sample_rows]
>     sample_means[k] = weights.mean()
>     m[k] = z_star * (weights.std() / np.sqrt(sample_size))
>
> # define lower and upper bounds of the confidence intervals
> ci_lb = sample_means - m
> ci_ub = sample_means + m
>
> # does the interval contain mu?
> mu = yrbss_complete["weight"].mean()
> contains_mu = (ci_lb < mu) & (ci_ub > mu)
> pd.Series(contains_mu).value_counts()
> ```
>
> Output:
>
> ```text
> True     989
> False     11
> Name: count, dtype: int64
> ```

**c)** What is a disadvantage associated with using an interval that gives a more precise estimate of the parameter; e.g., a 90% interval rather than a 95% interval?

> [!success]- Answer
> A more precise interval is less likely to contain the population parameter.

**d)** From what you have observed in this lab about the relationship between an interval estimate $(\overline{x} \pm m)$ and the population mean ($\mu$), evaluate the following statement:
    
"The 95% confidence interval as calculated from the 13,572 sampled high school students in the 2013 YRBSS survey is (67.61, 68.20) kg. It is possible to definitively conclude that this interval contains the mean weight of the 21.2 million high school students in the US in 2013."

> [!success]- Answer
> It is impossible to know with absolute certainty whether the confidence interval computed from the sample actually contains the population parameter $\mu$. At most, we can conclude with 95% confidence that the interval (67.61, 68.20) kg contains the population mean weight of the 21.2 million high school students in the US in 2013. Due to sampling variability, a sample may contain extreme values such that a confidence interval calculated from the sample data does not contain the population parameter.
>
> ```python
> stats.ttest_1samp(yrbss["weight"].dropna(), popmean=0).confidence_interval(0.95)
> ```
>
> Output:
>
> ```text
> ConfidenceInterval(low=np.float64(67.61117287675935), high=np.float64(68.20183292656364))
> ```

---

[← Lab 1: Sampling Variability](4-1_sampling_variability.md) · [All labs](labs.md) · [Lab 3: Hypothesis Testing →](4-3_hypothesis_testing.md)
