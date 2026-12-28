# Distributions Related to Bernoulli Trials

[← Lab 2: Distributions: Normal and Poisson](3-2_normal_poisson.md) · [All labs](labs.md) · [Lab 4: Distributions for Pairs of Random Variables →](3-4_distributions_pairs.md)

*Chapter 3: Distributions of random variables*

**Topics:** Geometric distribution; Negative binomial distribution; Hypergeometric distribution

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

This lab discusses other distributions derived from a series of repeated Bernoulli trials: the geometric, negative binomial, and hypergeometric distributions. The simulations in this lab require additional control structures: `while` loops, including the `while True` form.

The material in this lab corresponds to Section 3.5 of *OpenIntro Biostatistics*.

### Geometric distribution

Let $X$ represent the number of trials required to obtain a success in a series of independent Bernoulli trials, including the (last) successful trial. If the probability of success in one trial is $p$ and the probability of failure is $1 - p$, then the probability of obtaining the first success in the $k^{th}$ trial is given by

$$P(X = k) = (1-p)^{k-1} p .$$

For a geometric random variable, $E(X) = \frac{1}{p}$ and $Var(X) = \frac{1-p}{p^2}$.

The other convention for defining the geometric distribution models the number of failures required to obtain the first success; i.e., the number of failures until the first success.
Formally, let $Y$ be the number of failures until the first success. $Y = X - 1$, where $Y$ can take on values $\{0, 1, 2, \dots \}$ and $X$ can take on values $\{1, 2, 3, \dots\}$. (For reference, $E(Y) = \frac{1-p}{p}$ and $Var(Y) = \frac{1-p}{p^2}$.) 

The text, the labs, and `scipy` all use the former convention, so the number of trials can be passed directly to `stats.geom.pmf()` and `stats.geom.cdf()`. Other software, including R, uses the latter.

The following code shows how to calculate $P(X = 5)$, $P(X \leq 5)$, and $P(X > 5)$ for $X \sim \text{Geom}(0.35)$, where $X$ includes the successful trial.

```python
print(stats.geom.pmf(5, 0.35))  # P(X = 5)
print(stats.geom.cdf(5, 0.35))  # P(X <= 5)
print(stats.geom.sf(5, 0.35))  # P(X > 5)
```

Output:

```text
0.06247718750000001
0.8839709375
0.11602906250000003
```

The following code shows how to simulate a geometric random variable for a given success probability $p$ and number of replicates.

```python
# GEOMETRIC RANDOM VARIABLE SIMULATION

# define parameters
p = ...
replicates = ...

# create an empty array to store results
trials_for_first_success = np.empty(replicates, dtype=int)

# set the seed for pseudo-random sampling
rng = book_rng(2018)

# simulate the experiment
for k in range(replicates):
    trial_number = 1

    while True:
        outcome_individual = rng.choice([0, 1], p=[1 - p, p])

        if outcome_individual == 0:
            trial_number = trial_number + 1
        else:
            trials_for_first_success[k] = trial_number
            break

# view the results
trials_for_first_success
```

> [!success]- Code
> ```python
> # GEOMETRIC RANDOM VARIABLE SIMULATION
>
> # define parameters
> p = 0.35
> replicates = 10
>
> # create an empty array to store results
> trials_for_first_success = np.empty(replicates, dtype=int)
>
> # set the seed for pseudo-random sampling
> rng = book_rng(2018)
>
> # simulate the experiment
> for k in range(replicates):
>     trial_number = 1
>
>     while True:
>         outcome_individual = rng.choice([0, 1], p=[1 - p, p])
>
>         if outcome_individual == 0:
>             trial_number = trial_number + 1
>         else:
>             trials_for_first_success[k] = trial_number
>             break
>
> # view the results
> trials_for_first_success
> ```
>
> Output:
>
> ```text
> array([9, 3, 1, 1, 1, 4, 1, 5, 3, 4])
> ```

**1.**  This question uses the scenario in Example 3.38 of the text. In the Milgram shock experiments, the probability of a person refusing to give the most severe shock is $p = 0.35$. Suppose that participants are tested one at a time until one person refuses.

Run a simulation with 10 replicates, with seed set to `2018`.

There are several layers to the simulation code. The outer layer with the `for` loop replicates the experiment, just as in simulations shown in previous labs. The sampling is nested within a `while True` loop, which will run indefinitely until it encounters the `break` statement. The `while True` loop contains an `if-else` statement that contains the `break` statement.
    

**a)** Explain the code used to generate `outcome_individual`.

