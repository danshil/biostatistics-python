# Extended Practice

[← Lab 3: Positive Predictive Value (Bayes' Theorem)](2-3_ppv.md) · [All labs](labs.md) · [Lab notes →](3-0_lab_notes.md)

*Chapter 2: Probability*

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

This lab contains examples of relatively complex conditioning problems that require particular care in both translating problem statements to the language of probability and correctly manipulating marginal, joint, and conditional probabilities. 

The first problem is from the context of allele inheritance, like Examples 2.4 and 2.32 in the text. The second problem is approached algebraically in the text in Section 2.3; a familiarity with both algebraic and simulation methods is instructive. 

### Problem 1: Eye Color Inheritance. 

One of the earliest models for the genetics of eye color was developed in 1907, and proposed a single-gene inheritance model, for which brown eye color is always dominant over blue eye color. (This model has since been shown to be incorrect—eye color inheritance is actually controlled by multiple genes.) 

Suppose that in the population, 25% of individuals are homozygous dominant (genotype $BB$), 50% are heterozygous (genotype $Bb$), and 25% are homozygous recessive (genotype $bb$). Individuals with genotype $BB$ or $Bb$ have brown eyes, while those with genotype $bb$ have blue eyes.

Assume independent mating in the population.

**a)** Suppose that two parents have brown eyes. What is the probability that their first child has blue eyes?

> [!success]- Answer
> Let $X$ represent the event of two parents having brown eyes, and $Y$ represent the event of having a child with blue eyes. The following tree illustrates the possible paths to $Y$.
>
> Note that in this set of solutions, the $\times$ represents a mating between two genotypes; e.g. $BB \times BB$ represents a mating between two $BB$ individuals.  The symbol $\cdot$ is used for multiplication of probabilities.
>
> ```text
> X
> ├── BB × BB
> │   ├── Y
> │   └── Yᶜ
> ├── Bb × Bb
> │   ├── Y
> │   └── Yᶜ
> └── BB × Bb
> ├── Y
> └── Yᶜ
> ```
>
> Solve for $P(Y|X)$, which is given by adding together the probabilities of the three branches ending in $Y$. (The total probability equation : $P(Y|X) = [P(BB \times BB | X) \cdot P(Y| BB \times BB, X)] + [P(Bb \times Bb | X) \cdot P(Y| Bb \times Bb, X)] + [P(BB \times Bb | X) \cdot P(Y| BB \times Bb, X)]$)
>
> **Find the probabilities of the first set of branches**: $P(BB \times BB | X)$, $P(Bb \times Bb | X)$, and $P(BB \times Bb | X)$. In other words, find the probability of each pair, given that both parents have brown eyes.
>
> - Calculate $P(BB \times BB | X)$. Assuming independent mating, the probability of two individuals of genotype $BB$ mating, given that they both have brown eyes, is equal to $[P(BB | X)]^2$.
>
> To find $P(BB | X)$, use Bayes' rule with the genotype frequencies given in the population. An individual can have brown eyes from either being $BB$ or $Bb$.
>
> $$\begin{align*}
> P(BB \times BB | X) = [P(BB | X)]^2 =& \left[\dfrac{P(BB \text{ and } X)}{P(X)} \right]^2 \\
> =& \left[\dfrac{P(X|BB) \cdot P(BB)}{[P(X|BB) \cdot P(BB)] + [P(X|Bb) \cdot P(Bb)]} \right]^2 \\
> =& \left[\dfrac{(1)(1/4)}{[(1)(1/4)] + [(1)(1/2)]} \right]^2 \\
> =& \left[\dfrac{1}{3} \right]^2 \\
> =& \dfrac{1}{9}
> \end{align*}$$
>
> - Calculate $P(Bb \times Bb | X)$.
>
> $$\begin{align*}
> P(Bb \times Bb | X) = [P(Bb | X)]^2 =& \left[\dfrac{P(Bb \text{ and } X)}{P(X)} \right]^2 \\
> =& \left[\dfrac{P(X|Bb) \cdot P(Bb)}{[P(X|Bb) \cdot P(Bb)] + [P(X|Bb) \cdot P(Bb)]} \right]^2 \\
> =& \left[\dfrac{(1)(1/2)}{[(1)(1/4)] + [(1)(1/2)]} \right]^2 \\
> =& \left[\dfrac{2}{3} \right]^2 \\
> =& \dfrac{4}{9}
> \end{align*}$$
>
> Note that it is also possible to find $P(BB | X)$ and $P(Bb | X)$ from applying the definition of conditional probability and using the genotype frequencies:
>
> $$P(BB \times BB | X) = [P(BB | X)]^2 = \left[\dfrac{P(BB \text{ and } X)}{P(X)} \right]^2 = \left[ \dfrac{0.25}{0.75} \right]^2 = (1/3)^2 = 1/9$$
>
> $$P(Bb \times Bb | X) = [P(Bb | X)]^2 = \left[\dfrac{P(Bb \text{ and } X)}{P(X)} \right]^2 = \left[ \dfrac{0.50}{0.75} \right]^2 = (2/3)^2 = 4/9$$
>
> - Calculate $P(BB \times Bb | X)$. From the previous calculations, $P(BB | X)$ and $P(Bb | X)$ are already known to be 1/3 and 2/3, respectively. Since the mother could be $BB$ and the father $Bb$, or vice versa, remember to multiply by 2.
>
> $$\begin{align*}
> P(BB \times Bb | X) =& 2 \cdot P(BB|X) \cdot P(Bb|X) \\
> =& (2) (1/3)  (2/3) \\
> =& \dfrac{4}{9}
> \end{align*}$$
>
> **Find the probabilities of the second set of branches**: $P(Y| BB \times BB, X)$, $P(Y| Bb \times Bb, X)$, and $P(Y| BB \times Bb, X)$. In other words, find the probability of a child with blue eyes, given a specific genotype pair. Since the three genotype pairs listed are each combinations of brown-eyed parents, the probabilities can be expressed without the $X$ in the condition; e.g., $P(Y|BB \times BB, X)$ is equivalent to $P(Y|BB \times BB)$.
>
> A parent passes down one of two alleles ($B$ or $b$) with equal chance, and alleles are inherited independently of each other. An individual must be genotype $bb$ in order to have blue eyes.
>
> - Calculate $P(Y| BB \times BB)$. These parents can only produce $BB$ children; thus, $P(Y| BB \times BB) = 0$.
> - Calculate $P(Y| Bb \times Bb)$. These parents produce $bb$ children with probability $(1/2)(1/2) = 1/4$; $P(Y| Bb \times Bb) = 1/4$.
> - Calculate $P(Y| BB \times Bb)$. Since one parent is $BB$, every child necessarily receives a $B$ allele; $P(Y| BB \times BB) = 0$.
>
> **Add together the probabilities of the three branches ending in Y.**
> $$\begin{align*}
> P(Y|X) =& [P(BB \times BB | X) \cdot P(Y| BB \times BB)] + [P(Bb \times Bb | X) \cdot P(Y| Bb \times Bb)] + [P(BB \times Bb | X) \cdot P(Y| BB \times Bb)] \\
> =& [(1/9)(0)] + [(4/9)(1/4)] + [(4/9)(0)] \\
> =& \dfrac{1}{9}
> \end{align*}$$
>
> Given that two parents have brown eyes, the probability of their first child having blue eyes is 1/9, or about 0.11.

**b)** Does the probability in part a) change if it is now known that the paternal grandfather had blue eyes? Justify your answer.

