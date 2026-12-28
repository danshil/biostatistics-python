# Distributions for Pairs of Random Variables

[← Lab 3: Distributions Related to Bernoulli Trials](3-3_distributions_bernoulli.md) · [All labs](labs.md) · [Lab notes →](4-0_lab_notes.md)

*Chapter 3: Distributions of random variables*

**Topics:** Marginal, joint, and conditional distributions; Correlated random variables; Variance of the sum or difference of two correlated random variables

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

There are many examples of correlated random variables, such as height and weight in a population of individuals. This lab discusses distributions for pairs of random variables, in addition to the correlation of two random variables.

The material in this lab corresponds to Section 3.6 of *OpenIntro Biostatistics*.

**Marginal, joint, and conditional distributions**

The **joint distribution** $p_{X, Y}(x, y)$ for a pair of random variables $(X, Y)$ is the collection of probabilities 

$$p(x_i,y_j) = P(X=x_i, Y = y_j)\text{ , for all pairs of values }(x_i,y_j)\text{.}$$

Joint distributions are often displayed in tabular form: If $X$ and $Y$ have $k_1$ and $k_2$ possible values respectively, there will be $(k_1)(k_2)$ possible $(x,y)$ pairs.

When two variables $X$ and $Y$ have a joint distribution, the **marginal distribution** of $X$ is the collection of probabilities for $X$ when $Y$ is ignored. The marginal distribution of $X$ can be written as $p_X(x)$, and a specific value in the marginal distribution written as $p_X(x_i)$. 

The **conditional distribution** $p_{Y|X}(y|x)$ for a pair of random variables $(X, Y)$ is the collection of probabilities 

$$P(Y = y_j| X = x_i) = \dfrac{P(Y = y_j, X = x_i)}{P(X = x_j)}\text{ , for all pairs of values }(x_i,y_j)\text{.}$$

Unlike the marginal distribution of $Y$, the conditional distribution of $Y$ given $X$ accounts for information from $X$.

**Correlated random variables**

Two random variables $X$ and $Y$ are **independent** if the probabilities

$$P(Y = y_j| X = x_i) = P(Y = y_j) \text{, for all pairs of values }(x_i,y_j)\text{.}$$

Equivalently, $X$ and $Y$ are independent if the probabilities

$$P(Y = y_j \text{ and } X = x_i) = P(Y = y_j)P(X = x_i)\text{ , for all pairs of values }(x_i,y_j)\text{.}$$

Two random variables that are not independent are called **correlated random variables**.  The correlation between two random variables, $\rho$, is a measure of the strength of the relationship between them. When two random variables are positively correlated, they tend to increase or decrease together. If one of the variables increases while the other decreases (or vice versa) they are negatively correlated.

$$\rho_{X,Y} = \sum_{i} \sum_{j} p(i,j)\frac{(x_i - \mu_X)}{\textrm{sd}(X)}\frac{(y_j - \mu_Y)}{\textrm{sd}(Y)}$$

**Variance of the sum or difference of two correlated random variables**

When two random variables $X$ and $Y$ are correlated:

$$\text{Variance}(X + Y) = \text{Variance}(X) + \text{Variance}(Y) + 2 \sigma_X \sigma_Y \rho_{X,Y}$$

$$\text{Variance}(X - Y) = \text{Variance}(X) + \text{Variance}(Y) - 2 \sigma_X \sigma_Y \rho_{X,Y}$$

When random variables are positively correlated the variance of the sum or the difference of two variables will be larger than the sum of the two variances. When they are negatively correlated the variance of the sum or difference  will be smaller than the sum of the two variances. 

The standard deviation for the sum or difference is the square root of the variance.

**1.** Let $X$ represent the outcome from a roll of a fair six-sided die. Then, toss a fair coin $X$ times and let $Y$ denote the number of tails observed.

**a)** Consider the joint probability table of $X$ and $Y$. How many entries are there total? How many entries equal 0?

> [!success]- Answer
> $X$ can take on values between 1 through 6, while $Y$ can take on values between 0 through 6. Thus, there are a total of 42 entries in the joint probability table. The entries that equal 0 correspond to where $Y > X$, since there cannot be more tails observed than the number of times the coin is flipped (which equals the outcome on the die). There are $5 + 4 + 3 + 2 + 1 = 15$ such entries.

**b)** Compute the joint probability $P(X = 1, Y = 0)$.

> [!success]- Answer
> This is the probability that when a 1 is observed on the die, 0 tails are observed from 1 flip of the coin. $P(X = 1, Y = 0) = (1/6)(1/2) = 1/12$.

**c)** Compute the joint probability $P(X = 1, Y = 2)$.

