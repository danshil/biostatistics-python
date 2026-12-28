# Introduction to Random Variables

[← Lab notes](3-0_lab_notes.md) · [All labs](labs.md) · [Lab 2: Distributions: Normal and Poisson →](3-2_normal_poisson.md)

*Chapter 3: Distributions of random variables*

**Topics:** Distributions of random variables; Mean and variance of a random variable; Binomial distribution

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

A random variable numerically summarizes the possible outcomes of a random experiment. Formally, a random variable assigns numerical values to the outcomes of a random phenomenon. This lab introduces random variables by exploring the clinical trial example described at the beginning of Chapter 3 and by discussing the binomial distribution.

The material in this lab corresponds to Sections 3.1 and 3.2 of *OpenIntro Biostatistics*.

### Clinical Trial Simulation

**1.** Suppose that a clinical trial to test a new drug will be conducted on 8 patients, in which the probability of a good response to the drug is thought to be 0.15. The following code simulates the trial with 500 replicates.

```python
# define parameters
number_patients = 8
response_prob = 0.15
number_replicates = 500

# create an empty array to store results
number_responses = np.empty(number_replicates, dtype=int)

# set the seed for a pseudo-random sample
rng = book_rng(2018)

# simulate the responses
for k in range(number_replicates):
    number_responses_replicate = rng.choice([0, 1], size=number_patients,
                                            p=[1 - response_prob, response_prob])
    number_responses[k] = number_responses_replicate.sum()
```

**a)** Run the simulation and view the results (*Hint*: make a plot). Describe the distribution of the number of good responses to the drug.

> [!success]- Answer
> The distribution is right-skewed; there are very few replicates where more than 3 patients respond well to the drug. In most of the replicates, 1 patient out of 8 responds well.
>
> ```python
> counts = pd.Series(number_responses).value_counts().sort_index()
> counts.plot.bar(rot=0)
> plt.show()
>
> counts
> ```
>
> ![output of the code above](images/lab-3-1-34.webp)
>
> Output:
>
> ```text
> 0    133
> 1    209
> 2    125
> 3     26
> 4      6
> 5      1
> Name: count, dtype: int64
> ```

**b)** What value(s) for response probability would produce a left-skewed distribution? What value(s) would produce a symmetric distribution?

> [!success]- Answer
> A response probability close to 1, such as 0.85, produces a left-skewed distribution; in this case, almost all of the 8 patients would be expected to respond well to the drug.
>
> A response probability near 0.5 produces a symmetric graph. In this case, typically half of the patients would be expected to respond well to the drug.
>
> ```python
> fig, axes = plt.subplots(1, 2, figsize=(8, 3.5))
>
> for ax, response_prob in zip(axes, [0.85, 0.5]):
>     # simulate the responses for this response probability
>     rng = book_rng(2018)
>     number_responses_new = np.empty(number_replicates, dtype=int)
>     for k in range(number_replicates):
>         number_responses_replicate = rng.choice([0, 1], size=number_patients,
>                                                 p=[1 - response_prob, response_prob])
>         number_responses_new[k] = number_responses_replicate.sum()
>
>     pd.Series(number_responses_new).value_counts().sort_index().plot.bar(ax=ax, rot=0)
>     ax.set_title(f"response_prob = {response_prob}")
>
> plt.show()
> ```
>
> ![output of the code above](images/lab-3-1-35.webp)

**c)** Based on the results of the simulation, estimate the probability that 0 patients respond well to the new drug.

> [!success]- Answer
> The probability that 0 patients respond well is 133/500 = 0.266.
>
> ```python
> (number_responses == 0).sum() / number_replicates
> ```
>
> Output:
>
> ```text
> np.float64(0.266)
> ```

**d)** Let $X$ be a random variable defined as the number of patients who respond well to the experimental drug. Based on the results of the simulation, $\dots$

**i.** Construct a probability distribution for $X$.

