# Introduction to Probability

[← Lab notes](2-0_lab_notes.md) · [All labs](labs.md) · [Lab 2: Conditional Probability →](2-2_conditional_probability.md)

*Chapter 2: Probability*

**Topics:** Defining probability; Rules of probability; Simulation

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

Probabilities for events can be calculated via simulation by simply repeating an experiment a large number of times and then counting the number of times the event of interest occurs. According to the Law of Large Numbers, as the number of repetitions increase, the proportion $\hat{p}_n$ of occurrences converges to the probability $p$ of that event (where $n$ is the number of repetitions). 

The material in this lab corresponds to Section 2.1 of *OpenIntro Biostatistics*.

### Introduction

Suppose that a biased coin is tossed 5 times; the coin is weighted such that the probability of obtaining a heads is 0.6. What is the probability of obtaining exactly 3 heads?

Before writing the code for a simulation to estimate probability, it is helpful to clearly define the experiment and event of interest. In this case, the experiment is tossing a biased coin 5 times and the event of interest is observing exactly 3 heads. 

**1.** The following code illustrates the use of the `rng.choice()` command to simulate the result for one set of 5 coin tosses.

```python
# define parameters
prob_heads = ...
number_tosses = ...

# simulate the coin tosses
rng = np.random.default_rng()
outcomes = rng.choice([0, 1], size=number_tosses, p=[1 - prob_heads, prob_heads])

# view the results
print(outcomes)

# store the results as a single number
total_heads = outcomes.sum()
total_heads
```

> [!success]- Code
> ```python
> # define parameters
> prob_heads = 0.6
> number_tosses = 5
>
> # simulate the coin tosses
> rng = np.random.default_rng()
> outcomes = rng.choice([0, 1], size=number_tosses, p=[1 - prob_heads, prob_heads])
>
> # view the results
> print(outcomes)
>
> # store the results as a single number
> total_heads = outcomes.sum()
> total_heads
> ```
>
> Output:
>
> ```text
> [1 1 0 1 0]
> np.int64(3)
> ```

**a)** Using the information given about the experiment, set the parameters for `prob_heads` and `number_tosses` and run the code.

**b)** To generate `outcomes`, the `rng.choice()` command draws from the values `0` and `1` with probabilites corresponding to those specified by the argument `p`. Which number corresponds to heads, and which corresponds to tails?

> [!success]- Answer
> The number `0` corresponds to tails and `1` corresponds to heads. This information comes from the structure of the arrays used in the `rng.choice()` command; the elements in `[0, 1]` are sampled with probabilities `[1 - prob_heads, prob_heads]`, respectively.

**c)** Why is it important to sample with replacement?

> [!success]- Answer
> There are only two numbers being sampled from: `0` and `1`. From a coding perspective, sampling without replacement would only allow for two coin tosses, since the array contains only two elements. From a statistical perspective, sampling with replacement allows any coin to have the outcome `0` (tails) or `1` (heads), even if another coin was observed to be heads or tails; i.e., sampling with replacement allows the coin tosses to be independent.

**d)** What is the advantage of representing the outcomes with the values `0` and `1`, rather than with letters like "T" and "H"?

> [!success]- Answer
> Representing the outcomes with `0` and `1` allows for the use of `.sum()` to return the number of heads. Note that `.sum()` can also be used if the outcomes are represented with letters, by first testing for a letter: `(outcomes == "H").sum()`.

**e)** Run the code again to simulate another set of 5 coin tosses. Is it reasonable to expect that the results might differ from the first set of tosses? Explain your answer.

> [!success]- Answer
> Yes, it is reasonable to expect that the number of heads in a set 5 coin tosses will not always be the same, even as the probability of a single heads remains constant. The inherent randomness makes it possible to observe anywhere between 0 and 5 heads (inclusive) in any set of 5 tosses.

**2.** The following code uses a `for` loop to repeat (i.e., replicate) the experiment and record the results of each replicate. The term `k` is an index, used to keep track of each iteration of the loop; think of it as similar to the index of summation $k$ (or $i$) in sigma notation ($\sum_{k = 1}^n$). The value `num_replicates` is set to 50, specifying that the experiment is to be repeated 50 times.

The command `book_rng()` is used to draw a reproducible random sample; i.e., re-running the code will produce the same set of outcomes.