> [!success]- Answer
> This is the probability that when a 1 is observed on the die, 2 tails are observed from 1 flip of the coin. As discussed in part a), this has probability 0.

**d)** Compute the joint probability $P(X = 6, Y = 3)$.

> [!success]- Answer
> This is the probability that when a 6 is observed on the die, 3 tails are observed from 6 flips of the coin. $P(X = 6, Y = 3) = (1/6){6 \choose 3}(1/2)^3(1/2)^3 = (1/6)(0.3125) = 0.0521$.
>
> ```python
> p_tails = 0.5
> (1 / 6) * stats.binom.pmf(3, 6, p_tails)
> ```
>
> Output:
>
> ```text
> np.float64(0.0520833333333333)
> ```

**e)** Compute the marginal probability $P(Y = 5)$.

> [!success]- Answer
> This is the probability of observing 5 tails, over all possible values of $X$. Simplifying from the probabilities that equal 0, $P(Y = 5) = P(Y = 5 | X = 5)P(X = 5) + P(Y = 5 | X = 6)P(X = 6) = (1/6){5 \choose 5}(1/2)^5 + (1/6){6 \choose 5}(1/2)(1/2)^5 = 0.0208$.
>
> ```python
> given_x_equals_5 = (1 / 6) * stats.binom.pmf(5, 5, p_tails)
> given_x_equals_6 = (1 / 6) * stats.binom.pmf(5, 6, p_tails)
> given_x_equals_5 + given_x_equals_6
> ```
>
> Output:
>
> ```text
> np.float64(0.020833333333333336)
> ```

**2.** Consider the following joint probability distribution:

|  |  | Y |  |
| :-- | :-- | :-- | :-- |
| X | -1 | 0 | 1 |
| -1 | 0.10 | 0 | 0.35 |
| 0 | 0 | 0.10 | 0.10 |
| 1 | 0.15 | 0.10 | 0.10 |

**a)** Compute $P(X > Y)$.

> [!success]- Answer
> The event $X > Y$ is satisfied by ($X = 0, Y = -1$), ($X = 1, Y = -1$), and ($X = 1, Y = 0$). Thus, $P(X > Y) = 0 + 0.15 + 0.1 = 0.25$.

**b)** Calculate the marginal distributions.

> [!success]- Answer
> Sum over the margins to calculate the marginal distributions.
>
> $$p_Y(-1) = 0.25 \quad p_Y(0) = 0.20 \quad p_Y(1) = 0.55$$
>
> $$p_X(-1) = 0.45 \quad p_X(0) = 0.20 \quad p_X(1) = 0.35$$

**c)** Compute $E(X)$.

> [!success]- Answer
> $$E(X) = \sum_i x_i P(X = x_i) = (-1)(0.45) + (0)(0.20) + (1)(0.35) = -0.10$$

**d)** Compute $\text{Var}(Y)$.

> [!success]- Answer
> $$E(Y) = \sum_i y_i P(Y = y_i) = (-1)(0.25) + (0)(0.20) + (1)(0.55) = 0.30$$
>
> $$\text{Var}(Y) = \sum_i (y_i - E(Y))^2 P(Y = y_i) = (-1 - 0.30)^2(0.25) + (0 - 0.30)^2(0.20) + (1 - 0.30)^2(0.55) = 0.71$$

**e)** Compute $\rho_{X,Y}$.

> [!success]- Answer
> First, $\text{Var(X)} = \sum_i (x_i - E(X))^2 P(X = x_i) = 0.79$.
>
> $$\begin{align*}
> \rho_{X,Y} =& \sum_{i} \sum_{j} p(i,j)\frac{(x_i - \mu_X)}{\textrm{sd}(X)}\frac{(y_j - \mu_Y)}{\textrm{sd}(Y)} \\
> =&(0.10)\dfrac{(-1 + 0.10)}{\sqrt{0.79}}\dfrac{(-1 - 0.30)}{\sqrt{0.71}}  + \cdots + (0.10)\dfrac{(1 + 0.10)}{\sqrt{0.79}}\dfrac{(1 - 0.30)}{\sqrt{0.71}} \\
> =& -0.361
> \end{align*}$$

**f)** Calculate $P(X|Y = 0)$.

> [!success]- Answer
> $$p_{X|Y}(-1|0) = 0/0.20 = 0 \quad p_{X|Y}(0|0) = 0.10/0.20 = 0.50 \quad p_{X|Y}(1|0) = 0.10/0.20 = 0.50$$

**g)** Compute $E(Y| X = 1)$.

