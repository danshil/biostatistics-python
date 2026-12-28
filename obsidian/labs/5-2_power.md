# Statistical Power

[← Lab 1: Two-Sample Tests](5-1_two_sample.md) · [All labs](labs.md) · [Lab 3: Analysis of Variance (ANOVA) →](5-3_anova.md)

*Chapter 5: Inference for numerical data*

**Topics:** Controlling Type I error; Controlling Type II error; Power and sample size calculations

> [!example]- Setup code
> Run this first. `labkit.py` comes with the notebooks.
>
> ```python
> import matplotlib.pyplot as plt
> import numpy as np
> import pandas as pd
> from scipy import stats
> from statsmodels.stats.power import TTestIndPower
>
> from labkit import book_rng, load_data, plot_style
>
> plot_style()
> ```

Most studies are done to establish evidence in favor of an alternative hypothesis. The **power** of a statistical test is the probability that the test will reject the null hypothesis when the alternative hypothesis is true. Power depends on the hypothesized difference between two population means ($|\mu_1 - \mu_2|$), the population standard deviation of each group ($\sigma_1$, $\sigma_2$), and the sample size of each group ($n_1$, $n_2$). Usually, a study team can only control sample size.

The power of a test can be expressed as $P$(reject $H_0$|$H_A$ is true) = $1 - \beta$, where $\beta$ is the probability of making a Type II error (failing to reject $H_0$ when $H_A$ is true). Recall that the significance level of a test, $\alpha$, is the probability of making a Type I error (rejecting $H_0$ when $H_0$ is true).

|  | **Result of test** |  |
| :-- | :-- | :-- |
| **State of nature** | **Reject $H_0$** | **Fail to reject $H_0$** |
|  | Type I error, | No error, |
| $H_0$ is true | probability = $\alpha$ | probability = $1 - \alpha$ |
|  | (false positive) | (true negative) |
|  | No error, | Type II error, |
| $H_A$ is true | probability = $1 - \beta$ | probability = $\beta$ |
|  | (true positive) | (false negative) |

This lab uses simulation to explore how Type I and Type II error are controlled, and examines factors influencing the power of a statistical test. The last section introduces the formulas for power and sample size calculations in the two-group setting.

The material in this lab corresponds to Section 5.4 of *OpenIntro Biostatistics*.

### Introduction

Suppose a pharmaceutical company has developed a new drug for lowering blood pressure and is planning a clinical trial to test the drug's effectiveness. Participants are randomized to one of two treatments, either a currently accepted medication or the new drug. At the end of the study, a hypothesis test will be conducted to assess whether there is evidence that the new drug performs better than the standard medication. 

The following sections examine simulations performed under two scenarios: 1) the null hypothesis is true, and there is no difference in population mean blood pressure between the two groups, or 2) the alternative hypothesis is true, and there is a difference in population mean blood pressure between the two groups. For clinical trial data, it is standard practice to test the two-sided alternative. 

Note that for this setting, there is no actual population of individuals taking the new drug (since the drug is not yet available on the market). Regardless, the observations on the participants assigned to take the new drug are treated as if they are a random sample from a hypothetical population.

### Controlling Type I error

Suppose that the null hypothesis $H_0: \mu_{treatment} = \mu_{control}$ is true. Let the mean systolic blood pressure in both groups be 140 mm Hg, with standard deviation of 10 mm Hg; assume that blood pressures are normally distributed.

**1.** Run the following code to simulate blood pressure values for 50 individuals in the control group and 50 individuals in the treatment group, stored in the arrays `control` and `treatment`. 

The `rng.normal()` function draws `size` random numbers from a normal distribution with a given mean and standard deviation.

```python
# set the parameters
control_mean = 140
treatment_mean = 140
control_sigma = treatment_sigma = 10
control_n = treatment_n = 50
alpha = 0.05

# set the seed
rng = book_rng(2018)

# simulate the data
control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)

# conduct the test
```