```python
# define parameters
prob_heads = 0.6
number_tosses = 5
number_replicates = 50

# create an empty array to store outcomes
outcomes = np.empty(number_replicates, dtype=int)

# set the seed for a pseudo-random sample
rng = book_rng(2018)

# simulate the coin tosses
for k in range(number_replicates):
    outcomes_replicate = rng.choice([0, 1], size=number_tosses, p=[1 - prob_heads, prob_heads])
    outcomes[k] = outcomes_replicate.sum()

# view the results
print(outcomes)
print(pd.Series(outcomes).value_counts().sort_index())

heads_3 = outcomes == 3
print(pd.Series(heads_3).value_counts())
```

Output:

```text
[5 3 1 2 4 4 4 4 2 3 3 3 4 3 4 4 4 3 3 2 4 4 2 3 3 3 2 3 3 2 4 3 3 1 3 2 2
 5 0 2 3 3 3 4 3 4 4 3 5 4]
0     1
1     2
2     9
3    20
4    15
5     3
Name: count, dtype: int64
False    30
True     20
Name: count, dtype: int64
```

**a)** The parameters of the experiment have already been filled in; the probability of heads remains 0.6 and the number of tosses is set to 5. This code repeats the experiment 50 times, as specified by `number_replicates`. Run the code.

**b)** How many heads were observed in the fourth replicate of the experiment? Hint: look at `outcomes`.

> [!success]- Answer
> In the fourth replicate of the experiment, 2 heads were observed.
>
> ```python
> outcomes[3]  # counting starts at 0
> ```
>
> Output:
>
> ```text
> np.int64(2)
> ```

**c)** Out of the 50 replicates, how often were exactly 3 heads observed in a single experiment?

> [!success]- Answer
> Out of the 50 replicates, exactly 3 heads were observed in 20 of the replicates.

**d)** From the tabled results of the simulation, calculate an estimate of the probability of observing exactly 3 heads when the biased coin is tossed 5 times.

> [!success]- Answer
> The estimate of the probability is 20/50 = 0.40.

**e)** Re-run the simulation with 10,000 replicates of the experiment; calculate a new estimate of the probability of observing exactly 3 heads when the biased coin is tossed 5 times.

> [!success]- Answer
> The new estimate of the probability is 3521/10000 = 0.352.
>
> ```python
> # define parameters
> prob_heads = 0.6
> number_tosses = 5
> number_replicates = 10000
>
> # create an empty array to store outcomes
> outcomes = np.empty(number_replicates, dtype=int)
>
> # set the seed for a pseudo-random sample
> rng = book_rng(2018)
>
> # simulate the coin tosses
> for k in range(number_replicates):
>     outcomes_replicate = rng.choice([0, 1], size=number_tosses, p=[1 - prob_heads, prob_heads])
>     outcomes[k] = outcomes_replicate.sum()
>
> # view the results
> heads_3 = outcomes == 3
> pd.Series(heads_3).value_counts()
> ```
>
> Output:
>
> ```text
> False    6479
> True     3521
> Name: count, dtype: int64
> ```

**f)** Using the laws of probability, calculate the exact probability of observing exactly 3 heads when the biased coin is tossed 5 times.

> [!success]- Answer
> There are 10 ways that exactly 3 heads can occur when a coin is tossed 5 times: TTHHH, HTTHH, HHTTH, HHHTT, THTHH, THHTH, THHHT, HTHHT, HTHTH, HHTHT. Each sequence represents a disjoint outcome, so the addition rule can be used. In this case, the probability of each disjoint outcome is equal. The exact probability of observing exactly 3 heads when a coin is tossed 5 times is $10 \times (0.60)^3(0.40)^2 = 0.346.$
>
> ```python
> prob_heads = 0.6
> 10 * prob_heads**3 * (1 - prob_heads) ** 2
> ```
>
> Output:
>
> ```text
> 0.3456
> ```

**g)** How do the values calculated in parts d) and e) compare to the value calculated in part f)? Of the two values derived from simulation, why can the one calculated from 1,000 replicates be considered more reliable?

> [!success]- Answer
> From algebraic methods, the probability is 0.346. The value obtained from 50 replicates is 0.40, while the value obtained from 10,000 replicates is 0.352. The answer from part e) is very close to the exact number from part f). Increasing the number of replicates increases the likelihood that the estimated probability is close to the exact probability found from the algebraic method.

### Mandatory Drug Testing

The simulation framework illustrated in the previous section can easily be adapted for other scenarios that may seem more complicated than coin tossing. The drug testing scenario examined in this section appears in *OI Biostat* as Example 2.30.

