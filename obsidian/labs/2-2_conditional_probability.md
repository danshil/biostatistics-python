# Conditional Probability

[← Lab 1: Introduction to Probability](2-1_intro_to_probability.md) · [All labs](labs.md) · [Lab 3: Positive Predictive Value (Bayes' Theorem) →](2-3_ppv.md)

*Chapter 2: Probability*

**Topics:** Definition of conditional probability; Simulation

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

The previous lab demonstrated the use of `for` loops to simulate many repetitions of an experiment. This lab illustrates the use of `if` statements, another element of programming that is helpful when estimating probability via simulation. 

The material in this lab corresponds to Sections 2.2.1 - 2.2.4 of *OpenIntro Biostatistics*.

### Counting successes with `if` statements

A bag contains 3 red and 3 white balls. Two balls are drawn from the bag, one at a time; the first ball is not replaced before the second ball is drawn.

**1.** What is the probability of drawing a white ball on the first pick and a red on the second?
  
Run the following code to simulate the results for 10 sets of two draws from the bag, where red and white balls are represented by `R` and `W`, respectively.

```python
# define parameters
balls = ["R"] * 3 + ["W"] * 3
number_draws = 2
replicates = 10

# create an empty array to store results
successes = np.zeros(replicates, dtype=int)

# set the seed for a pseudo-random sample
rng = book_rng(5011)

# simulate the draws
for k in range(replicates):
    draw = rng.choice(balls, size=number_draws, replace=False)

    if draw[0] == "W" and draw[1] == "R":
        successes[k] = 1

# view the results
print(successes)
print(pd.Series(successes).value_counts())
```

Output:

```text
[0 1 0 0 1 0 1 1 0 0]
0    6
1    4
Name: count, dtype: int64
```

**a)** Multiplying a list by a whole number repeats its elements, and `+` joins two lists together. Describe what the array `balls` contains, and explain how the code to create the array could be modified for a bag that contains 5 red balls and 2 white balls.

> [!success]- Answer
> The array `balls` contains the elements `R` and `W`, each repeated three times; this represents the color and number of balls in the bag. To modify the array to represent a bag that contains 5 red balls and 2 white balls, change the code to `["R"] * 5 + ["W"] * 2`.

**b)** Explain the code used to generate `draw`.

> [!success]- Answer
> The array `draw` is constructed from randomly sampling the array `balls` without replacement; the size of the sample is specified by `number_draws`, which is set to 2. The `p` argument is not specified; by default, `rng.choice()` chooses elements with equal probability.

**c)** An `if` statement has the basic structure `if condition:` followed by an indented statement; if the condition is satisfied, then the statement will be carried out. The `if` statement in the loop records when a "success" occurs; if a particular replicate $k$ is considered a success, then a `1` is recorded as the $k^{th}$ element of the array `successes`.
  
Examine the condition in the `if` statement and explain how the condition specifies when a success occurs. What is considered a success, in the context of this problem?

> [!success]- Answer
> The condition specifies that a `1` should be recorded in `successes` only when the first element of `draw` is a `W` and the second element is an `R`. A success is considered a set of two draws where the first draw is a white ball and the second is a red ball.

**d)** For these 10 replicates, when did a set of two draws result in a white ball on the first pick and a red on the second?

> [!success]- Answer
> For these 10 replicates, a success occured on the second, fifth, seventh, and eighth picks.
>
> ```python
> np.flatnonzero(successes == 1) + 1  # add 1 because positions start at 0
> ```
>
> Output:
>
> ```text
> array([2, 5, 7, 8])
> ```

**e)** Set the number of replicates to 10,000 and re-run the simulation. What is the estimated probability of drawing a white ball on the first pick and a red on the second?

> [!success]- Answer
> The estimated probability of drawing a white ball on the first pick and a red on the second is 0.307.
>
> ```python
> # define parameters
> balls = ["R"] * 3 + ["W"] * 3
> number_draws = 2
> replicates = 10000
>
> # create an empty array to store results
> successes = np.zeros(replicates, dtype=int)
>
> # set the seed for a pseudo-random sample
> rng = book_rng(2018)
>
> # simulate the draws
> for k in range(replicates):
>     draw = rng.choice(balls, size=number_draws, replace=False)
>
>     if draw[0] == "W" and draw[1] == "R":
>         successes[k] = 1
>
> # view the results
> print(pd.Series(successes).value_counts())
> print(successes.sum() / replicates)
> ```
>
> Output:
>
> ```text
> 0    6926
> 1    3074
> Name: count, dtype: int64
> 0.3074
> ```

**f)** Using algebraic methods, calculate the probability of drawing a white ball on the first pick and a red on the second. Confirm that the answer matches the one from part e).