> [!success]- Answer
> The variable `outcome_individual` contains either a `0` or `1`, sampled with probabilities $1 - p$ and $p$, respectively. A `1` represents a successful trial and a `0` represents an unsuccessful trial.

**b)** The `if-else` statement is closely related to the `if` statement and has the basic structure `if condition:` with statement 1 indented below, then `else:` with statement 2 indented below. If the condition is satisfied, the first statement is carried out; else, the second statement is carried out.
    
Examine the condition in the `if-else` statement and explain how the condition specifies when statement 1 should be carried out versus statement 2. In the context of the experiment, is statement 1 or statement 2 carried out when a success occurs?

> [!success]- Answer
> The condition specifies that when `outcome_individual` is `0`, statement 1 should be carried out; i.e., when a failure occurs, statement 1 is carried out. Thus, when a success occurs, statement 2 is executed.

**c)** The variable `trial_number` keeps track of how many trials have occurred in the current replicate. The variable is set at `1` at the beginning of the loop.
    
Why is `trial_number` only recorded in `trials_for_first_success` (at position `k`) when `outcome_individual` is not `0`?

> [!success]- Answer
> If `outcome_individual` is `0`, then a success has not yet occurred in the series of trials (for a particular replicate). It is only when the success has occurred that `trial_number` reflects the number of trials required to observe a first success.

**d)** Why is a `while True` loop necessary to model the geometric distribution but not the binomial distribution?

> [!success]- Answer
> The number of trials is not fixed with the geometric distribution, which requires the simulation to continue indefinitely until a condition is met. In binomial sampling, the number of trials is fixed.

**e)** In which of these 10 replicates did the first participant to refuse to administer the most severe shock?

> [!success]- Answer
> In replicates 3, 4, 5, and 7, the first participant refused to administer the most severe shock.
>
> ```python
> np.flatnonzero(trials_for_first_success == 1) + 1  # add 1 because positions start at 0
> ```
>
> Output:
>
> ```text
> array([3, 4, 5, 7])
> ```

**f)** Set the number of replicates to 10,000 and re-run the simulation. What is the estimated probability that the first success occurs within the first four participants tested?

> [!success]- Answer
> The estimated probability that the first success occurs within the first four participants is 0.817.
>
> ```python
> # define parameters
> p = 0.35
> replicates = 10000
>
> # create an empty array to store results
> trials_for_first_success = np.empty(replicates, dtype=int)
>
> # set the seed for pseudo-random sampling
> rng = book_rng(2018)
>
> # simulate the experiment
> for k in range(replicates):
>     trial_number = 1
>
>     while True:
>         outcome_individual = rng.choice([0, 1], p=[1 - p, p])
>
>         if outcome_individual == 0:
>             trial_number = trial_number + 1
>         else:
>             trials_for_first_success[k] = trial_number
>             break
> ```
>
> ```python
> print(pd.Series(trials_for_first_success).value_counts().sort_index())
> print((trials_for_first_success <= 4).sum() / replicates)
> ```
>
> Output:
>
> ```text
> 1     3438
> 2     2302
> 3     1502
> 4      925
> 5      613
> 6      417
> 7      291
> 8      176
> 9      128
> 10      73
> 11      51
> 12      27
> 13      20
> 14      11
> 15      10
> 16       9
> 17       3
> 19       1
> 20       1
> 21       1
> 23       1
> Name: count, dtype: int64
> 0.8167
> ```

**g)** Use `stats.geom.cdf()` to calculate the probability estimated in part f).

> [!success]- Answer
> The probability of the first success occuring within the first four participants tested is 0.821.
>
> ```python
> stats.geom.cdf(4, 0.35)
> ```
>
> Output:
>
> ```text
> np.float64(0.82149375)
> ```

**2.** When patients receive blood transfusions, it is critical that the blood type of the donor is compatible with the patients, or else an immune system response will be triggered. For example, a patient with Type O- blood can only receive Type O- blood, but a patient with Type O+ blood can receive either Type O+ blood or Type O-. Furthermore, if a blood donor and recipient are of the same ethnic background, the chance of an adverse reaction may be reduced. 

According to data collected from blood donors, 0.37 of white, non-Hispanic donors are Type O+ and 0.08 are Type O-. For the following questions, assume that only white, non-Hispanic donors are being tested.

**a)** On average, how many donors would need to be randomly sampled for a Type O+ donor to be identified? With what standard deviation?