> [!success]- Answer
> $X$ can take on values 0 through 8, inclusive.
>
> **Answer.**
>
> | $x_i$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Total |
> | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
> | $P(X = x_i)$ | 0.266 | 0.418 | 0.250 | 0.052 | 0.012 | 0.002 | 0 | 0 | 0 | = 1.00 |

**ii.** Calculate $E(X)$, where 

$$E(X) 	= x_1 P(X=x_1) + \cdots + x_k P(X=x_k) = \sum_{i=1}^{k}x_iP(X=x_i)$$

> [!success]- Answer
> $$\begin{align*}
> E(X) 	&= \sum_{i=1}^{k}x_iP(X=x_i) \notag \\
> &= (x_1)P(X = x_1) + (x_2)P(X = x_2) + \cdots + (x_k)P(X = x_k) \\
> &= (0)(0.266) + (1)(0.418) + (2)(0.250) + (3)(0.052) \\
> & \qquad + (4)(0.012) + (5)(0.002) + (6)(0) + (7)(0) + (8)(0) \\
> &= 1.132
> \end{align*}$$

**iii.** Calculate $\text{Var}(X)$, where

$$\text{Var}(X) = (x_1-\mu)^2 P(X=x_1) + \cdots + (x_k-\mu)^2 P(X=x_k) = \sum_{j=1}^{k} (x_j - \mu)^2 P(X=x_j)$$

> [!success]- Answer
> $$\begin{align*}
> \text{Var}(X) 	&= \sum_{j=1}^{k} (x_j - \mu)^2 P(X=x_j) \\
> &= (x_1-\mu)^2 P(X=x_1) + \cdots+ (x_k-\mu)^2 P(X=x_k) \\
> &= (0 - 1.132)^{2}(0.266) + (1 - 1.132)^{2}(0.418) + (2 - 1.132)^{2}(0.250) + (3 - 1.132)^{2}(0.052) \\
> & \qquad + (4 - 1.132)^{2}(0.012) + (5 - 1.132)^{2}(0.002) + (6 - 1.132)^{2}(0) + (7 - 1.132)^{2}(0) \\
> & \qquad (8 - 1.132)^{2}(0) \\
> &= 0.847
> \end{align*}$$
>
> ```python
> prob_x_i = pd.Series(number_responses).value_counts(normalize=True).sort_index()
> print(prob_x_i)
>
> # E(X): each value of X times its probability, added up
> x_i = prob_x_i.index
> e_x = (x_i * prob_x_i).sum()
> e_x
> ```
>
> Output:
>
> ```text
> 0    0.266
> 1    0.418
> 2    0.250
> 3    0.052
> 4    0.012
> 5    0.002
> Name: proportion, dtype: float64
> np.float64(1.132)
> ```
>
> Note that when using Python as a calculator to calculate $E(X)$ based on the simulation, only the observed values of $x_i$ contribute. There were no instances of 6, 7, or 8 good responses in the simulation, so `prob_x_i` lists only the values 0 through 5. Its index, stored as `x_i`, matches each probability to the right value.

### Binomial Distribution

Let $X$ represent the number of successes in a series of independent Bernoulli trials. Suppose the probability of a single trial being a success is $p$. The probability of observing exactly $k$ successes in $n$ independent trials is given by

$$P(X = k) = { n \choose k} p^k (1-p)^{n-k} = \frac{n!}{k!(n-k)!} p^k (1-p)^{n-k}.$$

For a binomial random variable, $E(X) = np$ and $\text{Var}(X) = np(1-p)$.

Binomial probabilities are calculated in Python with the use of `stats.binom.pmf` and `stats.binom.cdf`.

The following code shows how to calculate $P(X = 5)$, $P(X \leq 5)$, and $P(X > 5)$ for $X \sim \text{Bin}(10, 0.35)$.