> [!success]- Code
> ```python
> # set the parameters
> control_mean = 140
> treatment_mean = 140
> control_sigma = treatment_sigma = 10
> control_n = treatment_n = 50
> alpha = 0.05
>
> # set the seed
> rng = book_rng(2018)
>
> # simulate the data
> control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
> treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
>
> # conduct the test
> stats.ttest_ind(control, treatment, equal_var=False)
> ```
>
> Output:
>
> ```text
> TtestResult(statistic=np.float64(-1.0018702496001992), pvalue=np.float64(0.31888824576486147), df=np.float64(97.42167397444119))
> ```

**a)** Calculate $\overline{x}$ and $s$ for `control` and `treatment` to confirm that the simulated values seem plausible given the specified parameters for $\mu$ and $\sigma$. Would you expect $\overline{x}$ and $s$ to be exactly the same as the parameter values? Why or why not?

> [!success]- Answer
> For the control group, $\overline{x} = 139.20$, $s = 9.74$. For the treatment group, $\overline{x} = 141.23$, $s = 10.52$. The sample summary statistics are quite similar to the parameter values, as expected; since only 50 values are drawn from each distribution, it is to be expected that the sample summary statistics are not exactly equal to the parameter values.
>
> ```python
> print(control.mean(), control.std(ddof=1))
> print(treatment.mean(), treatment.std(ddof=1))
> ```
>
> Output:
>
> ```text
> 139.19648954035472 9.73706649453662
> 141.22734931537227 10.518550366389409
> ```

**b)** Using `stats.ttest_ind()`, conduct a two-sided test of the null hypothesis from the simulated data. Summarize your conclusions.

> [!success]- Answer
> The $p$-value is 0.32, which is greater than $\alpha = 0.05$. There is insufficient evidence to reject the null hypothesis that the mean blood pressure in the treatment and control groups are the same.

**2.** Run the following code to repeat the simulation 1,000 times. With each iteration, the code draws a new set of control and treatment values, conducts the two-sample $t$-test, and records the $p$-value. The logical array `reject` records whether the $p$-value for a particular iteration was significant at $\alpha$ (i.e., less than or equal to $\alpha$).

```python
# set the parameters
control_mean = 140
treatment_mean = 140
control_sigma = treatment_sigma = 10
control_n = treatment_n = 50
alpha = 0.05
replicates = 1000

# set the seed
rng = book_rng(2018)

# create an empty array to store p-values
p_values = np.empty(replicates)

# simulate the data and conduct the tests
for k in range(replicates):
    control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
    treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
    p_values[k] = stats.ttest_ind(control, treatment, equal_var=False).pvalue

# view the results
reject = p_values <= alpha
pd.Series(reject).value_counts()
```

Output:

```text
False    947
True      53
Name: count, dtype: int64
```

**a)** With 50 individuals in each group, what percentage of tests result in the (incorrect) conclusion that the two population means are different?

> [!success]- Answer
> With 50 individuals in each group, $53/1000 = 0.053$ of the tests result in the incorrect conclusion that the two population means are different.

**b)** Does Type I error rate change with sample size? Modify the simulation code to assess sample sizes of 100, 1,000, and 10,000.