> [!success]- Answer
> On average, 2.70 (about 3) donors would need to be randomly sampled for a Type O+ donor to be identified, with standard deviation 2.15.
>
> ```python
> p = 0.37
>
> mean = 1 / p
> print(mean)
>
> variance = (1 - p) / p**2
> sd = np.sqrt(variance)
> print(sd)
> ```
>
> Output:
>
> ```text
> 2.7027027027027026
> 2.1452037657280467
> ```

**b)** What is the probability that 4 donors must be sampled to identify a Type O+ donor?

> [!success]- Answer
> The probability that 4 donors must be sampled to identify a Type O+ donor is 0.093.
>
> ```python
> stats.geom.pmf(4, 0.37)
> ```
>
> Output:
>
> ```text
> np.float64(0.09251739)
> ```

**c)** What is the probability that more than 4 donors must be sampled to identify a Type O+ donor?

> [!success]- Answer
> The probability that more than 4 donors must be sampled to identify a Type O+ donor is 0.158.
>
> ```python
> stats.geom.sf(4, 0.37)
> ```
>
> Output:
>
> ```text
> np.float64(0.15752961000000001)
> ```

**d)** What is the probability of the first Type O- donor being found within the first 4 people?

> [!success]- Answer
> The probability of the first Type O- donor being found within the first 4 people is 0.284.
>
> ```python
> stats.geom.cdf(4, 0.08)
> ```
>
> Output:
>
> ```text
> np.float64(0.28360704)
> ```

**e)** What is the probability that fewer than 4 donors must be tested before a Type O- donor is found?

> [!success]- Answer
> The probability that fewer than 4 donors must be tested before a Type O- donor is found is 0.221.
>
> ```python
> stats.geom.cdf(3, 0.08)
> ```
>
> Output:
>
> ```text
> np.float64(0.22131199999999998)
> ```

### Negative binomial distribution

The negative binomial distribution is a generalization of the geometric distribution. While the geometric distribution describes the probability of observing the first success on the $k^{th}$ trial, the negative binomial describes the probability of observing the $r^{th}$ success on the $k^{th}$ trial.

Let $X$ represent the number of trials required to obtain $r$ successes in a series of independent Bernoulli trials, including the last (successful) trial. If the probability of success in one trial is $p$ and the probability of failure is $1 - p$, then the probability of obtaining the $r^{th}$ success in the $k^{th}$ trial is given by

$$P(X = k) = {k -1 \choose r - 1}p^r (1 - p)^{k-r}.$$

For a negative binomial random variable, $E(X) = \frac{r}{p}$ and $Var(X) = \frac{r(1-p)}{p^2}$.

Just as with the geometric distribution, the negative binomial is alternatively defined as the number of failures before the $r^{th}$ success. Formally, let $Y$ be the number of failures until the first success. $Y = X - r$, where $Y$ can take on values $\{0, 1, 2, \dots \}$ and $X$ can take on values $\{r, r + 1, r + 2, \dots \}$.

`scipy` calculates negative binomial probabilities using the latter definition, so pass the number of failures. The following code shows how to calculate $P(X = 5)$, $P(X \leq 5)$, and $P(X > 5)$ for $X \sim \text{NB}(4, 0.8)$.

```python
# nbinom counts failures: 5 trials with 4 successes is 1 failure
print(stats.nbinom.pmf(5 - 4, 4, 0.8))  # P(X = 5)
print(stats.nbinom.cdf(5 - 4, 4, 0.8))  # P(X <= 5)
print(stats.nbinom.sf(5 - 4, 4, 0.8))  # P(X > 5)
```

Output:

```text
0.32768000000000014
0.7372800000000002
0.2627199999999999
```

The following code shows how to simulate a negative binomial random variable for a given success probability $p$, number of successes $r$, and number of replicates.

```python
# NEGATIVE BINOMIAL RANDOM VARIABLE SIMULATION

# define parameters
p = ...
r = ...
replicates = ...

# create an empty array to store results
trials_for_rth_success = np.empty(replicates, dtype=int)

# set the seed for pseudo-random sampling
rng = book_rng(2018)

# simulate the experiment
for k in range(replicates):
    trial_number = 0
    successes = 0

    while successes < r:
        outcome_individual = rng.choice([0, 1], p=[1 - p, p])

        if outcome_individual == 1:
            successes = successes + 1

        trial_number = trial_number + 1

    trials_for_rth_success[k] = trial_number

# view the results
trials_for_rth_success
```