> [!success]- Answer
> Use the multiplication rule of probability for conditional events, $P(A \text{ and } B) = P(B|A) P(A)$. Let $W_1$ be the event that the first ball drawn is white, and $R_2$ be the event that the second ball is red. If a white ball is drawn on the first pick, then there is a $3/5$ chance of drawing a red ball out of the five remaining balls. On the first pick, there is a $1/2$ chance of drawing a white ball.
>
> $$P(W_1 \text{ and } R_2) = P(R_2|W_1)P(W_1) = (3/5)(1/2) = 3/10$$
>
> This answer is very close to 0.307, the answer from part e).

**2.** What is the probability of drawing exactly one red ball?

**a)** Using algebraic methods, calculate the probability of drawing exactly one red ball.

> [!success]- Answer
> Out of two picks, there are two ways to draw exactly one red ball: either the red ball is drawn on the first pick (and a white ball on the second), or the red ball is drawn on the second pick (and a white ball on the first). The probability of drawing exactly one red ball is the sum of the probabilities of these two disjoint events.
>
> In Question 1, the probability of the second scenario (red ball second) has already been calculated. Now, calculate the probability of drawing a red ball on the first pick and drawing a white on the second pick. Let $R_1$ represent drawing a red ball on the first pick and $W_2$ the event of drawing a white ball on the second pick:
>
> $$P(R_1 \text{ and } W_2) = P(W_2|R_1)P(R_1) = (3/5)(1/2) = 3/10$$
>
> $$\begin{align*}
> P(\text{exactly one }R) =& P(W_1 \text{ and } R_2) + P(R_1 \text{ and } W_2) \\
> =& P(R_2|W_1)P(W_1) + P(W_2|R_1)P(R_1) \\
> =& (3/5)(1/2) + (3/5)(1/2) \\
> =& 3/5
> \end{align*}$$
>
> The probability of drawing exactly one red ball equals $3/10 + 3/10 = 3/5$. It makes sense that the probability of drawing red-then-white is equal to the probability of white-then-red, since there is an equal number of red and white balls in the urn.

**b)** Using simulation, estimate the probability of drawing exactly one red ball. Hint: remember that the logical operator for "or" is the word `or`.

```python
# define parameters
balls = ["R"] * 3 + ["W"] * 3
number_draws = 2
replicates = 10

# create an empty array to store results
successes = np.zeros(replicates, dtype=int)

# set the seed for a pseudo-random sample
rng = book_rng(2018)

# simulate the draws

# view the results
print(successes)
print(pd.Series(successes).value_counts())
```

> [!success]- Answer
> The estimated probability of drawing exactly one red ball is 0.60.
>
> ```python
> # define parameters
> balls = ["R"] * 3 + ["W"] * 3
> number_draws = 2
> replicates = 10000
>
> # create an empty array to store results
> successes = np.zeros(replicates, dtype=int)
>
> # set the seed for a pseudo-random sample
> rng = book_rng(2018)
>
> # simulate the draws
> for k in range(replicates):
>     draw = rng.choice(balls, size=number_draws, replace=False)
>
>     if (draw[0] == "W" and draw[1] == "R") or (draw[0] == "R" and draw[1] == "W"):
>         successes[k] = 1
>
> # view the results
> print(pd.Series(successes).value_counts())
> print(successes.sum() / replicates)
> ```
>
> Output:
>
> ```text
> 1    5994
> 0    4006
> Name: count, dtype: int64
> 0.5994
> ```

**c)** Bonus: How can the condition in the `if` statement used in part b) be written more simply, so as to directly express the event of drawing exactly one red ball? Hint: use `.sum()`.

> [!success]- Answer
> The condition can be written as `(draw == "R").sum() == 1`.

### Simulating a population with `if` statements

**3.** In the United States population, approximately 20% of men and 3% of women are taller than 6 feet (72 inches). Let $F$ be the event that a person is female and $T$ be the event that a person is taller than 6 feet. Assume that the ratio of males to females in the population is 1:1. 

Consider the following questions.
    
- What is the probability that the next person walking through the door is female and taller than 6 feet?
      
- What is the probability that the next person walking through the door is taller than 6 feet?
      
One approach to estimating the probabilities is to simulate a large population based on the known information. Essentially, the idea is to randomly assign sex and height status, then count the number of individuals that represent a "successful" outcome.
    
The code for simulating a population of 10,000 individuals is shown below, with some missing pieces.  Examine the code, then answer the following questions.