> [!success]- Answer
> The percentage of incorrect rejections remains constant, around the $\alpha$ level of 0.05. Increasing sample size does not result in a clear upwards or downwards trend. Type I error does not change with sample size; Type I error is completely determined by the choice of $\alpha$, where $H_0$ is only rejected when a $p$-value is smaller than $\alpha$.
>
> ```python
> # set the parameters
> control_mean = 140
> treatment_mean = 140
> control_sigma = treatment_sigma = 10
> control_n = treatment_n = 100
> alpha = 0.05
> replicates = 1000
>
> # set the seed
> rng = book_rng(2018)
>
> # create an empty array to store p-values
> p_values = np.empty(replicates)
>
> # simulate the data and conduct the tests
> for k in range(replicates):
>     control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
>     treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
>     p_values[k] = stats.ttest_ind(control, treatment, equal_var=False).pvalue
>
> # view the results
> reject = p_values <= alpha
> pd.Series(reject).value_counts()
> ```
>
> Output:
>
> ```text
> False    944
> True      56
> Name: count, dtype: int64
> ```
>
> ```python
> # set the parameters
> control_mean = 140
> treatment_mean = 140
> control_sigma = treatment_sigma = 10
> control_n = treatment_n = 1000
> alpha = 0.05
> replicates = 1000
>
> # set the seed
> rng = book_rng(2018)
>
> # create an empty array to store p-values
> p_values = np.empty(replicates)
>
> # simulate the data and conduct the tests
> for k in range(replicates):
>     control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
>     treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
>     p_values[k] = stats.ttest_ind(control, treatment, equal_var=False).pvalue
>
> # view the results
> reject = p_values <= alpha
> pd.Series(reject).value_counts()
> ```
>
> Output:
>
> ```text
> False    956
> True      44
> Name: count, dtype: int64
> ```
>
> ```python
> # set the parameters
> control_mean = 140
> treatment_mean = 140
> control_sigma = treatment_sigma = 10
> control_n = treatment_n = 10000
> alpha = 0.05
> replicates = 1000
>
> # set the seed
> rng = book_rng(2018)
>
> # create an empty array to store p-values
> p_values = np.empty(replicates)
>
> # simulate the data and conduct the tests
> for k in range(replicates):
>     control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
>     treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
>     p_values[k] = stats.ttest_ind(control, treatment, equal_var=False).pvalue
>
> # view the results
> reject = p_values <= alpha
> pd.Series(reject).value_counts()
> ```
>
> Output:
>
> ```text
> False    951
> True      49
> Name: count, dtype: int64
> ```

### Controlling Type II error

Now, suppose that the alternative hypothesis $H_A: \mu_{treatment} \neq \mu_{control}$ is true. Let the mean systolic blood pressure be 140 mm Hg in the control group and 138 mm Hg in the treatment group.

**3.** Run the code shown below to simulate blood pressure values for 25 individuals in the control group and 25 individuals in the treatment group.

```python
# set the parameters
control_mean = 140
treatment_mean = 138
control_sigma = treatment_sigma = 10
control_n = treatment_n = 25
alpha = 0.05

# set the seed
rng = book_rng(2018)

# simulate the data
control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)

# conduct the test
```

> [!success]- Code
> ```python
> # set the parameters
> control_mean = 140
> treatment_mean = 138
> control_sigma = treatment_sigma = 10
> control_n = treatment_n = 25
> alpha = 0.05
>
> # set the seed
> rng = book_rng(2018)
>
> # simulate the data
> control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
> treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
>
> # conduct the test
> stats.ttest_ind(control, treatment, equal_var=False)
> ```
>
> Output:
>
> ```text
> TtestResult(statistic=np.float64(1.157210777619723), pvalue=np.float64(0.2531320985222856), df=np.float64(46.21832988332609))
> ```

**a)** Conduct a two-sided test of the null hypothesis from the simulated data. What is the conclusion of the test?

> [!success]- Answer
> Since $p = 0.25$, which is greater than $\alpha$, there is insufficient evidence to reject the null hypothesis.

**b)** Is the conclusion from part a) correct?

> [!success]- Answer
> The conclusion from part a) is not correct, since the observations are drawn from normal distributions with different means: 140 mmHg in the control population and 138 mmHg in the treatment population.

**4.** *Power and Sample Size*. Run the code shown below to repeat the simulation 1,000 times.

```python
# set the parameters
control_mean = 140
treatment_mean = 138
control_sigma = treatment_sigma = 10
control_n = treatment_n = 25
alpha = 0.05
replicates = 1000

# set the seed
rng = book_rng(2018)

# create an empty array to store p-values
p_values = np.empty(replicates)

# simulate the data and conduct the tests
for k in range(replicates):
    control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
    treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
    p_values[k] = stats.ttest_ind(control, treatment, equal_var=False).pvalue

# view the results
reject = p_values <= alpha
pd.Series(reject).value_counts()
```

Output:

```text
False    885
True     115
Name: count, dtype: int64
```

**a)** With 25 individuals in each group, how many tests result in the incorrect conclusion that the two population means are not different?

> [!success]- Answer
> With 25 individuals in each group, 885 of the tests result in the incorrect conclusion that the two population means are not different.