Mandatory drug testing in the workplace is common practice for certain professions, such as air traffic controllers and transportation workers. A false positive in a drug screening test occurs when the test incorrectly indicates that a screened person is an illegal drug user. Suppose a mandatory drug test has a false positive rate of 1.2% (i.e., has probability 0.012 of indicating that an employee is using illegal drugs when that is not the case). Given 150 employees who are in reality drug free, what is the probability that at least one will (falsely) test positive? Assume that the outcome of one drug test has no effect on the others.    
    

**3.** Calculate the probability using an algebraic approach.

> [!success]- Answer
> First, note that the complement of at least 1 person testing positive is that no one tests positive (i.e., all employees test negative). The multiplication rule can then be used to calculate the probability of 150 negative tests: $1 - (0.988)^{150} = 1 - 0.16 = 0.84$.
>
> ```python
> prob_false_positive = 0.012
> prob_true_negative = 1 - prob_false_positive
> 1 - prob_true_negative**150
> ```
>
> Output:
>
> ```text
> 0.8364909903287938
> ```

**4.** Calculate an estimate of the probability via simulation.

**a)** Before writing the code to run repeated simulations, it is helpful to first think about the problem structure and how to model one run of the experiment with the `rng.choice()` command. 

**i.** What are the two possible outcomes when a person is tested?

> [!success]- Answer
> A person can either test positive or negative. In this scenario, since all employees are drug-free, the positive results are false positives and the negative results are true negatives.

**ii.** What are the associated probabilites of the possible outcomes?

> [!success]- Answer
> The probability of a false positive result is 0.012 and the probability of a true negative is $1 - 0.012 = 0.988$.

**iii.** Describe a reasonable way to represent the two possible outcomes with values `0` and `1`.

> [!success]- Answer
> Since it is of interest to identify the number of employees that test positive, it is convenient to represent positive results with `1` and negative results with `0`.

**b)** Simulate the results for one set of 150 tests. Use `book_rng()` so that the results are reproducible. Was there at least one employee who tested positive?

```python
# define parameters
prob_false_positive = ...
number_employees = ...

# simulate the tests
rng = book_rng(2018)
results = ...

# view the results
print(pd.Series(results).value_counts())
print(results.sum())
```

> [!success]- Answer
> Yes, there was at least one employee who tested positive. In this set of tests, two employees tested positive.
>
> ```python
> # define parameters
> prob_false_positive = 0.012
> number_employees = 150
>
> # simulate the tests
> rng = book_rng(2018)
> results = rng.choice([0, 1], size=number_employees, p=[1 - prob_false_positive, prob_false_positive])
>
> # view the results
> print(pd.Series(results).value_counts())
> print(results.sum())
> ```
>
> Output:
>
> ```text
> 0    148
> 1      2
> Name: count, dtype: int64
> 2
> ```

**c)** Based on 100,000 replicates, estimate the probability that at least one employee tests positive out of 150 drug-free employees.

```python
# define parameters
prob_false_positive = ...
number_employees = ...
number_replicates = ...

# create an empty array to store results
results = np.empty(number_replicates, dtype=int)

# set the seed
rng = book_rng(2018)

# simulate the tests
for k in range(number_replicates):
    results_replicate = ...
    results[k] = results_replicate.sum()

# view the results
print(pd.Series(results).value_counts().sort_index())

at_least_1_pos = ...
print(pd.Series(at_least_1_pos).value_counts())
```

> [!success]- Answer
> The estimated probability that at least one employee tests positive out of 150 drug-free employees is $83,718/100,000 = 0.837.$
>
> ```python
> # define parameters
> prob_false_positive = 0.012
> number_employees = 150
> number_replicates = 100000
>
> # create an empty array to store results
> results = np.empty(number_replicates, dtype=int)
>
> # set the seed
> rng = book_rng(2018)
>
> # simulate the tests
> for k in range(number_replicates):
>     results_replicate = rng.choice([0, 1], size=number_employees,
>                                    p=[1 - prob_false_positive, prob_false_positive])
>     results[k] = results_replicate.sum()
>
> # view the results
> print(pd.Series(results).value_counts().sort_index())
>
> at_least_1_pos = results >= 1
> print(pd.Series(at_least_1_pos).value_counts())
> ```
>
> Output:
>
> ```text
> 0     16282
> 1     29847
> 2     27015
> 3     16201
> 4      7183
> 5      2524
> 6       720
> 7       169
> 8        49
> 9         7
> 10        3
> Name: count, dtype: int64
> True     83718
> False    16282
> Name: count, dtype: int64
> ```