> [!success]- Answer
> Since the father has brown eyes, with a parent that has blue eyes (genotype $bb$), he must be genotype $Bb$, since he necessarily inherited one of his father's $b$ alleles.
>
> This changes $P(Bb \times Bb|X)$ from the previous solution. While $P(Bb |X)$ remains the same for the mother (2/3), $P(Bb |X, \text{pat. grandfather } bb)$ for the father is 1.
>
> $$\begin{align*}
> P(Bb \times Bb |X, \text{pat. gf } bb) &= P(\text{father } Bb | \text{X, pat. gf } bb) \times P(\text{mother } Bb \ | X, \text{pat. gf } bb) \\
> &= 1 \times \dfrac{2}{3} = \dfrac{2}{3}
> \end{align*}$$
>
> Substitute this value into the final equation from part a):
>
> $$\begin{align*}
> P(Y|X) =& 0 + [P(Bb \times Bb | X) \cdot P(Y| Bb \times Bb)] + 0 \\
> =& (2/3)(1/4) \\
> =& \dfrac{1}{6}
> \end{align*}$$
>
> The probability has changed from 1/9 to 1/6. Note that the probability is larger, which makes sense since the given information increases the probability that the father is $Bb$, rather than $BB$ (and $BB$ individuals cannot have blue-eyed children).