**b)** Estimate the power of the two-sample test when each group has $n = 25$, $\sigma= 10$, and $\mu_{treatment} - \mu_{control} = -2$ mm Hg. Recall that power refers to the probability of rejecting $H_0$ when $H_A$ is true.

> [!success]- Answer
> The power of the test is estimated to be $115/1000 = 0.115$.

**c)** How does power change with increasing sample size? Estimate the power of the test as $n$ changes to 50, 100, 200, and 300 (leaving all other parameters the same).

> [!success]- Answer
> As sample size increases from 50 to 300 (per group), power increases to about 15.5%, 30.8%, 50.2%, and 66.7%.
>
> ```python
> # set the parameters
> control_mean = 140
> treatment_mean = 138
> control_sigma = treatment_sigma = 10
> control_n = treatment_n = 50
> alpha = 0.05
> replicates = 1000
>
> # set the seed
> rng = book_rng(2018)
>
> # create an empty array to store p-values
> p_values = np.empty(replicates)
>
> # simulate the data and conduct the tests
> for k in range(replicates):
>     control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
>     treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
>     p_values[k] = stats.ttest_ind(control, treatment, equal_var=False).pvalue
>
> # view the results
> reject = p_values <= alpha
> pd.Series(reject).value_counts()
> ```
>
> Output:
>
> ```text
> False    845
> True     155
> Name: count, dtype: int64
> ```
>
> ```python
> # set the parameters
> control_mean = 140
> treatment_mean = 138
> control_sigma = treatment_sigma = 10
> control_n = treatment_n = 100
> alpha = 0.05
> replicates = 1000
>
> # set the seed
> rng = book_rng(2018)
>
> # create an empty array to store p-values
> p_values = np.empty(replicates)
>
> # simulate the data and conduct the tests
> for k in range(replicates):
>     control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
>     treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
>     p_values[k] = stats.ttest_ind(control, treatment, equal_var=False).pvalue
>
> # view the results
> reject = p_values <= alpha
> pd.Series(reject).value_counts()
> ```
>
> Output:
>
> ```text
> False    692
> True     308
> Name: count, dtype: int64
> ```
>
> ```python
> # set the parameters
> control_mean = 140
> treatment_mean = 138
> control_sigma = treatment_sigma = 10
> control_n = treatment_n = 200
> alpha = 0.05
> replicates = 1000
>
> # set the seed
> rng = book_rng(2018)
>
> # create an empty array to store p-values
> p_values = np.empty(replicates)
>
> # simulate the data and conduct the tests
> for k in range(replicates):
>     control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
>     treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
>     p_values[k] = stats.ttest_ind(control, treatment, equal_var=False).pvalue
>
> # view the results
> reject = p_values <= alpha
> pd.Series(reject).value_counts()
> ```
>
> Output:
>
> ```text
> True     502
> False    498
> Name: count, dtype: int64
> ```
>
> ```python
> # set the parameters
> control_mean = 140
> treatment_mean = 138
> control_sigma = treatment_sigma = 10
> control_n = treatment_n = 300
> alpha = 0.05
> replicates = 1000
>
> # set the seed
> rng = book_rng(2018)
>
> # create an empty array to store p-values
> p_values = np.empty(replicates)
>
> # simulate the data and conduct the tests
> for k in range(replicates):
>     control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
>     treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
>     p_values[k] = stats.ttest_ind(control, treatment, equal_var=False).pvalue
>
> # view the results
> reject = p_values <= alpha
> pd.Series(reject).value_counts()
> ```
>
> Output:
>
> ```text
> True     667
> False    333
> Name: count, dtype: int64
> ```

**d)** Run the code shown below to create a plot of power against sample size. The code uses the command `TTestIndPower()` to calculate power; this command will be discussed later in the lab. Does power seem linear in relation to sample size?

> [!success]- Answer
> Power is not linear with relation to sample size. Power increases rapidly up until around sample size of 125, then levels off.