> [!success]- Answer
> $$p_{Y|X}(-1|1) = 0.15/0.35 = 0.429 \quad p_{Y|X}(0|1) = 0.10/0.35 = 0.286 \quad p_{Y|X}(1|1) = 0.10/0.35 = 0.286$$
>
> $$E(Y| X = 1) = (-1)(0.429) + (0)(0.286) + (1)(0.286) = -0.143$$

**h)** Calculate $\text{Var}(X - Y)$.

> [!success]- Answer
> $$\begin{align*}
> \text{Var}(X - Y) =& \text{Var}(X) + \text{Var}(Y) - 2\sigma_X \sigma_Y \sigma_{X, Y} \\
> =& 0.79 + 0.71 - 2(\sqrt{0.79})(\sqrt{0.71})(-0.361) \\
> =& 2.04
> \end{align*}$$

*

> [!success]- Answer
> The following code shows how some of the above calculations can be done with Python.

*

> [!success]- Code
> ```python
> x = np.array([-1, 0, 1])
> y = np.array([-1, 0, 1])
> ptable = pd.DataFrame([[0.10, 0.00, 0.35],
>                        [0.00, 0.10, 0.10],
>                        [0.15, 0.10, 0.10]], index=x, columns=y)
>
> # marginal distributions
> marg_x = ptable.sum(axis=1)
> marg_y = ptable.sum(axis=0)
> print(marg_x)
> print(marg_y)
>
> # expected values
> e_x = (x * marg_x).sum()
> e_y = (y * marg_y).sum()
> print("E(X) =", e_x, " E(Y) =", e_y)
>
> # variance of X, two ways
> e_x2 = (x**2 * marg_x).sum()
> print("Var(X) =", e_x2 - e_x**2)
> var_x = ((x - e_x) ** 2 * marg_x).sum()
> print("Var(X) =", var_x)
>
> # correlation
> var_y = ((y - e_y) ** 2 * marg_y).sum()
> x_std = (x - e_x) / np.sqrt(var_x)
> y_std = (y - e_y) / np.sqrt(var_y)
> cor = (ptable.to_numpy() * np.outer(x_std, y_std)).sum()
> print("correlation =", cor)
> ```
>
> Output:
>
> ```text
> -1    0.45
>  0    0.20
>  1    0.35
> dtype: float64
> -1    0.25
>  0    0.20
>  1    0.55
> dtype: float64
> E(X) = -0.09999999999999998  E(Y) = 0.29999999999999993
> Var(X) = 0.7899999999999999
> Var(X) = 0.79
> correlation = -0.3605130948622037
> ```

**3.** *Simulating from a Joint Probability Distribution*. The code shown below simulates 10,000 random pairs from a joint probability distribution specified as a table. It numbers the nine cells of the table from 0 to 8, chooses cells at random using their probabilities, then looks up the values of $X$ and $Y$ for each chosen cell.

Run the following code to enter the joint probability distribution used in the previous problem, then simulate 10,000 draws from the joint probability distribution and summarize the results.

```python
# enter the joint probability distribution
x = [-1, 0, 1]
y = [-1, 0, 1]
ptable = pd.DataFrame([[0.10, 0.00, 0.35],
                       [0.00, 0.10, 0.10],
                       [0.15, 0.10, 0.10]], index=x, columns=y)

# check the entries
print(ptable)

# simulate 10,000 pairs by choosing cells of the table
rng = np.random.default_rng(2019)
cells = rng.choice(9, size=10000, p=ptable.to_numpy().ravel())
rows, columns = np.divmod(cells, 3)
x_values = np.array(x)[rows]
y_values = np.array(y)[columns]

pd.crosstab(x_values, y_values, rownames=["x"], colnames=["y"])
```

Output:

```text
      -1    0     1
-1  0.10  0.0  0.35
 0  0.00  0.1  0.10
 1  0.15  0.1  0.10
```

Output:

```text
y     -1     0     1
x                   
-1   974     0  3513
 0     0  1050  1038
 1  1409   990  1026
```

**a)** Based on the simulation results, what is $P(X = -1, Y = 1)$? How does this compare to the theoretical value?

> [!success]- Answer
> In the simulation, 3513/10000 of the randomly generated pairs have $(X = -1, Y = 1)$, which is an estimated probability of 0.3513. This is very close to the theoretical value, 0.35.

**b)** Calculate $P(X > Y)$ from the simulated data and compare this to the theoretical value.

> [!success]- Answer
> In the simulation, there are $1409 + 990 + 0 = 2399$ random pairs that comprise $X > Y$, for an estimated probability of 0.240. This is very close to the theoretical value, 0.25.

---

[← Lab 3: Distributions Related to Bernoulli Trials](3-3_distributions_bernoulli.md) · [All labs](labs.md) · [Lab notes →](4-0_lab_notes.md)