> [!success]- Code
> ```python
> # NEGATIVE BINOMIAL RANDOM VARIABLE SIMULATION
>
> # define parameters
> p = 0.35
> r = 4
> replicates = 20
>
> # create an empty array to store results
> trials_for_rth_success = np.empty(replicates, dtype=int)
>
> # set the seed for pseudo-random sampling
> rng = book_rng(2018)
>
> # simulate the experiment
> for k in range(replicates):
>     trial_number = 0
>     successes = 0
>
>     while successes < r:
>         outcome_individual = rng.choice([0, 1], p=[1 - p, p])
>
>         if outcome_individual == 1:
>             successes = successes + 1
>
>         trial_number = trial_number + 1
>
>     trials_for_rth_success[k] = trial_number
>
> # view the results
> trials_for_rth_success
> ```
>
> Output:
>
> ```text
> array([14, 11, 16, 13, 13, 20, 12, 16, 13,  6, 14,  8, 10,  6, 11, 10,  5,
>        12, 14, 13])
> ```

**3.** In the Milgram shock experiments, what is the probability that five participants must be tested in order to observe four participants who refuse to administer the most severe shock? In other words, what is the probability of a fourth success on the fifth trial?

Run a simulation with 20 replicates, with seed set to `2018`.
    
This simulation nests the sampling within a `while` loop, which will run until the specified condition is no longer satisfied. The `while` loop contains an `if` statement that keeps track of the number of successes that have been observed.
    

**a)** The variable `successes` keeps track of how many successes have occurred in the current replicate. The variable is set to `0` at the beginning of the loop.
    
Explain what happens when the condition of the `if` statement is satisfied.

> [!success]- Answer
> When the condition of the `if` statement is satisfied, then `1` is added to `successes`.

**b)** Is a `1` added to `trial_number` only when a success occurs?

> [!success]- Answer
> No, the line adding `1` to `trial_number` is outside of the `if` statement and will occur regardless of whether a success occurs.

**c)** What is the condition required for the `while` loop to continue running?

> [!success]- Answer
> The `while` loop runs as long as `successes` is less than `r`, where `r` is specified at the beginning of the simulation.

**d)** In the first of these 20 replicates, how many trials did it take to observe four successes?

> [!success]- Answer
> In the first of these 20 replicates, it took 14 trials to observe four successes.
>
> ```python
> trials_for_rth_success[0]
> ```
>
> Output:
>
> ```text
> np.int64(14)
> ```

**e)** Set the number of replicates to 1,000 and re-run the simulation. What is the estimated probability that five participants must be tested in order to observe four who refuse to administer the most severe shock?