```python
# define parameters
p_female = ...
p_tall_if_female = ...
p_tall_if_male = ...
population_size = 10000

# create an empty array to store results
tall = np.empty(population_size, dtype=int)

# set the seed for a pseudo-random sample
rng = book_rng(2018)

# assign sex
sex = rng.choice(...)

# assign tall or not
for k in range(population_size):
    if sex[k] == 0:
        tall[k] = rng.choice(...)
    if sex[k] == 1:
        tall[k] = rng.choice(...)

# view the results
pd.crosstab(sex, tall, rownames=["sex"], colnames=["tall"], margins=True)
```

> [!success]- Code
> ```python
> # define parameters
> p_female = 0.50
> p_tall_if_female = 0.03
> p_tall_if_male = 0.20
> population_size = 10000
>
> # create an empty array to store results
> tall = np.empty(population_size, dtype=int)
>
> # set the seed for a pseudo-random sample
> rng = book_rng(2018)
>
> # assign sex
> sex = rng.choice([0, 1], size=population_size, p=[1 - p_female, p_female])
>
> # assign tall or not
> for k in range(population_size):
>     if sex[k] == 0:
>         tall[k] = rng.choice([0, 1], p=[1 - p_tall_if_male, p_tall_if_male])
>     if sex[k] == 1:
>         tall[k] = rng.choice([0, 1], p=[1 - p_tall_if_female, p_tall_if_female])
>
> # view the results
> pd.crosstab(sex, tall, rownames=["sex"], colnames=["tall"], margins=True)
> ```
>
> Output:
>
> ```text
> tall     0     1    All
> sex
> 0     3913  1016   4929
> 1     4901   170   5071
> All   8814  1186  10000
> ```

**a)** The first three parameters in the code refer to $P(F)$, $P(T|F)$, and $P(T|M)$, respectively. Identify their values and enter in the parameters.

> [!success]- Answer
> Under the assumption that the ratio of males to females in the population is 1:1, then $P(F) = 0.50$. The probability that someone is tall given they are female is 0.03 and the probability that someone is tall given they are male is 0.20.

**b)** The results will be stored in two arrays, `sex` and `tall`. Write the code for filling in the `sex` array. Let `0` represent males and `1` represent females.

> [!success]- Answer
> Use the `rng.choice` command to sample from `0` and `1`, with probabilities $1 - P(F)$ and $P(F)$, respectively. Everyone in the population needs to be assigned a value, so `size=population_size`.

**c)** Explain why filling in the `tall` array requires the use of `if` statements in addition to the `rng.choice()` command.

> [!success]- Answer
> The probability of being tall is conditional on sex, since the probability of being tall differs by men and women. Using `if` statements allows for height status to be assigned with the correct probabilities for each sex.

**d)** Write the code for filling in the `tall` array. Let `0` represent individuals who are not taller than 6 feet and `1` represent individuals who are taller than 6 feet.

> [!success]- Answer
> Use the `rng.choice()` command to sample from `0` and `1`, with probabilities $1 - P(T|M)$ and $P(M)$ for males and $1 - P(T|F)$ and $P(F)$ for females. The `for` loop works one individual at a time, so `size` can be left out.

**e)** Run the simulation and estimate the desired probabilities.

> [!success]- Answer
> The desired probabilities can be calculated from the numbers shown in the table, or from explicitly using Python. The estimated probability of being female and taller than 6 feet is 0.017 and the estimated probability of being tall is 0.119.
>
> ```python
> # probability of being female and tall
> print(((tall == 1) & (sex == 1)).sum() / population_size)
>
> # probability of being tall
> print(tall.sum() / population_size)
> ```
>
> Output:
>
> ```text
> 0.017
> 0.1186
> ```

**f)** Using algebraic methods, calculate the desired probabilities.

> [!success]- Answer
> To calculate $P(F \text{ and } T)$, use the multiplication rule of probability, $P(A \text{ and } B) = P(A|B)P(B)$.
>
> $$P(F \text{ and } T) = P(T|F)P(F) = (0.03)(0.50) = 0.015$$
>
> Note that $P(F \text{ and } T) = P(T|F)P(F) = P(F|T)P(T)$; it is just more convenient to use the version that contains $P(F)$ and $P(T|F)$, since those values are known (from the earlier assumption, and from the problem statement).
>
> To calculate $P(T)$, consider that there are two possible "ways" to be tall: either be a tall female or a tall male. This can be written using probability notation as $P(T) = P(F \text{ and }T) + P(F^{C} \text{ and }T)$.
>
> $$\begin{align*}
> P(T) =& P(F \text{ and }T) + P(F^{C} \text{ and }T) \\
> =& P(T|F)P(F) + P(T|F^C)P(F^C) \\
> =& (0.03)(0.50) + (0.20)(0.50) \\
> =& 0.115
> \end{align*}$$

**4.** Suppose a disease is caused by a single gene, with alleles $A$ and $a$; the alleles have frequency 0.90 and 0.10, respectively.