```python
print(stats.binom.pmf(5, 10, 0.35))  # P(X = 5)
print(stats.binom.cdf(5, 10, 0.35))  # P(X <= 5)
print(stats.binom.sf(5, 10, 0.35))  # P(X > 5)
```

Output:

```text
0.15357041070820313
0.9050659198267579
0.09493408017324216
```

**2.** Why is the value returned by `stats.binom.cdf(5, 10, 0.35)` greater than the value from `stats.binom.pmf(5, 10, 0.35)`?

> [!success]- Answer
> The value returned by `stats.binom.cdf(5, 10, 0.35)` represents $P(X \leq 5)$, while `stats.binom.pmf(5, 10, 0.35)` returns $P(X = 5)$. $P(X \leq 5)$ is equivalent to $P(X = 0) + P(X = 1) + \cdots + P(X = 5)$; since the probability of 0, 1, 2, 3, or 4 events occurring is nonzero, $P(X \leq 5)$ is greater than $P(X = 5)$.

**3.** The hypothetical clinical trial discussed in Question 1 can be modeled with a binomial distribution. 

**a)** Confirm that the clinical trial satisfies the conditions for a binomial experiment.

> [!success]- Answer
> There is a fixed number of trials, $n$, at 8 patients; it is reasonable to assume that the response of each patient is independent of the others. Each outcome can be classified as either success or failure. The probability of a good response, $p$, is assumed to be the same for each patient.

**b)** Calculate $E(X)$ and $\text{Var}(X)$ using the formulas specific to the binomial distribution; compare the results to the answers from part d) of Question 1. Explain any observed discrepancies.

> [!success]- Answer
> According to the binomial formulas, $E(X) = np = (8)(0.15) = 1.2$ and $\text{Var}(X) = np(1-p) = (8)(0.15)(1 - 0.15) = 1.02$. The values are a bit different from the answers in part d), with a lower mean and higher variance. The probability distribution from simulation will approach the theoretical distribution as the number of replicates increases, and the formulas will give identical results.

**4.** Approximately 12,500 stocks of *Drosophila melanogaster* flies are kept at the Bloomingdale *Drosophila* Stock Center for research purposes. A 2006 study examined how many stocks were infected with Wolbachia, an intracellular microbe that can manipulate host reproduction for its own benefit. About 30% of stocks were identified as infected. Researchers working with infected stocks should be cautious of the potential confounding effects that Wolbachia infection may have on experiments.

Consider a random sample of 250 stocks. Let $X$ represent the number of infected stocks in the sample.
    

**a)** Calculate the probability that exactly 60 stocks are infected.

> [!success]- Answer
> The probability that exactly 60 stocks are infected is $P(X = 60) = 0.0063$.
>
> ```python
> stats.binom.pmf(60, 250, 0.30)
> ```
>
> Output:
>
> ```text
> np.float64(0.006301219350605248)
> ```

**b)** Calculate the probability that at most 60 stocks are infected.

> [!success]- Answer
> The probability that at most 60 stocks are infected is $P(X \leq 60) = 0.021$.
>
> ```python
> stats.binom.cdf(60, 250, 0.30)
> ```
>
> Output:
>
> ```text
> np.float64(0.021038641234328664)
> ```

**c)** Calculate the probability that at least 80 stocks are infected.

> [!success]- Answer
> The probability that at least 80 stocks are infected is $P(X \geq 80) = 1 - P(X \leq 79) = 0.223$.
>
> ```python
> stats.binom.sf(79, 250, 0.30)
> ```
>
> Output:
>
> ```text
> np.float64(0.2654606265490743)
> ```

**d)** Assume that a researcher will use all of the stocks sampled for an experiment. If the researcher wants to be sure that no more than 40% of the stocks used for an experiment are infected, does it seem reasonable to take a random sample of 250 stocks?