> [!success]- Answer
> The estimated probability that five participants must be tested in order to observe four who refuse to administer the most severe shock is 0.034.
>
> ```python
> # NEGATIVE BINOMIAL RANDOM VARIABLE SIMULATION
>
> # define parameters
> p = 0.35
> r = 4
> replicates = 1000
>
> # create an empty array to store results
> trials_for_rth_success = np.empty(replicates, dtype=int)
>
> # set the seed for pseudo-random sampling
> rng = book_rng(2018)
>
> # simulate the experiment
> for k in range(replicates):
>     trial_number = 0
>     successes = 0
>
>     while successes < r:
>         outcome_individual = rng.choice([0, 1], p=[1 - p, p])
>
>         if outcome_individual == 1:
>             successes = successes + 1
>
>         trial_number = trial_number + 1
>
>     trials_for_rth_success[k] = trial_number
>
> # view the results
> trials_for_rth_success
> ```
>
> Output:
>
> ```text
> array([14, 11, 16, 13, 13, 20, 12, 16, 13,  6, 14,  8, 10,  6, 11, 10,  5,
>        12, 14, 13, 21, 13, 10, 12, 14, 16, 10,  7, 15,  9, 11, 11,  6,  9,
>         6, 13, 11,  5, 12,  9, 11,  7, 12,  7,  6,  5, 14, 13,  9, 11, 13,
>        14, 14,  9, 10, 16,  9,  9, 12, 15, 14,  7, 10, 11, 18,  9, 11, 22,
>         6, 10, 25,  8, 15, 14,  9, 10,  9, 19, 12,  7, 11, 16, 12, 19, 13,
>        12, 11, 12, 11,  7,  6,  9,  8, 10, 13,  4, 20, 18, 10, 13, 11, 20,
>        14, 14, 12,  6, 12, 23, 11, 15, 19, 12,  9, 12, 13, 11,  8, 22, 10,
>         6,  9, 11, 14, 12, 11,  6,  8,  9,  9,  8, 10, 13, 21,  6,  8, 16,
>        19, 16,  5, 13, 16, 13,  9,  8,  7, 13, 10,  8, 12,  9, 15, 13, 20,
>        10, 16, 15, 14, 11,  8,  7, 19, 10,  7,  6, 11,  4, 13, 10, 10,  9,
>        18,  8,  5, 12, 18, 12, 16,  6, 18, 11, 16, 14, 25,  9, 13, 15, 10,
>        14, 18,  6,  9,  9, 12,  9,  8, 12, 21,  6,  9, 10, 11, 19,  7, 12,
>        14, 13, 13, 15,  7,  7,  9, 17, 25, 27, 12,  7, 11, 19,  7, 11, 12,
>         5, 12,  5,  8, 14,  6, 12,  7,  7, 18, 11, 13, 14, 10,  5,  5, 15,
>         7, 17, 14, 12, 21,  6,  8, 10, 10,  6,  7, 15, 10, 14, 12, 21,  7,
>        20, 16, 10, 13, 14,  6, 13, 20,  9, 15,  6,  9, 16,  9, 17, 20,  9,
>        16, 14, 15, 17, 13, 10,  9, 10, 10, 14, 14, 15,  6,  6,  8,  8,  7,
>         6, 19,  9, 11, 12,  8, 11,  9, 14, 16,  6,  8, 21, 12, 23, 18, 16,
>         9, 17, 13, 18, 10,  9, 11, 12, 17, 12, 15, 15,  9,  9, 19,  7,  5,
>        11,  6, 18, 22, 10, 12,  9,  6, 12, 10, 20,  8, 11,  9, 16, 14, 14,
>        16,  7,  8, 21, 13,  8,  6, 14, 10, 15, 22, 18, 12, 11,  7, 10, 12,
>        11,  6, 17, 14,  5, 14,  9, 15,  9, 14, 21,  8,  6, 17, 13, 11, 11,
>        15, 13,  6,  6, 12, 11, 17,  9,  9, 24,  6,  9, 19,  9,  7, 13, 13,
>        14, 10, 18, 16,  5, 12, 10,  9,  6,  8,  9, 16,  7,  6, 11,  7, 21,
>        22, 19, 12, 15,  7, 13, 10, 11, 16, 11, 26, 10, 18, 13, 12, 13, 14,
>         9, 16,  7, 15, 17,  6, 18, 11, 18, 16,  8,  6, 11, 12, 18,  5,  7,
>         5, 17,  8, 11, 24, 10,  9,  8, 13, 10, 15, 13,  5,  9, 15,  9, 12,
>        12, 13,  7,  4,  7, 17,  9, 10, 10, 13, 17, 13,  8,  8,  6,  9, 14,
>        14, 13,  9,  7,  9,  6,  9,  7,  9, 15, 13, 15, 17, 11, 17, 16,  9,
>         9,  8, 12, 10, 12, 14, 22, 19,  8, 12, 14, 13, 15, 15,  6,  5,  8,
>         9, 14, 20, 14, 12, 10,  7, 16, 19, 15,  7, 13,  5,  6,  6, 11, 19,
>        12, 15, 12, 19,  5, 12,  9,  5,  7, 15, 14, 15, 20,  4,  9,  4,  8,
>        10, 29, 22, 14,  7, 12, 17, 14, 18,  8,  8, 11,  9,  7, 25, 10,  8,
>        14,  9,  8,  6, 10,  9, 18, 10, 14, 23,  8, 16,  8, 14, 14,  5, 15,
>        12, 19,  9,  8, 23, 13, 12,  7, 10, 13, 11, 14,  6, 10,  5,  5, 11,
>         7,  7, 13, 32, 12, 14, 11, 12, 15, 11,  7, 12,  9,  6,  9, 11, 12,
>        10,  7, 16, 16,  8, 10, 11, 12,  6, 10,  7, 22, 17,  9, 12, 14,  8,
>        20,  5, 18,  9,  9, 10,  8, 25,  6,  9, 12,  9, 10, 12, 14, 12, 13,
>         8, 17, 11,  9,  9,  7,  7,  6, 10,  8, 17, 17,  8,  6,  9, 16, 11,
>         9,  9,  4, 10, 14,  7,  8, 13, 18, 10, 13, 10, 12,  9,  8,  7,  5,
>         7, 18, 14, 16, 15, 12, 13,  8, 10,  9,  6,  5,  8, 13, 12, 15,  6,
>        13, 13, 25, 12, 18, 15,  8,  5, 10,  8, 15, 20,  9,  8, 11, 14, 11,
>         8, 12, 14, 13,  7,  7, 16, 13,  8, 10, 12, 12,  9,  9, 10, 15, 10,
>        12,  7, 11, 20, 13, 20, 13, 10, 15, 10,  8,  7, 16,  7,  8, 23, 19,
>        24,  7, 13, 10, 22,  7, 12, 14, 13, 18, 10, 13, 15,  9, 10, 13, 14,
>        15, 22,  8, 11, 12,  8, 15,  5, 24,  6, 10, 13, 12,  8,  8,  8,  8,
>         8, 27, 11,  8, 11, 21, 13,  6,  9, 12, 12, 11,  8,  6, 15,  7,  7,
>        10,  8, 16, 14,  9,  8,  6, 15,  9,  6, 12,  5,  9,  8, 34,  8,  6,
>        11, 11, 16,  7,  6, 10,  9,  5, 22, 10,  8,  6,  9, 19, 17,  7,  9,
>         9,  7, 12, 11,  4, 11, 17, 10, 17, 11,  6, 19, 11,  6, 10, 12,  7,
>        16, 12,  7, 12, 16, 21,  7, 14,  8, 11, 12,  6, 22,  8, 12,  7, 13,
>        11,  4, 11, 13, 12, 10, 15, 12, 10,  7, 11, 10, 12, 13, 11, 11, 29,
>        13,  9,  9, 10, 15, 11, 11, 10, 11, 11, 10, 10, 11,  8, 10,  5, 11,
>        18, 22, 10,  8, 15, 11, 11, 12, 20, 13, 11, 26,  9,  9, 13,  5, 15,
>        27, 14, 23, 12, 18,  8, 18,  9, 17, 12,  5, 13,  7, 14, 10,  8, 12,
>         5, 15, 17, 12,  6, 13,  9, 13, 16, 11, 15,  9, 14,  9,  6,  6,  9,
>        14, 14, 16,  9, 13, 22,  9,  9, 11, 14, 15,  8,  8, 13, 25, 13, 10,
>        11, 13, 17, 17,  5, 18, 13,  9, 14, 12, 10,  8,  7, 13, 27,  8,  6,
>        11,  7,  7, 10, 12, 15, 13, 10, 10,  6, 10,  7, 17,  8])
> ```
>
> ```python
> print(pd.Series(trials_for_rth_success).value_counts().sort_index())
> print((trials_for_rth_success == 5).sum() / replicates)
> ```
>
> Output:
>
> ```text
> 4       8
> 5      34
> 6      66
> 7      71
> 8      81
> 9     103
> 10     89
> 11     83
> 12     91
> 13     79
> 14     65
> 15     51
> 16     38
> 17     28
> 18     27
> 19     19
> 20     15
> 21     11
> 22     14
> 23      6
> 24      4
> 25      7
> 26      2
> 27      4
> 29      2
> 32      1
> 34      1
> Name: count, dtype: int64
> 0.034
> ```