**a)** Calculate the genotype frequencies for $AA$, $Aa$, and $aa$. Assume independent inheritance of alleles and independent mating.

> [!success]- Answer
> Under the given assumptions, the multiplication rule can be applied to calculate the genotype frequencies. Let $p$ represent the allele frequency of $A$, and $q$ represent the allele frequency of $a$.
>
> - The frequency of $AA$ equals $p^{2} = (0.90)^{2} = 0.81$.
> - The frequency of $Aa$ equals $2pq = (2)(0.90)(0.10) = 0.18$. Note that an individual can inherit an $A$ allele from one parent and an $a$ from the other, or vice versa; these are two mutually exclusive events.
> - The frequency of $aa$ equals $q^{2} = (0.10)^{2} = 0.01$.

**b)** Suppose the disease is not fully penetrant, so that the probability of developing the disease is 0.8 for genotype $AA$, 0.4 for genotype $Aa$, and 0.1 for genotype $aa$. Simulate a population of 10,000 individuals, recording their genotype and disease status.

> [!success]- Code
> ```python
> # define parameters
> p_disease = {"AA": 0.8, "Aa": 0.4, "aa": 0.1}
> p_AA = 0.81
> p_Aa = 0.18
> p_aa = 0.01
> population_size = 10000
>
> # create an empty array to store results
> disease = np.empty(population_size, dtype=int)
>
> # set the seed for a pseudo-random sample
> rng = book_rng(2018)
>
> # assign genotype
> genotype = rng.choice(["AA", "Aa", "aa"], size=population_size, p=[p_AA, p_Aa, p_aa])
>
> # assign disease status, using the probability for each genotype
> for k in range(population_size):
>     p = p_disease[genotype[k]]
>     disease[k] = rng.choice([0, 1], p=[1 - p, p])
>
> # view the results
> pd.crosstab(genotype, disease, rownames=["genotype"], colnames=["disease"], margins=True)
> ```
>
> Output:
>
> ```text
> disease      0     1    All
> genotype
> AA        1690  6464   8154
> Aa        1046   711   1757
> aa          82     7     89
> All       2818  7182  10000
> ```

**i.** What is the prevalence (overall probability) of disease in the population?

> [!success]- Answer
> The estimated prevalence of disease $P(D)$ is 0.718.
>
> ```python
> disease.sum() / population_size
> ```
>
> Output:
>
> ```text
> np.float64(0.7182)
> ```

**ii.** Given that an individual is known to have the disease, what is the probability they are genotype $AA$?

> [!success]- Answer
> The estimated probability of being genotype AA given having disease is estimated to be 0.900. To calculate this from the table, divide the number of individuals who have the disease and are genotype AA by the number of individuals with disease: $6464/7182 = 0.900.$
>
> ```python
> ((genotype == "AA") & (disease == 1)).sum() / disease.sum()
> ```
>
> Output:
>
> ```text
> np.float64(0.9000278473962684)
> ```

**iii.** Using algebraic methods, confirm your answers to parts i. and ii.

> [!success]- Answer
> Let $D$ represent the event of developing the disease. There are three possible ways to have the disease: be either genotype $AA$, $Aa$, or $aa$.

![](images/partition_space.png)

> [!success]- Answer
> (part i.) The total probability of developing the disease, $P(D)$, can be calculated by adding together the joint probabilities of having the disease and being a certain genotype; i.e., $P(D \cap AA)$, $P(D \cap Aa)$, and $P(D \cap aa)$.
>
> The problem statement gives conditional probabilities: $P(D|AA)$, $P(D|Aa)$, and $P(D|aa)$. Use the definition of conditional probability, $P(A|B) = P(A \cap B) / P(B)$ to re-write the joint probabilities:
>
> $$\begin{align*}
> P(D) =& P(D \cap AA) + P(D \cap Aa) + P(D \cap aa) \\
> =& P(D|AA)P(AA) + P(D|Aa)P(Aa) + P(D|aa)P(aa) \\
> =& (0.8)(0.81) + (0.4)(0.18) + (0.1)(0.01) \\
> =& 0.721
> \end{align*}$$
>
> (part ii.) The probability of interest is $P(AA|D)$. Use the definition of conditional probability:
>
> $$\begin{align*}
> P(AA|D) =& \dfrac{P(AA \cap D)}{P(D)} \\
> =& \dfrac{P(D|AA)P(AA)}{P(D)} \\
> =& \dfrac{(0.8)(0.81)}{0.721} \\
> =& 0.899
> \end{align*}$$

---

[← Lab 1: Introduction to Probability](2-1_intro_to_probability.md) · [All labs](labs.md) · [Lab 3: Positive Predictive Value (Bayes' Theorem) →](2-3_ppv.md)