```python
# power for each sample size from 10 to 300, for a difference of 3 mmHg
sample_size = np.arange(10, 301)
power = TTestIndPower().power(effect_size=3 / treatment_sigma, nobs1=sample_size, alpha=0.05)

plt.plot(sample_size, power)
plt.xlabel("sample_size")
plt.ylabel("power")
plt.show()
```

![sample_size](images/lab-5-2-45.webp)

**5.** *Power and Standard Deviation*. For simplicity, this simulation assumes that the standard deviation of the treatment and control groups are equal.

```python
# set the parameters
control_mean = 140
treatment_mean = 138
control_sigma = treatment_sigma = 10
control_n = treatment_n = 25
alpha = 0.05
replicates = 1000

# set the seed
rng = book_rng(2018)

# create an empty array to store p-values
p_values = np.empty(replicates)

# simulate the data and conduct the tests
for k in range(replicates):
    control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
    treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
    p_values[k] = stats.ttest_ind(control, treatment, equal_var=False).pvalue

# view the results
reject = p_values <= alpha
pd.Series(reject).value_counts()
```

Output:

```text
False    885
True     115
Name: count, dtype: int64
```

**a)** Would you expect the probability of rejecting $H_0$ when $H_A$ is true to increase or decrease if there is more variation in the observations? (*Hint*: Consider the formula for the test statistic in the independent two-group setting.)

> [!success]- Answer
> It is reasonable to expect the probability of rejecting $H_0$ when $H_A$ is true to decrease if there is more variation in the observations. When there is more variation within groups, it is more difficult to discern whether there is a difference in the group means. From a mathematical perspective, high values of $\sigma$ increase the denominator of the test statistic; thus for some fixed difference between two group means, the test statistic value will be lower, making it more likely that $H_0$ is not rejected even if $H_A$ is true.

**b)** How does power change with increased standard deviation? Estimate the power of the test as the standard deviation within each group changes to 5, 10, 15, and 20 (leaving all other parameters the same).

> [!success]- Answer
> Power decreases as standard deviation increases: from 11.5% to 8.9%, 16.2%, and 7.9%.
>
> ```python
> # set the parameters
> control_mean = 140
> treatment_mean = 138
> control_sigma = treatment_sigma = 15
> control_n = treatment_n = 25
> alpha = 0.05
> replicates = 1000
>
> # set the seed
> rng = book_rng(2018)
>
> # create an empty array to store p-values
> p_values = np.empty(replicates)
>
> # simulate the data and conduct the tests
> for k in range(replicates):
>     control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
>     treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
>     p_values[k] = stats.ttest_ind(control, treatment, equal_var=False).pvalue
>
> # view the results
> reject = p_values <= alpha
> pd.Series(reject).value_counts()
> ```
>
> Output:
>
> ```text
> False    911
> True      89
> Name: count, dtype: int64
> ```
>
> ```python
> # set the parameters
> control_mean = 140
> treatment_mean = 138
> control_sigma = treatment_sigma = 20
> control_n = treatment_n = 25
> alpha = 0.05
> replicates = 1000
>
> # set the seed
> rng = book_rng(2018)
>
> # create an empty array to store p-values
> p_values = np.empty(replicates)
>
> # simulate the data and conduct the tests
> for k in range(replicates):
>     control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
>     treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
>     p_values[k] = stats.ttest_ind(control, treatment, equal_var=False).pvalue
>
> # view the results
> reject = p_values <= alpha
> pd.Series(reject).value_counts()
> ```
>
> Output:
>
> ```text
> False    921
> True      79
> Name: count, dtype: int64
> ```

**6.** *Power and Effect Size*. The population effect size refers to the difference between the population means, $\mu_{treatment} - \mu_{control}$. In the simulations so far, $\mu_{treatment} - \mu_{control} = 138 - 140 = -2$ mm Hg. 

In a realistic setting, the effect size is chosen to be the incremental value of the intervention that would justify changing current clinical recommendations from an existing intervention to a new one. The simulations so far mimic a setting in which researchers decide they are interested in detecting an effect on blood pressure that is 2 mm Hg or greater, when comparing the new drug to the old drug.