**f)** Use `stats.nbinom.cdf()` to calculate the probability estimated in part e).

> [!success]- Answer
> The probability estimated in part e) is 0.054.
>
> ```python
> stats.nbinom.cdf(5 - 4, 4, 0.35)
> ```
>
> Output:
>
> ```text
> np.float64(0.05402249999999999)
> ```

**4.** Cilantro leaves are widely used in many world cuisines. While some people enjoy it, others claim that it has a soapy, pungent aroma. A recent study conducted on participants of European ancestry identified a genetic variant that is associated with soapy-taste detection. In the initial questionnaire, 1,994 respondents out of 14,604 reported that they thought cilantro tasted like soap. Suppose that participants are randomly selected one by one.

**a)** Find the probability that the first soapy-taste detector is the fourth person selected.

> [!success]- Answer
> The probability that the first soapy-taste detector is the fourth person selected is 0.0879. This can be calculated using either the negative binomial distribution or the geometric, since the negative binomial simplifies to the geometric for $r = 1$.
>
> ```python
> print(stats.nbinom.pmf(4 - 1, 1, 1994 / 14604))
> print(stats.geom.pmf(4, 1994 / 14604))
> ```
>
> Output:
>
> ```text
> 0.08789883450537476
> 0.08789883450537475
> ```

**b)** Find the probability that the second soapy-taste detector is identified before ten people are tested.

> [!success]- Answer
> The probability that the second soapy-taste detector is identified before ten people are tested is 0.405.
>
> ```python
> stats.nbinom.cdf(10 - 2, 2, 1994 / 14604)
> ```
>
> Output:
>
> ```text
> np.float64(0.40534027006620904)
> ```