**c)** Given that their first child has brown eyes, what is the probability that their second child has blue eyes? Ignore the condition given in part b).

> [!success]- Answer
> This question builds on the scenario presented in part a), conditioning on the event that the first child has brown eyes in addition to the event that both parents have brown eyes.
>
> Let $Y^C$ represent the event of having a first child with brown eyes, and $Z$ represent the event of having a second child with blue eyes.
>
> ```text
> X, Yᶜ
> ├── BB × BB
> │   ├── Z
> │   └── Zᶜ
> ├── Bb × Bb
> │   ├── Z
> │   └── Zᶜ
> └── BB × Bb
> ├── Z
> └── Zᶜ
> ```
>
> Solve for $P(Z|X, Y^C)$.
>
> Start by writing out the total probability equation.
>
> $$\begin{align*}
> P(Z|X, Y^C) &= [P(BB \times BB | X, Y^C) \cdot (P(Z|BB \times BB, X, Y^C)] \\
> & \qquad + [P(Bb \times Bb | X, Y^C) \cdot (P(Z|Bb \times Bb, X, Y^C)] \\
> & \qquad + [P(BB \times Bb | X, Y^C) \cdot (P(Z|BB \times Bb, X, Y^C)]
> \end{align*}$$
>
> The second part of each term, the probability of Z given a combination of parental genotypes (and events $X$ and $Y^C$), can be calculated from the rules of genetics. Only a $Bb \times Bb$ pairing can potentially produce a blue-eyed child; $(P(Z|BB \times BB, X, Y^C) = 0$, $(P(Z|Bb \times Bb, X, Y^C) = 1/4$, $(P(Z|BB \times Bb, X, Y^C) = 0$.
>
> Substitute these values into the total probability equation and simplify.
>
> $$\begin{align*}
> P(Z|X, Y^C) &= [P(BB \times BB | X, Y^C)(0)] + [P(Bb \times Bb | X, Y^C)(1/4)] + [P(BB \times Bb | X, Y^C)(0)] \\
> &= P(Bb \times Bb | X, Y^C)(1/4)
> \end{align*}$$
>
> Find $P(Bb \times Bb | X, Y^C)$. This probability can be found using Bayes' Rule, with $Y^C$ being partitioned into the three different ways it can occur (i.e. the three possible genotype pairs).
>
> $$\begin{align*}
> P(Bb \times Bb | X, Y^C) &= \dfrac{P(Bb \times Bb | X) \cdot P(Y^C | Bb \times Bb, X)}{P(Y^C | X)}
> \end{align*}$$
>
> Note that the denominator, $P(Y^C|X)$, is the complement of the probability solved for in part a), $P(Y|X)$. Thus, $P(Y^C|X) = 1 - 1/9 = 8/9$. Alternatively, fully expand the denominator to solve for $P(Y^C|X)$:
>
> $$\begin{align*}
> P(Y^C|X) &= [(P(BB \times BB | X)) \cdot (P(Y^C | BB \times BB, X))] + [(P(BB \times Bb | X)) \cdot (P(Y^C | BB \times Bb, X))] \\
> & \qquad + [(P(Bb \times Bb | X)) \cdot (P(Y^C | Bb \times Bb, X))] \\
> &= \left[ \left(\dfrac{1}{3} \right)^{2} \times 1 \right] + \left[ (2) \left( \dfrac{1}{3}\right) \left(\dfrac{2}{3} \right) (1) \right] + \left[ \left(\dfrac{2}{3} \right)^{2}  \dfrac{3}{4} \right] \\
> & = \dfrac{1}{9} + \dfrac{4}{9} + \dfrac{3}{9} \\
> & = \dfrac{8}{9}
> \end{align*}$$
>
> Finish solving for $P(Bb \times Bb | X, Y^C)$:
>
> $$\begin{align*}
> P(Bb \times Bb | X, Y^C) &= \dfrac{P(Bb \times Bb | X) \cdot P(Y^C | Bb \times Bb, X)}{P(Y^C | X)} \\
> &= \dfrac{\left[ \left(\dfrac{2}{3} \right)^{2} \left( \dfrac{3}{4} \right) \right]}{\dfrac{8}{9}} = \dfrac{3}{8}
> \end{align*}$$
>
> Return to the simplified total probability equation.
>
> $$\begin{align*}
> P(Z|X, Y^C) &= P(Bb \times Bb | X, Y^C)(1/4) \\
> &= (3/8)(1/4) \\
> &= 3/32 = 0.09375
> \end{align*}$$

### Problem 2: Cat Genetics.

The gene that controls white coat color in cats, $KIT$, is known to be responsible for multiple phenotypes such as deafness and blue eye color. A dominant allele $W$ at one location in the gene has complete penetrance for white coat color; all cats with the $W$ allele have white coats. There is incomplete penetrance for blue eyes and deafness; not all white cats will have blue eyes and not all white cats will be deaf. However, deafness and blue eye color are strongly linked, such that white cats with blue eyes are much more likely to be deaf. The variation in penetrance for eye color and deafness may be due to other genes as well as environmental factors.

Suppose that 30% of white cats have one blue eye, while 10% of white cats have two blue eyes. About 73% of white cats with two blue eyes are deaf and 40% of white cats with one blue eye are deaf. Only 19% of white cats with other eye colors are deaf. 

Create a simulated dataset of 100,000 white cats to answer the following questions.

> [!success]- Answer
> The structure of the simulation is essentially identical to that used in the two previous labs. Eye color is assigned using only the `rng.choice()` command, while deafness and blindness are assigned with `if` statements. Note how blindness must be assigned conditional on both deafness and eye color.
>
> ```python
> # define parameters
> population_size = 100000
>
> # number of blue eyes
> blue_one = 0.30
> blue_two = 0.10
> blue_zero = 1 - blue_one - blue_two
>
> # probability of deafness, by number of blue eyes
> p_deaf = {0: 0.19, 1: 0.40, 2: 0.73}
>
> # probability of blindness among deaf cats, by number of blue eyes
> p_blind_if_deaf = {0: 0.20, 1: 0.40, 2: 0.20}
> p_blind_if_not_deaf = 0.10
>
> # create empty arrays to store results
> deafness = np.empty(population_size, dtype=int)
> blindness = np.empty(population_size, dtype=int)
>
> # set the seed
> rng = book_rng(2018)
>
> # assign number of blue eyes
> blue_eyes = rng.choice([0, 1, 2], size=population_size, p=[blue_zero, blue_one, blue_two])
>
> # assign deafness
> for k in range(population_size):
>     p = p_deaf[blue_eyes[k]]
>     deafness[k] = rng.choice([0, 1], p=[1 - p, p])
>
> # assign blindness
> for k in range(population_size):
>     if deafness[k] == 1:
>         p = p_blind_if_deaf[blue_eyes[k]]
>     else:
>         p = p_blind_if_not_deaf
>     blindness[k] = rng.choice([0, 1], p=[1 - p, p])
> ```

**a)** Calculate the prevalence of deafness among white cats.

> [!success]- Answer
> The prevalence of deafness among white cats is 0.307.
>
> ```python
> deafness.sum() / population_size
> ```
>
> Output:
>
> ```text
> np.float64(0.30659)
> ```

**b)** Given that a white cat is deaf, what is the probability that it has two blue eyes?

> [!success]- Answer
> The probability that a white cat has two blue eyes given that it is deaf is 0.237.
>
> ```python
> ((blue_eyes == 2) & (deafness == 1)).sum() / (deafness == 1).sum()
> ```
>
> Output:
>
> ```text
> np.float64(0.23745066701457973)
> ```

**c)** Suppose that deaf, white cats have an increased chance of being blind, but that the prevalence of blindness differs according to eye color. While deaf, white cats with two blue eyes or two non-blue eyes have probability 0.20 of developing blindness, deaf and white cats with one blue eye have probability 0.40 of developing blindness. White cats that are not deaf have probability 0.10 of developing blindness, regardless of their eye color.

**i.** What is the prevalence of blindness among deaf, white cats?

> [!success]- Answer
> The prevalence of blindness among deaf, white cats is 0.276.
>
> ```python
> ((blindness == 1) & (deafness == 1)).sum() / (deafness == 1).sum()
> ```
>
> Output:
>
> ```text
> np.float64(0.2764278026028246)
> ```

**ii.** What is the prevalence of blindness among white cats?

> [!success]- Answer
> The prevalence of blindness among white cats is 0.155.
>
> ```python
> blindness.sum() / population_size
> ```
>
> Output:
>
> ```text
> np.float64(0.15529)
> ```

**iii.** Given that a cat is white and blind, what is the probability that it has two blue eyes?

> [!success]- Answer
> The probability a cat has two blue eyes given it is white and blind is 0.113.
>
> ```python
> ((blue_eyes == 2) & (blindness == 1)).sum() / (blindness == 1).sum()
> ```
>
> Output:
>
> ```text
> np.float64(0.11282117328868568)
> ```

**iv.** What is the probability that a white cat has one blue eye and one non-blue eye, given that it is not blind?

> [!success]- Answer
> The probability that a cat with one blue eye and one non-blue eye, given that it is not blind, is 0.276. The algebraic solution to this problem is shown as Example 2.58 in the text.
>
> ```python
> ((blue_eyes == 1) & (blindness == 0)).sum() / (blindness == 0).sum()
> ```
>
> Output:
>
> ```text
> np.float64(0.27559754235181305)
> ```

**d)** The following two questions are not solved in the text. Solve the answers algebraically, then check the answers with the results of the simulation.

**i.** What is the prevalence of two blue eyes among white cats that are both deaf and blind?

> [!success]- Answer
> Let $D$ represent the event that a white cat is deaf. Let $B_2$ represent the event that a white cat has two blue eyes. Let $L$ represent the event that a white cat is blind.
>
> $$\begin{align*}
> P(B_2 | L, D) =& \frac{P(L \text{ and } D \text{ and } B_2)}{P(L \text{ and } D)} \\
> =& \frac{P(L | D, B_2)P(D \text{ and } B_2)}{P(L \text{ and } D)} \\
> =& \frac{P(L | D, B_2)P(B_2 | D)P(D)}{P(L | D)P(D)} \\
> =& \frac{(0.20)(0.238)(0.307)}{(0.278)(0.307)} \\
> =& 0.171
> \end{align*}$$
>
> ```python
> blind_and_deaf = (blindness == 1) & (deafness == 1)
> ((blue_eyes == 2) & blind_and_deaf).sum() / blind_and_deaf.sum()
> ```
>
> Output:
>
> ```text
> np.float64(0.17297935103244838)
> ```

**ii.** Given that a white cat has two blue eyes, what is the probability that it is deaf and blind?

> [!success]- Answer
> $$\begin{align*}
> P(L \text{ and } D|B_2) =& \frac{P(L \text{ and } D \text{ and } B_2)}{P(B_2)} \\
> =& \frac{P(L | D, B_2)P(D \text{ and } B_2)}{P(B_2)} \\
> =& \frac{P(L | D, B_2)P(B_2 | D)P(D)}{P(B_2)} \\
> =& \frac{(0.20)(0.238)(0.307)}{0.10} \\
> =& 0.146
> \end{align*}$$
>
> ```python
> ((blue_eyes == 2) & blind_and_deaf).sum() / (blue_eyes == 2).sum()
> ```
>
> Output:
>
> ```text
> np.float64(0.14652673663168417)
> ```

---

[← Lab 3: Positive Predictive Value (Bayes' Theorem)](2-3_ppv.md) · [All labs](labs.md) · [Lab notes →](3-0_lab_notes.md)