```python
# set the parameters
control_mean = 140
treatment_mean = 138
control_sigma = treatment_sigma = 10
control_n = treatment_n = 25
alpha = 0.05
replicates = 1000

# set the seed
rng = book_rng(2018)

# create an empty array to store p-values
p_values = np.empty(replicates)

# simulate the data and conduct the tests
for k in range(replicates):
    control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
    treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
    p_values[k] = stats.ttest_ind(control, treatment, equal_var=False).pvalue

# view the results
reject = p_values <= alpha
pd.Series(reject).value_counts()
```

Output:

```text
False    885
True     115
Name: count, dtype: int64
```

**a)** If the true difference in the group means is relatively large (e.g., 5 mm Hg), as opposed to relatively small (e.g., 1 mm Hg), would you expect the probability of rejecting $H_0$ when $H_A$ to be relatively large or relatively small?

> [!success]- Answer
> If the difference between the groups is relatively large, it is easier to detect the difference; the observed values are more likely to seem different if they come from distributions with very different means.

**b)** How does power change with effect size? Estimate the power of the test as effect size increases; change `treatment_mean` from 138 to 137, 136, and 135 (leaving all other parameters the same).

> [!success]- Answer
> As effect size increases, power increases. Power increased to 17.7%, 28.7%, and 39.7% as effect size increased by increments of 1 mmHg.
>
> ```python
> # set the parameters
> control_mean = 140
> treatment_mean = 137
> control_sigma = treatment_sigma = 10
> control_n = treatment_n = 25
> alpha = 0.05
> replicates = 1000
>
> # set the seed
> rng = book_rng(2018)
>
> # create an empty array to store p-values
> p_values = np.empty(replicates)
>
> # simulate the data and conduct the tests
> for k in range(replicates):
>     control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
>     treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
>     p_values[k] = stats.ttest_ind(control, treatment, equal_var=False).pvalue
>
> # view the results
> reject = p_values <= alpha
> pd.Series(reject).value_counts()
> ```
>
> Output:
>
> ```text
> False    823
> True     177
> Name: count, dtype: int64
> ```
>
> ```python
> # set the parameters
> control_mean = 140
> treatment_mean = 136
> control_sigma = treatment_sigma = 10
> control_n = treatment_n = 25
> alpha = 0.05
> replicates = 1000
>
> # set the seed
> rng = book_rng(2018)
>
> # create an empty array to store p-values
> p_values = np.empty(replicates)
>
> # simulate the data and conduct the tests
> for k in range(replicates):
>     control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
>     treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
>     p_values[k] = stats.ttest_ind(control, treatment, equal_var=False).pvalue
>
> # view the results
> reject = p_values <= alpha
> pd.Series(reject).value_counts()
> ```
>
> Output:
>
> ```text
> False    713
> True     287
> Name: count, dtype: int64
> ```
>
> ```python
> # set the parameters
> control_mean = 140
> treatment_mean = 135
> control_sigma = treatment_sigma = 10
> control_n = treatment_n = 25
> alpha = 0.05
> replicates = 1000
>
> # set the seed
> rng = book_rng(2018)
>
> # create an empty array to store p-values
> p_values = np.empty(replicates)
>
> # simulate the data and conduct the tests
> for k in range(replicates):
>     control = rng.normal(loc=control_mean, scale=control_sigma, size=control_n)
>     treatment = rng.normal(loc=treatment_mean, scale=treatment_sigma, size=treatment_n)
>     p_values[k] = stats.ttest_ind(control, treatment, equal_var=False).pvalue
>
> # view the results
> reject = p_values <= alpha
> pd.Series(reject).value_counts()
> ```
>
> Output:
>
> ```text
> False    603
> True     397
> Name: count, dtype: int64
> ```

### Power and sample size calculations

Section 5.4 in the text discusses how power and sample size for a study can be calculated from first principles, using fundamental ideas behind distributions and testing. In practice, power and sample size can be calculated directly from formulas. While hand calculations can provide quick estimates in the early stages of planning a study, statistical software should be the method of choice for a formal analysis.

*Calculating sample size for comparing two means*