**c)** Find the probability that no more than two people out of ten are soapy-taste detectors.

> [!success]- Answer
> The probability that no more than two people out of ten are soapy-taste detectors is 0.854. Note that this is a binomial probability, since the number of trials is fixed.
>
> ```python
> stats.binom.cdf(2, 10, 1994 / 14604)
> ```
>
> Output:
>
> ```text
> np.float64(0.8538777991971247)
> ```

**d)** What is the probability that two soapy-taste detectors are identified from testing ten people?

> [!success]- Answer
> The probability that two soapy-taste detectors are identified from testing ten people is 0.259. This is also a binomial probability.
>
> ```python
> stats.binom.pmf(2, 10, 1994 / 14604)
> ```
>
> Output:
>
> ```text
> np.float64(0.2592180692633339)
> ```

**e)** Calculate the mean and standard deviation of the number of people that must be tested if the goal is to identify two soapy-taste detectors.

> [!success]- Answer
> The mean and standard deviation of a negative binomial random variable with $r = 2$ and $p = 1994/14604$ are 14.65 and 9.62, respectively.
>
> ```python
> r = 2
> p = 1994 / 14604
>
> mean = r / p
> print(mean)
>
> variance = (r * (1 - p)) / p**2
> sd = np.sqrt(variance)
> print(sd)
> ```
>
> Output:
>
> ```text
> 14.647943831494484
> 9.624613520231042
> ```

### Hypergeometric distribution

Let $X$ represent the number of successes in a series of repeated Bernoulli trials, where sampling is done without replacement. Suppose that in the population of size $N$, there are $m$ total successes. The probability of observing exactly $k$ successes in a sample of size $n$ (i.e., $n$ dependent trials) is given by 

$$P(X = k) = \dfrac{{m \choose k} {N - m \choose n-k}}{{N \choose n}}.$$

For a hypergeometric random variable, $E(X) = np$ and $Var(X) = np(1-p)\frac{N-n}{N-1}$, where $p = m/N$.

Hypergeometric probabilities are calculated in Python with the use of `stats.hypergeom.pmf()` and `stats.hypergeom.cdf()`. The following code shows how to calculate $P(X = 5)$, $P(X \leq 5)$, and $P(X > 5)$ for $X \sim \text{HGeom}(10, 15, 8)$, where $m = 10$, $N - m = 15$, and $n = 8$.

```python
# hypergeom takes k, then the population size, the successes in it, and the number sampled
print(stats.hypergeom.pmf(5, 25, 10, 8))  # P(X = 5)
print(stats.hypergeom.cdf(5, 25, 10, 8))  # P(X <= 5)
print(stats.hypergeom.sf(5, 25, 10, 8))  # P(X > 5)
```

Output:

```text
0.10601206573746619
0.977907218639484
0.02209278136051591
```

The following code shows how to simulate a hypergeometric random variable for a given population size $N$, total number of successes $m$, and sample size $n$.

```python
# HYPERGEOMETRIC RANDOM VARIABLE SIMULATION

# define parameters
N = ...
m = ...
n = ...
replicates = ...

# create an empty array to store results
outcomes = np.empty(replicates, dtype=int)

# set the seed for pseudo-random sampling
rng = book_rng(2018)

# simulate the experiment
population = [0] * (N - m) + [1] * m
for k in range(replicates):
    outcome_replicate = rng.choice(population, size=n, replace=False)
    outcomes[k] = outcome_replicate.sum()
```

> [!success]- Code
> ```python
> # HYPERGEOMETRIC RANDOM VARIABLE SIMULATION
>
> # define parameters
> N = 450
> m = 100
> n = 50
> replicates = 1000
>
> # create an empty array to store results
> outcomes = np.empty(replicates, dtype=int)
>
> # set the seed for pseudo-random sampling
> rng = book_rng(2018)
>
> # simulate the experiment
> population = [0] * (N - m) + [1] * m
> for k in range(replicates):
>     outcome_replicate = rng.choice(population, size=n, replace=False)
>     outcomes[k] = outcome_replicate.sum()
> ```

**5.** Section 3.5.3 in *OI Biostat* introduces the capture-recapture method as an example of the hypergeometric distribution. There are $N$ deer in a population, with $m$ deer that are initially captured and marked. The hypergeometric distribution models the probability of observing $k$ marked deer (i.e., recaptured deer) in a sample of size $n$ . 