### Mammograms

**5.** The specificity of a diagnostic test refers to the probability that a test is negative in the absence of disease. Mammograms have a specificity of 95% for detecting breast cancer.

**a)** Define the relationship between the specificity of a test and the probability of a false positive.

> [!success]- Answer
> The specificity of a test is the probability of a true negative result. A true negative is the complement of a false positive. Thus, the specificity of a test equals 1 minus the probability of a false positive.

**b)** Suppose a clinic conducts approximately 50 mammograms in a week. Use simulation to calculate the probability that no more than 1 woman will test positive if none of the women have breast cancer.

> [!success]- Answer
> The probability that no more than 1 woman will test positive if none of the women have breast cancer is 0.28.
>
> ```python
> # define parameters
> specificity = 0.95
> number_women = 50
> number_replicates = 100000
>
> # create an empty array to store results
> results = np.empty(number_replicates, dtype=int)
>
> # set the seed
> rng = book_rng(2018)
>
> # simulate the tests
> for k in range(number_replicates):
>     results_replicate = rng.choice([0, 1], size=number_women, p=[specificity, 1 - specificity])
>     results[k] = results_replicate.sum()
>
> # view the results
> print(pd.Series(results).value_counts().sort_index())
>
> at_most_1_pos = results <= 1
> print(pd.Series(at_most_1_pos).value_counts())
> ```
>
> Output:
>
> ```text
> 0      7858
> 1     20162
> 2     26036
> 3     21929
> 4     13560
> 5      6716
> 6      2568
> 7       855
> 8       237
> 9        66
> 10       11
> 11        2
> Name: count, dtype: int64
> False    71980
> True     28020
> Name: count, dtype: int64
> ```

**c)** Re-calculate the probability described in a) if the probability of a false positive result is 0.01.

### Mammograms

```python
# define parameters
prob_false_positive = 0.012
number_employees = 150
number_replicates = 100000

# create an empty array to store results
results = np.empty(number_replicates, dtype=int)

# set the seed
rng = book_rng(2018)

# simulate the tests
for k in range(number_replicates):
    results_replicate = rng.choice([0, 1], size=number_employees,
                                   p=[1 - prob_false_positive, prob_false_positive])
    results[k] = results_replicate.sum()

# view the results
print(pd.Series(results).value_counts().sort_index())

at_least_1_pos = results >= 1
print(pd.Series(at_least_1_pos).value_counts())
```

```python
# define parameters
specificity = 0.95
number_women = 50
number_replicates = 100000

# create an empty array to store results
results = np.empty(number_replicates, dtype=int)

# set the seed
rng = book_rng(2018)

# simulate the tests
for k in range(number_replicates):
    results_replicate = rng.choice([0, 1], size=number_women, p=[specificity, 1 - specificity])
    results[k] = results_replicate.sum()

# view the results
print(pd.Series(results).value_counts().sort_index())

at_most_1_pos = results <= 1
print(pd.Series(at_most_1_pos).value_counts())
```

> [!success]- Answer
> With the probability of a false positive result at 0.01 (i.e., specificity of 0.99), the probability that no more than 1 woman will test positive if none of the women have breast cancer is 0.91.
>
> ```python
> # define parameters
> specificity = 0.99
> number_women = 50
> number_replicates = 100000
>
> # create an empty array to store results
> results = np.empty(number_replicates, dtype=int)
>
> # set the seed
> rng = book_rng(2018)
>
> # simulate the tests
> for k in range(number_replicates):
>     results_replicate = rng.choice([0, 1], size=number_women, p=[specificity, 1 - specificity])
>     results[k] = results_replicate.sum()
>
> # view the results
> print(pd.Series(results).value_counts().sort_index())
>
> at_most_1_pos = results <= 1
> print(pd.Series(at_most_1_pos).value_counts())
> ```
>
> Output:
>
> ```text
> 0    60643
> 1    30515
> 2     7470
> 3     1203
> 4      158
> 5       11
> Name: count, dtype: int64
> True     91158
> False     8842
> Name: count, dtype: int64
> ```

---

[← Lab notes](2-0_lab_notes.md) · [All labs](labs.md) · [Lab 2: Conditional Probability →](2-2_conditional_probability.md)