$$n = \frac{(\sigma_1^2 + \sigma_2^2)(z_{1 - \alpha/2} + z_{1 - \beta})^2}{\Delta^2},$$

where $n$ is the number of participants in each group, $\Delta = \mu_1 - \mu_2$ is the effect size, $z_{1 - \alpha/2}$ is the point on a standard normal distribution with area $1 - \alpha/2$ to its left, and $z_{1 - \beta}$ is the point on a standard normal distribution with area $1 - \beta$ to its left. The null hypothesis of the test is $H_0: \Delta = 0$, tested against the alternative hypothesis $H_A: \Delta \neq 0$.

*Calculating power for comparing two means*

$$1 - \beta = P \left( Z < -z_{1 - \alpha/2} + \dfrac{\Delta}{\sqrt{\sigma^2_1/n + \sigma^2_2/n}} \right),$$

where $Z$ is a standard normal random variable and the study has $n$ participants in each group.

`TTestIndPower()` from the statsmodels library can both compute the power of a two-sample $t$-test (given the appropriate parameters) and determine necessary parameters (e.g., sample size) to obtain a target power. Specific instructions for using `TTestIndPower()` can be found in the lab notes for this unit and in the statsmodels documentation. The effect size is given as the difference in means divided by the standard deviation.

**7.** A pharmaceutical company has developed a new drug to lower blood pressure and is planning a clinical trial to test its effectiveness. Individuals whose systolic blood pressures are between 140 and 180 mm Hg will be recruited for the study. Based on previous published studies, it is estimated that the patients' blood pressures will be approximately symmetrically distributed, with standard deviation of about 12 mm Hg.

The participants will be randomly assigned to the new drug or a standard drug and at the end of the study their systolic blood pressures will be measured. The company expects to receive FDA approval for the drug if there is evidence at $\alpha = 0.05$ that in the general population of people with blood pressure in the same range, the drug lowers blood pressure, on average, by at least 3 mm Hg more than the standard drug.
    

**a)** How large should the study be if the company wants the power of the study to be 80%?

> [!success]- Answer
> The study should enroll at least 253 individuals per group to have a power of 80%. Note that this value differs slightly from the one in the text due to rounding of the $z$-values.

```python
# leave out nobs1 to solve for the sample size in each group
TTestIndPower().solve_power(effect_size=3 / 12, alpha=0.05, power=0.80)
```

Output:

```text
252.12750122682712
```

**b)** What would the power of the study be if 200 individuals were recruited for each group?

> [!success]- Answer
> If 200 individuals were in each group, then the power of the study would be 70%.
>
> ```python
> TTestIndPower().power(effect_size=3 / 12, nobs1=200, alpha=0.05)
> ```
>
> Output:
>
> ```text
> np.float64(0.7033333029230002)
> ```

**c)** Does $\alpha$ influence power? What would the power of the test be in part b) if $\alpha$ increased to 0.10? What if $\alpha$ decreased to 0.01?

> [!success]- Answer
> The significance level does influence power. If $\alpha$ increases, then power increases. When $\alpha$ for the test in part b) is 0.10, then the power is 80%; if $\alpha = 0.01$, then power is only 47%.
>
> Consider that increasing $\alpha$ increases the chances of rejecting the null hypothesis, since an observed difference would not need to be as extreme to constitute sufficient evidence against $H_0$; in other words, increasing $\alpha$ increases the number of "positive" tests. This necessarily increases the ability of the test to detect "true positives", resulting in more cases of rejecting $H_0$ when $H_A$ is true. Note that the likelihood of "false positives" also increases.
>
> ```python
> TTestIndPower().power(effect_size=3 / 12, nobs1=200, alpha=0.10)
> ```
>
> Output:
>
> ```text
> np.float64(0.802603135114475)
> ```
>
> ```python
> TTestIndPower().power(effect_size=3 / 12, nobs1=200, alpha=0.01)
> ```
>
> Output:
>
> ```text
> np.float64(0.465635350664153)
> ```

---

[← Lab 1: Two-Sample Tests](5-1_two_sample.md) · [All labs](labs.md) · [Lab 3: Analysis of Variance (ANOVA) →](5-3_anova.md)