> [!success]- Answer
> 40% of 250 stocks is 100. What is the probability that out of 250 stocks, no more than 100 stocks are infected? This is $P(X \leq 100) \approx 1$. It seems reasonable to expect that from a random sample of 250, no more than 40% are infected.
>
> ```python
> stats.binom.cdf(100, 250, 0.30)
> ```
>
> Output:
>
> ```text
> np.float64(0.9997024298387741)
> ```

**e)** Demonstrate how parts a) through d) can be approached through simulation.

> [!success]- Code
> ```python
> # define parameters
> sample_size = 250
> prob_infection = 0.30
> number_replicates = 1000
>
> # create an empty array to store results
> number_infected = np.empty(number_replicates, dtype=int)
>
> # set the seed
> rng = book_rng(2018)
>
> # simulate the infections
> for k in range(number_replicates):
>     number_infected_replicate = rng.choice([0, 1], size=sample_size,
>                                            p=[1 - prob_infection, prob_infection])
>     number_infected[k] = number_infected_replicate.sum()
>
> print((number_infected == 60).sum() / number_replicates)
> print((number_infected <= 60).sum() / number_replicates)
> print((number_infected >= 80).sum() / number_replicates)
> print((number_infected <= 100).sum() / number_replicates)
> ```
>
> Output:
>
> ```text
> 0.006
> 0.023
> 0.249
> 1.0
> ```

**5.** The US Centers for Disease Control and Prevention (CDC) estimates that 90% of Americans have had chickenpox by the time they reach adulthood.

**a)** Calculate the probability that exactly 97 out of 100 randomly sampled American adults had chickenpox during childhood.

> [!success]- Answer
> Let $X$ represent the number of individuals in a sample who had chickenpox during childhood. $P(X = 97) = 0.006$; the probability that exactly 97 out of 100 randomly sampled American adults had chickenpox during childhood is 0.006.
>
> ```python
> stats.binom.pmf(97, n=100, p=0.90)
> ```
>
> Output:
>
> ```text
> np.float64(0.005891602469304395)
> ```

**b)** Calculate the probability that exactly 3 out of a new sample of 100 American adults have not had chickenpox in their childhood.

> [!success]- Answer
> The event that exactly 3 out of 100 adults did not have chickenpox during childhood is equivalent to the event that exactly 97 out of 100 did have chickenpox during childhood; thus, the probability is 0.006 from calculations in part a).

**c)** What is the probability that at least 1 out of 10 randomly sampled American adult has had chickenpox?

> [!success]- Answer
> $P(X \geq 1) = P(X > 0)$; the probability that at least 1 out of 10 randomly sampled American adults have had chickenpox is essentially 1.
>
> ```python
> print(1 - stats.binom.pmf(0, n=10, p=0.90))
> print(stats.binom.sf(0, n=10, p=0.90))
> ```
>
> Output:
>
> ```text
> 0.9999999999
> 0.9999999999
> ```

**d)** What is the probability that at most 3 out of 10 randomly sampled American adults have not had chickenpox?

> [!success]- Answer
> $P(X \leq 3)$, where the probability of not having had chickenpox during childhood is 1 - 0.90 = 0.10; the probability that at most 3 out of 10 randomly sampled American adults have not had chickenpox is 0.99.
>
> ```python
> stats.binom.cdf(3, n=10, p=0.10)
> ```
>
> Output:
>
> ```text
> np.float64(0.9872048016)
> ```

**e)** Suppose that the adults were sampled from the same city. Would it be appropriate to use the binomial distribution to calculate the probabilities from parts a) through d)?

> [!success]- Answer
> It might not be appropriate to use the binomial distribution. If the city is small enough that 10 or 100 people may have come into contact with each other, then there is potentially some dependence between each person's contracting chickenpox as a child. In contrast, it is reasonable to assume independence if 10 or 100 adults are sampled from the entire United States.

---

[← Lab notes](3-0_lab_notes.md) · [All labs](labs.md) · [Lab 2: Distributions: Normal and Poisson →](3-2_normal_poisson.md)