Suppose there are 450 deer in a population. Last year, 100 deer were captured and marked.
    

**a)** Use simulation to estimate the probability of observing more than 15 marked deer in a sample of size 50.

> [!success]- Answer
> The estimated probability of observing more than 15 marked deer in a sample of size 50 is 0.065.
>
> ```python
> print(pd.Series(outcomes).value_counts().sort_index())
> print((outcomes > 15).sum() / replicates)
> ```
>
> Output:
>
> ```text
> 3       2
> 4       4
> 5      16
> 6      22
> 7      50
> 8      80
> 9     102
> 10    152
> 11    135
> 12    136
> 13    120
> 14     71
> 15     48
> 16     37
> 17     13
> 18      6
> 19      4
> 20      1
> 21      1
> Name: count, dtype: int64
> 0.062
> ```

**b)** Examine the code used to generate `outcome_replicate`. How does this differ from the code used to simulate binomial sampling?

> [!success]- Answer
> The `rng.choice()` command is run with `replace=False`. The sample is drawn from an array of several `0`'s and `1`'s, where there are $N - m$ `0`'s and $m$ `1`'s. It is not necessary to specify a probability array, since by default Python will draw from the remaining elements with equal probability.

**c)** Use simulation to estimate the probability of observing more than 15 marked deer in a sample of size 50 if the deer are sampled with replacement.

> [!success]- Answer
> The estimated probability of observing more than 15 marked deer in a sample of size 50 if the deer are sampled with replacement is 0.073.
>
> ```python
> # define parameters
> N = 450
> m = 100
> n = 50
> p = m / N
> replicates = 1000
>
> # create an empty array to store results
> outcomes = np.empty(replicates, dtype=int)
>
> # set the seed for pseudo-random sampling
> rng = book_rng(2018)
>
> # simulate the experiment, sampling with replacement
> for k in range(replicates):
>     outcome_replicate = rng.choice([0, 1], size=n, p=[1 - p, p])
>     outcomes[k] = outcome_replicate.sum()
>
> (outcomes > 15).sum() / replicates
> ```
>
> Output:
>
> ```text
> np.float64(0.073)
> ```

**6.** Recall that in a questionnaire, 1,994 respondents out of 14,604 reported that they thought cilantro tasted like soap. Suppose a random sample of 150 individuals are selected for further study.

**a)** What is the mean and variance of the number of people sampled that are soapy-taste detectors?

> [!success]- Answer
> The mean and variance of the number of people sampled that are soapy-taste detectors are 20.48 and 17.50, respectively.
>
> ```python
> N = 14604
> n = 150
> p = 1994 / 14604
>
> mean = n * p
> print(mean)
>
> variance = n * p * (1 - p) * ((N - n) / (N - 1))
> print(variance)
> ```
>
> Output:
>
> ```text
> 20.480690221857024
> 17.503859401239623
> ```

**b)** Calculate the probability that 20 of the people sampled are soapy-taste detectors.

> [!success]- Answer
> The probability that 20 of the people sampled are soapy-taste detectors is 0.0953.
>
> ```python
> stats.hypergeom.pmf(20, 14604, 1994, 150)
> ```
>
> Output:
>
> ```text
> np.float64(0.09526515237811135)
> ```

**c)** Calculate the probability that 20 or more of the people sampled are soapy-taste detectors.

> [!success]- Answer
> The probability that 20 or more of the people sampled are soapy-taste detectors is 0.582.
>
> ```python
> stats.hypergeom.sf(19, 14604, 1994, 150)
> ```
>
> Output:
>
> ```text
> np.float64(0.5820394790981538)
> ```

**d)** Suppose that the 150 individuals were sampled with replacement. What is the probability of selecting 20 soapy-taste detectors?

> [!success]- Answer
> The probability of selecting 20 soapy-taste detectors is 0.0948.
>
> ```python
> stats.binom.pmf(20, 150, 1994 / 14604)
> ```
>
> Output:
>
> ```text
> np.float64(0.09479083092562933)
> ```

**e)** Compare the answers from part b) and part d). Explain why the answers are essentially identical.

> [!success]- Answer
> With a large sample size, sampling with replacement is highly unlikely to result in any particular individual being sampled again. In this case, the hypergeometric and binomial distributions will produce equal probabilities.

---

[← Lab 2: Distributions: Normal and Poisson](3-2_normal_poisson.md) · [All labs](labs.md) · [Lab 4: Distributions for Pairs of Random Variables →](3-4_distributions_pairs.md)
