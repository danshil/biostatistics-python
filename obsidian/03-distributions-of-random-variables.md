# Chapter 3: Distributions of random variables

[← Chapter 2: Probability](02-probability.md) · [Contents](00-contents.md) · [Chapter 4: Foundations for inference →](04-foundations-for-inference.md)

When planning clinical research studies, investigators try to anticipate the results they might see under certain hypotheses. The treatments for some forms of cancer, such as advanced lung cancer, are only effective in a small percentage of patients: typically 20% or less. Suppose that a study testing a new treatment will be conducted on 20 participants, where the working assumption is that 20% of the patients will respond to the treatment. How might the possible outcomes of the study be represented, along with their probabilities? It is possible to express various outcomes using the probability notation in the previous chapter, e.g. if $A$ were the event that one patient responds to treatment, but this would quickly become unwieldy.  
Instead, the anticipated outcome in the study can be represented as a **random variable**, which numerically summarizes the possible outcomes of a random experiment. For example, let $X$ represent the number of patients who respond to treatment; a numerical value $x$ can be assigned to each possible outcome, and the probabilities of $1, 2, \dots, x$ patients having a good response can be expressed as $P(X = 1), P(X = 2), \dots , P(X = x)$. The distribution of a random variable specifies the probability of each possible outcome associated with the random variable.  
This chapter will begin by outlining general properties of random variables and their distributions. The rest of the chapter discusses specific named distributions that are commonly used throughout probability and statistics.

## 3.1 Random variables

### 3.1.1 Distributions of random variables

Formally, a random variable assigns numerical values to the outcome of a random phenomenon, and is usually written with a capital letter such as $X$, $Y$, or $Z$.

If a coin is tossed three times, the outcome is the sequence of observed heads and tails. One such outcome might be TTH: tails on the first two tosses, heads on the third. If the random variable $X$ is the number of heads for the three tosses, $X=1$; if $Y$ is the number of tails, then $Y=2$. For the sequence THT, only the order has changed, but the values of $X$ and $Y$ remain the same. For the sequence HHH, however, $X=3$ and $Y=0$. Even in this simple setting, is possible to define other random variables; for example, if $Z$ is the toss when the first H occurs, then $Z=3$ for the first set of tosses (TTH) and 1 for the third set (HHH).

![Possible outcomes for number of heads in three tosses of a coin.|494](images/cointoss.webp)

**Figure 3.1:** Possible outcomes for number of heads in three tosses of a coin. ^fig-3-1

If probabilities can be assigned to the outcomes in a random phenomenon or study, then those can be used to assign probabilities to values of a random variable. Using independence, $P(\text{HHH}) = (1/2)^3 = 1/8$. Since $X$ in the above example can only be three if the three tosses are all heads, $P(X=3) = 1/8$. The distribution of a random variable is the collection of probabilities for all of the variable’s unique values. [Figure 3.1](#^fig-3-1) shows the eight possible outcomes when a coin is cossed three times: TTT, HTT, THT, TTH, HHT, HTH, THH, HHH. For the first set of tosses, $X = 0$; for the next three, $X=1$, then $X=2$ for the following three tosses and $X=3$ for the last set (HHH).

Using independence again, each of the 8 outcomes have probability 1/8, so $P(X = 0) = P(X = 3) = 1/8$ and $P(X = 1) = P(X = 2) = 3/8$. [Figure 3.2](#^fig-3-2) shows the probability distribution for $X$. Probability distributions for random variables follow the rules for probability; for instance, the sum of the probabilities must be 1.00. The possible outcomes of $X$ are labeled with a corresponding lower case letter $x$ and subscripts. The values of X are $x_1=0$, $x_2=1$, $x_3 = 2$, and $x_4 = 3$; these occur with probabilities $1/8$, $3/8$, $3/8$ and $1/8$.

| $i$ | 1 | 2 | 3 | 4 | Total |
| --- | --: | --: | --: | --: | --- |
| $x_i$ | 0 | 1 | 2 | 3 | – |
| $P(X = x_i)$ | 1/8 | 3/8 | 3/8 | 1/8 | 8/8 = 1.00 |

**Figure 3.2:** Tabular form for the distribution of the number of heads in three coin tosses. ^fig-3-2

![Bar plot of the distribution of the number of heads in three coin tosses.|362](images/barplotcointossing.webp)

**Figure 3.3:** Bar plot of the distribution of the number of heads in three coin tosses. ^fig-3-3

Bar graphs can be used to show the distribution of a random variable. [Figure 3.3](#^fig-3-3) is a bar graph of the distribution of $X$ in the coin tossing example. When bar graphs are used to show the distribution of a dataset, the heights of the bars show the frequency of observations; in contrast, bar heights for a probability distribution show the probabilities of possible values of a random variable.

$X$ is an example of a **discrete random variable** since it takes on a finite number of values.[^1] A **continuous random variable** can take on any real value in an interval.

In the hypothetical clinical study described at the beginning of this section, how unlikely would it be for 12 or more patients to respond to the treatment, given that only 20% of patients are expected to respond? Suppose $X$ is a random variable that will denote the possible number of responding patients, out of a total of 20. $X$ will have the same probability distribution as the number of heads in a 20 tosses of a weighted coin, where the probability of landing heads is 0.20. The graph of the probability distribution for $X$ in [Figure 3.4](#^fig-3-4) can be used to approximate this probability. The event of 12 or more consists of nine values (12, 13, …, 20); the graph shows that the probabilities for each value is extremely small, so the chance of 12 or more responses must be less than 0.01.[^2]

![Bar plot of the distribution of the number of responses in a study with 20 participants and response probability 0.20|500](images/distrespclinstudy.webp)

**Figure 3.4:** Bar plot of the distribution of the number of responses in a study with 20 participants and response probability 0.20 ^fig-3-4

### 3.1.2 Expectation

Just like distributions of data, distributions of random variables also have means, variances, standard deviations, medians, etc.; these characteristics are computed a bit differently for random variables. The mean of a random variable is called its **expected value** and written $E(X)$. To calculate the mean of a random variable, multiply each possible value by its corresponding probability and add these products.

> [!abstract] Expected value of a discrete random variable
> If $X$ takes on outcomes $x_1$, ..., $x_k$ with probabilities $P(X=x_1)$, ..., $P(X=x_k)$, the expected value of $X$ is the sum of each outcome multiplied by its corresponding probability:
>
> $$
> \begin{align*}
> E(X)    &= x_1 P(X=x_1) + \cdots + x_k P(X=x_k) \\
> &= \sum_{i=1}^{k}x_iP(X=x_i). \tag{3.1}
> \end{align*}
> $$
>
> The Greek letter $\mu$ may be used in place of the notation $E(X)$.

> [!example] Example 3.2
> **Question.** Calculate the expected value of $X$, where $X$ represents the number of heads in three tosses of a fair coin.
>
> **Answer.**
>
> $X$ can take on values 0, 1, 2, and 3. The probability of each $x_k$ is given in [Figure 3.2](#^fig-3-2).
>
> $$
> \begin{align*}
> E(X) &= x_1 P(X = x_1) + \dots + x_k P(X = x_k) \\
> &= (0)(P(X=0)) + (1)(P(X=1)) + (2)(P(X=2)) + (3)(P(X = 3)) \\
> &= (0)(1/8) + (1)(3/8) + (2)(3/8) + (3)(1/8) = 12/8 \\
> &= 1.5.
> \end{align*}
> $$
>
> The expected value of $X$ is 1.5.

The expected value for a random variable represents the average outcome. For example, $E(X)=1.5$ represents the average number of heads in three tosses of a coin, if the three tosses were repeated many times.[^3] It often happens with discrete random variables that the expected value is not precisely one of the possible outcomes of the variable.

> [!info] Notation: $\text{E}(X)$: Expected Value of $X$

> [!question] Guided practice 3.3
> Calculate the expected value of $Y$, where $Y$ represents the number of heads in three tosses of an unfair coin, where the probability of heads is 0.70.
>
> > [!success]- Answer
> > First, calculate the probability distribution. $P(Y=0) = (1 - 0.70)^3 = 0.027$ and $P(Y=3) = (0.70)^3 = 0.343.$ Note that there are three ways to obtain 1 head (HTT, THT, TTH), thus, $P(Y=1) = (3)(0.70)(1 - 0.70)^2 = 0.189$. By the same logic, $P(Y = 2) = (3)(0.70)^2( 1- 0.70) = 0.441$. Thus, $E(Y) = (0)(0.027) + (1)(0.189) + (2)(0.441) + (3)(0.343) = 2.1$. The expected value of $Y$ is 2.1.

### 3.1.3 Variability of random variables

The variability of a random variable can be described with variance and standard deviation. For data, the variance is computed by squaring deviations from the mean ($x_i - \mu$) and then averaging over the number of values in the dataset ([Section 1.4.2](01-introduction-to-data.md#1.4.2%20Measures%20of%20spread%20standard%20deviation%20and%20interquartile%20range)).

In the case of a random variable, the squared deviations from the mean of the random variable are used instead, and their sum is weighted by the corresponding probabilities. This weighted sum of squared deviations equals the variance; the standard deviation is the square root of the variance.

> [!abstract] Variance of a discrete random variable
> If $X$ takes on outcomes $x_1$, ..., $x_k$ with probabilities $P(X=x_1)$, …, $P(X=x_k)$ and expected value $\mu=E(X)$, then the variance of $X$, denoted by $\text{Var}(X)$ or $\sigma^2$, is
>
> $$
> \begin{align*}
> Var(X) &= (x_1-\mu)^2 P(X=x_1) + \cdots  + (x_k-\mu)^2 P(X=x_k) \\
> &= \sum_{i=1}^{k} (x_i - \mu)^2 P(X=x_i). \tag{3.4}
> \end{align*}
> $$
>
> The standard deviation of $X$, labeled $SD(X)$ or $\sigma$, is the square root of the variance.

> [!info] Notation: $\text{Var}(X)$: Variance of $X$

The variance of a random variable can be interpreted as the expectation of the terms $(x_i - \mu)^2$; i.e., $\sigma^2 = E(X - \mu)^2$. While this compact form is not useful for direct computation, it can be helpful for understanding the concept of variability in the context of a random variable; variance is simply the average of the deviations from the mean.

> [!example] Example 3.5
> **Question.** Compute the variance and standard deviation of $X$, the number of heads in three tosses of a fair coin.
>
> **Answer.**
>
> In the formula for the variance, $k = 4$ and $\mu_X = E(X) = 1.5$.
>
> $$
> \begin{align*}
> \sigma_X^2 &= (x_1-\mu_X)^2P(X=x_1) + \cdots  + (x_4-\mu)^2 P(X=x_4) \\
> &= (0- 1.5)^2(1/8) + (1 - 1.5)^2 (3/8) +
>     (2 -1.5)^2 (3/8) + (3-1.5)^2 (1/8) \\
> &= 3/4.
> \end{align*}
> $$
>
> The variance is $3/4 = 0.75$ and the standard deviation is $\sqrt{3/4} = 0.866$.

The coin tossing scenario provides a simple illustration of the mean and variance of a random variable. For the rest of this section, a more realistic example will be discussed—calculating expected health care costs.

In most typical health insurance plans in the United States, members of the plan pay annually in three categories: a monthly premium, a deductible amount that members pay each year before the insurance covers service, and “out-of-pocket” costs which include co-payments for each physician visit or prescription.[^4] Picking a new health plan involves estimating costs for the next year based on a person’s best guess at the type and number of services that will be needed.

In 2015, Harvard University offered several alternative plans to its employees. In the Health Maintenance Organization (HMO) plan for employees earning less than \$70,000 per year, the monthly premium was \$79, and the co-payment for each office visit or physical therapy session was \$20. After a new employee examined her health records for the last 10 years, she noticed that in three of the 10 years, she visited the office of her primary care physician only once, for one annual physical. In four of the 10 years, she visited her physician three times: once for a physical, and twice for cases of the flu. In two of the years, she had four visits. In one of the 10 years, she experienced a knee injury that required 3 office visits and 5 physical therapy sessions.

> [!example] Example 3.6
> **Question.** Ignoring the cost of prescription drugs, over-the-counter medications, and the annual deductible amount, calculate the expectation and the standard deviation of the expected annual health care cost for this employee.
>
> **Answer.**
>
> Let the random variable $X$ denote annual health care costs, where $x_i$ represents the costs in a year for $i$ number of visits. If the last ten years are an accurate picture of annual costs for this employee, $X$ will have four possible values.
>
> The total cost of the monthly premiums in a single year is $12 \times \$79 = \$948$. The cost of each visit is \$20, so the total visit cost for a year is \$20 times the number of visits.
>
> For example, the first column in the table contains information about the years in which the employee had one office visit. Adding the \$948 for the annual premium and \$20 for one visit results in $x_{1}=\$968$; $P(X=x_{i}) = 3/10 = 0.30$.
>
> | $i$ | 1 | 2 | 3 | 4 | Sum |
> | --- | --: | --: | --: | --: | --: |
> | Number of visits | 1 | 3 | 4 | 8 |  |
> | $x_i$ | 968 | 1008 | 1028 | 1108 |  |
> | $P(X=x_i)$ | 0.30 | 0.40 | 0.20 | 0.10 | 1.00 |
> | $x_i P(X=x_i)$ | 290.40 | 403.20 | 205.60 | 110.80 | 1010.00 |
>
> The expected cost of health care for a year, $\sum_i x_i P(X = x_i)$, is $\mu=\$1010.00$.
>
> | $i$ | 1 | 2 | 3 | 4 | Sum |
> | --- | --: | --: | --: | --: | --: |
> | Number of visits | 1 | 3 | 4 | 8 |  |
> | $x_i$ | 968 | 1008 | 1028 | 1108 |  |
> | $P(X=x_i)$ | 0.30 | 0.40 | 0.20 | 0.10 | 1.00 |
> | $(x_i)P(X=x_i)$ | 290.40 | 403.20 | 205.60 | 110.80 | 1010.00 |
> | $x_i - \mu$ | -42.00 | -2.00 | 18.00 | 98.00 |  |
> | $(x_i - \mu)^2$ | 1764.00 | 4.00 | 324.00 | 9604 |  |
> | $(x_i - \mu)^2 P(X=x_i)$ | 529.20 | 1.60 | 64.80 | 960.40 | 1556.00 |
>
> The variance of $X$, $\sum_i (x_i - \mu)^2 P(X = x_i)$, is $\sigma^2 = 1556.00$, and the standard deviation is $\sigma = \$39.45$.[^5]

^eq-3-6

### 3.1.4 Linear combinations of random variables

Sums of random variables arise naturally in many problems. In the health insurance example, the amount spent by the employee during her next five years of employment can be represented as $X_1 + X_2 + X_3 + X_4 + X_5$, where $X_1$ is the cost of the first year, $X_2$ the second year, etc. If the employee’s domestic partner has health insurance with another employer, the total annual cost to the couple would be the sum of the costs for the employee ($X$) and for her partner ($Y$), or $X + Y$. In each of these examples, it is intuitively clear that the average cost would be the sum of the average of each term.

Sums of random variables represent a special case of linear combinations of variables.

> [!abstract] Linear combinations of random variables and their expected values
> If $X$ and $Y$ are random variables, then a linear combination of the random variables is given by
>
> $$
> aX + bY,
> $$
>
> where $a$ and $b$ are constants. The mean of a linear combination of random variables is
>
> $$
> E(aX + bY) = aE(X) + bE(Y) = a\mu_X + b\mu_Y.
> $$

The formula easily generalizes to a sum of any number of random variables. For example, the average health care cost for 5 years, given that the cost for services remains the same, is

$$
E(X_1 + X_2 + X_3 + X_4 + X_5) = E(5 X_1) = 5E(X_1) =(5)(1010) = \$5,050.
$$

The formula implies that for a random variable $Z$, $E(a + Z) = a + E(Z)$. This could have been used when calculating the average health costs for the employee by defining $a$ as the fixed cost of the premium ($a=\$948$) and $Z$ as the cost of the physician visits. Thus, the total annual cost for a year could be calculated as: $E(a + Z) = a + E(Z) = \$948 + E(Z) = \$948 + .30(1 \times \$20) + .40(3 \times \$20) + .20(4 \times \$20) + 0.10(8 \times \$20)= \$1,010.00$.

> [!question] Guided practice 3.7
> Suppose the employee will begin a domestic partnership in the next year. Although she and her companion will begin living together and sharing expenses, they will each keep their existing health insurance plans; both, in fact, have the same plan from the same employer. In the last five years, her partner visited a physician only once in four of the ten years, and twice in the other six years. Calculate the expected total cost of health insurance to the couple in the next year.
>
> > [!success]- Answer
> > Let $X$ represent the costs for the employee and $Y$ represent the costs for her partner. $E(X) = \$1,010.00$, as previously calculated. $E(Y) = 948 + 0.4(1 \times \$20) + 0.6(2 \times \$20) = \$980.00$. Thus, $E(X + Y) = E(X) + E(Y) = \$1,010.00 + \$980.00 = \$1,990.00$.

^eq-3-7

Calculating the variance and standard deviation of a linear combination of random variables requires more care. The formula given here requires that the random variables in the linear combination be independent, such that an observation on one of the variables provides no information about the value of the other variable.

> [!abstract] Variability of linear combinations of random variables
> $$
> \text{Var}(aX + bY) = a^2 \text{Var}(X) + b^2\text{Var}(Y).
> $$
>
> This equation is valid only if the random variables are independent of each other.

For the transformation $a + bZ$, the variance is $b^{2} \text{Var}(Z)$, since a constant $a$ has variance 0. When $b = 1$, variance of $a + Z$ is $\text{Var}(Z)$—adding a constant to a random variable has no effect on the variability of the random variable.

> [!example] Example 3.8
> **Question.** Calculate the variance and standard deviation for the combined cost of next year’s health care for the two partners, assuming that the costs for each person are independent.
>
> **Answer.**
>
> Let $X$ represent the sum of costs for the employee and $Y$ the sum of costs for her partner.
>
> First, calculate the variance of health care costs for the partner. The partner’s costs are the sum of the annual fixed cost and the variable annual costs, so the variance will simply be the variance of the variable costs. If $Z$ represents the component of the variable costs, $E(Z) = 0.4(1 \times \$20) + 0.6(2 \times \$20) = \$8 + \$24 = \$32$. Thus, the variance of $Z$ equals
>
> $$
> \text{Var}(Z) = 0.4(20 - 32)^2 + 0.6(40 - 32)^2 = 96.
> $$
>
> Under the assumption of independence, Var$(X + Y)$ = $\text{Var}(X) + \text{Var}(Y) = 1556 + 96 = 1652$, and the standard deviation is $\sqrt{1652} = \$40.64$.

^eq-3-8

The example of health insurance costs has been simplified to make the calculations clearer. It ignores the fact that many plans have a deductible amount, and that plan members pay for services at different rates before and after the deductible has been reached. Often, insured individuals no longer need to pay for services at all once a maximum amount has been reached in a year. The example also assumes that the proportions of number of physician visits per year, estimated from the last 10 years, can be treated as probabilities measured without error. Had a different timespan been chosen, the proportions might well have been different.

It also relies on the assumption that health care costs for the two partners are independent. Two individuals living together may pass on infectious diseases like the flu, or may participate together in activities that lead to similar injuries, such as skiing or long distance running. [Section 3.6](#3.6%20Distributions%20for%20pairs%20of%20random%20variables) shows how to adjust a variance calculation when independence is unrealistic.

## 3.2 Binomial distribution

The hypothetical clinical study and coin tossing example discussed earlier in this chapter are both examples of experiments that can be modeled with a binomial distribution. The binomial distribution is a more general case of another named distribution, the Bernoulli distribution.

### 3.2.1 Bernoulli distribution

Psychologist Stanley Milgram began a series of experiments in 1963 to study the effect of authority on obedience. In a typical experiment, a participant would be ordered by an authority figure to give a series of increasingly severe shocks to a stranger. Milgram found that only about 35% of people would resist the authority and stop giving shocks before the maximum voltage was reached. Over the years, additional research suggested this number is approximately consistent across communities and time.[^6]

Each person in Milgram’s experiment can be thought of as a **trial**. Suppose that a trial is labeled a **success** if the person refuses to administer the worst shock. If the person does administer the worst shock, the trial is a **failure**. The **probability of a success** can be written as $p=0.35$. The probability of a failure is sometimes denoted with $q=1-p$.

When an individual trial only has two possible outcomes, it is called a **Bernoulli random variable**. It is arbitrary as to which outcome is labeled success.

Bernoulli random variables are often denoted as `1` for a success and `0` for a failure. Suppose that ten trials are observed, of which 6 are successes and 4 are failures:

`0` `1` `1` `1` `1` `0` `1` `1` `0` `0`.

The **sample proportion**, $\hat{p}$, is the sample mean of these observations:

$$
\begin{align*}
\hat{p} = \frac{\text{\# of successes}}{\text{\# of trials}} = \frac{0+1+1+1+1+0+1+1+0+0}{10} = 0.6.
\end{align*}
$$

Since `0` and `1` are numerical outcomes, the mean and standard deviation of a Bernoulli random variable can be defined. If ${p}$ is the true probability of a success, then the mean of a Bernoulli random variable $X$ is given by

$$
\begin{align*}
\mu = E[X] &= P(X=0)\times0 + P(X=1)\times1 \\
&= (1-p)\times0 + p\times 1 = 0+p = p.
\end{align*}
$$

Similarly, the variance of $X$ can be computed:

$$
\begin{align*}
\sigma^2 &= {P(X=0)(0-p)^2 + P(X=1)(1-p)^2} \\
&= {(1-p)p^2 + p(1-p)^2} = {p(1-p).}
\end{align*}
$$

The standard deviation is $\sigma=\sqrt{p(1-p)}$.

> [!abstract] Bernoulli random variable
> If $X$ is a random variable that takes value 1 with probability of success $p$ and 0 with probability $1-p$, then $X$ is a Bernoulli random variable with mean $p$ and standard deviation $\sqrt{p(1-p)}$.

Suppose $X$ represents the outcome of a single toss of a fair coin, where heads is labeled success. $X$ is a Bernoulli random variable with probability of success $p = 0.50$; this can be expressed as $X \sim \text{Bern}(p)$, or specifically, $X \sim \text{Bern}(0.50)$. It is essential to specify the probability of success when characterizing a Bernoulli random variable. For example, although the outcome of a single toss of an unfair coin can also be represented by a Bernoulli, it will have a different probability distribution since $p$ does not equal 0.50 for an unfair coin.

The success probability $p$ is the **parameter** of the distribution, and identifies a specific Bernoulli distribution out of the entire family of Bernoulli distributions where $p$ can be any value between 0 and 1 (inclusive).

> [!info] Notation: $\text{Bern}(p)$: Bernoulli dist. with $p$ prob. of success

> [!example] Example 3.9
> **Question.** Suppose that four individuals are randomly selected to participate in Milgram’s experiment. What is the chance that there will be exactly one successful trial, assuming independence between trials? Suppose that the probability of success remains 0.35.
>
> **Answer.**
>
> Consider a scenario in which there is one success (i.e., one person refuses to give the strongest shock). Label the individuals as $A$, $B$, $C$, and $D$:
>
> $$
> \begin{align*}
> &P(A=\text{\texttt{refuse}},\text{ }B=\text{\texttt{shock}},\text{ }C=\text{\texttt{shock}},\text{ }D=\text{\texttt{shock}}) \\
> &\quad =  P(A=\text{\texttt{refuse}})\ P(B=\text{\texttt{shock}})\ P(C=\text{\texttt{shock}})\ P(D=\text{\texttt{shock}}) \\
> &\quad =  (0.35)  (0.65)  (0.65)  (0.65) = (0.35)^1 (0.65)^3 = 0.096.
> \end{align*}
> $$
>
> However, there are three other possible scenarios: either $B$, $C$, or $D$ could have been the one to refuse. In each of these cases, the probability is also $(0.35)^1(0.65)^3$. These four scenarios exhaust all the possible ways that exactly one of these four people could refuse to administer the most severe shock, so the total probability of one success is $(4)(0.35)^1(0.65)^3 = 0.38$.

^eq-3-9

### 3.2.2 The binomial distribution

The Bernoulli distribution is unrealistic in all but the simplest of settings. However, it is a useful building block for other distributions. The **binomial distribution** describes the probability of having exactly $k$ successes in $n$ independent Bernoulli trials with probability of a success $p$. In [Example 3.9](#^eq-3-9), the goal was to calculate the probability of 1 success out of 4 trials, with probability of success 0.35 ($n=4$, $k=1$, $p=0.35$).

Like the Bernoulli distribution, the binomial is a discrete distribution, and can take on only a finite number of values. A binomial variable has values 0, 1, 2, …, $n$.

A general formula for the binomial distribution can be developed from re-examining [Example 3.9](#^eq-3-9). There were four individuals who could have been the one to refuse, and each of these four scenarios had the same probability. Thus, the final probability can be written as:

$$
\begin{align*}
[\text{\# of scenarios}] \times P(\text{single scenario}.) \tag{3.10}
\end{align*}
$$

^eq-3-10

The first component of this equation is the number of ways to arrange the $k=1$ successes among the $n=4$ trials. The second component is the probability of any of the four (equally probable) scenarios.

Consider $P($single scenario$)$ under the general case of $k$ successes and $n-k$ failures in the $n$ trials. In any such scenario, the Multiplication Rule for independent events can be applied:

$$
\begin{align*}
p^k(1-p)^{n-k}.
\end{align*}
$$

Secondly, there is a general formula for the number of ways to choose $k$ successes in $n$ trials, i.e. arrange $k$ successes and $n-k$ failures:

$$
\begin{align*}
{n\choose k} = \frac{n!}{k!(n-k)!}.
\end{align*}
$$

The quantity ${n\choose k}$ is read **n choose k**.[^7] The exclamation point notation (e.g. $k!$) denotes a **factorial** expression.[^8]

Using the formula, the number of ways to choose $k=1$ successes in $n=4$ trials can be computed as:

$$
\begin{align*}
{4 \choose 1} = \frac{4!}{1!(4-1)!} =  \frac{4!}{1!3!} 
    = \frac{4\times3\times2\times1}{(1)(3\times2\times1)} = 4.
\end{align*}
$$

Substituting $n$ choose $k$ for the number of scenarios and $p^k(1-p)^{n-k}$ for the single scenario probability in Equation ([3.10](#^eq-3-10)) yields the general binomial formula.

> [!abstract] Binomial distribution
> Suppose the probability of a single trial being a success is $p$. The probability of observing exactly $k$ successes in $n$ independent trials is given by
>
> $$
> \begin{align*}
> P(X = k) = {n\choose k}p^k(1-p)^{n-k} = \frac{n!}{k!(n-k)!}p^k(1-p)^{n-k}. \tag{3.11}
> \end{align*}
> $$
>
> Additionally, the mean, variance, and standard deviation of the number of observed successes are, respectively
>
> $$
> \begin{align*}
> \mu &= np
>   &\sigma^2 &= np(1-p)
>   &\sigma &= \sqrt{np(1-p)}. \tag{3.12}
> \end{align*}
> $$
>
> A binomial random variable $X$ can be expressed as $X \sim \text{Bin}(n, p)$.

^eq-3-12

> [!info] Notation: $\text{Bin}(n, p)$: Binomial dist. with $n$ trials & $p$ prob. of success

> [!abstract] Is it binomial? Four conditions to check.
> (1) The trials are independent.
> (2) The number of trials, $n$, is fixed.
> (3) Each trial outcome can be classified as a *success* or *failure*.
> (4) The probability of a success, $p$, is the same for each trial.

> [!example] Example 3.13
> **Question.** What is the probability that 3 of 8 randomly selected participants will refuse to administer the worst shock?
>
> **Answer.**
>
> First, check the conditions for applying the binomial model. The number of trials is fixed ($n=8$) and each trial outcome can be classified as either success or failure. The sample is random, so the trials are independent, and the probability of success is the same for each trial.
>
> For the outcome of interest, $k=3$ successes occur in $n=8$ trials, and the probability of a success is $p=0.35$. Thus, the probability that 3 of 8 will refuse is given by
>
> $$
> \begin{align*}
> P(X =3) = { 8 \choose 3}(0.35)^3(1-0.35)^{8-3}
>         &= \frac{8!}{3!(8-3)!}(0.35)^3(1-0.35)^{8-3} \\
> &= (56)(0.35)^3(0.65)^5 \\
> &= 0.28.
> \end{align*}
> $$

> [!tip]- Code: Binomial probabilities
>
> > [!example]+ Python
> > ```python
> > from scipy.stats import binom
> >
> > print(f"P(X = 3)  = {binom.pmf(3, n=8, p=0.35):.4f}")
> > print(f"P(X <= 3) = {binom.cdf(3, n=8, p=0.35):.4f}")
> > print(f"P(X > 3)  = {binom.sf(3, n=8, p=0.35):.4f}")  # sf is 1 - cdf
> > ```
> >
> > Output:
> >
> > ```text
> > P(X = 3)  = 0.2786
> > P(X <= 3) = 0.7064
> > P(X > 3)  = 0.2936
> > ```
>
> > [!example]- TypeScript
> > ```typescript
> > import jStat from "jstat";
> >
> > const [n, p] = [8, 0.35];
> > console.log(`P(X = 3)  = ${jStat.binomial.pdf(3, n, p).toFixed(4)}`);
> > console.log(`P(X <= 3) = ${jStat.binomial.cdf(3, n, p).toFixed(4)}`);
> > console.log(`P(X > 3)  = ${(1 - jStat.binomial.cdf(3, n, p)).toFixed(4)}`);
> > ```
> >
> > Output:
> >
> > ```text
> > P(X = 3)  = 0.2786
> > P(X <= 3) = 0.7064
> > P(X > 3)  = 0.2936
> > ```
>
> > [!example]- Rust
> > ```rust
> > use statrs::distribution::{Binomial, Discrete, DiscreteCDF};
> >
> > fn main() {
> >     let x = Binomial::new(0.35, 8).unwrap(); // note the order: p, then n
> >     println!("P(X = 3)  = {:.4}", x.pmf(3));
> >     println!("P(X <= 3) = {:.4}", x.cdf(3));
> >     println!("P(X > 3)  = {:.4}", x.sf(3)); // sf is 1 - cdf
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > P(X = 3)  = 0.2786
> > P(X <= 3) = 0.7064
> > P(X > 3)  = 0.2936
> > ```
>
> File: `c03_binomial`. [Setup and helper code](11-code-setup.md)

> [!example] Example 3.14
> **Question.** What is the probability that at most 3 of 8 randomly selected participants will refuse to administer the worst shock?
>
> **Answer.**
>
> The event of at most 3 out of 8 successes can be thought of as the combined probability of 0, 1, 2, and 3 successes. Thus, the probability that at most 3 of 8 will refuse is given by:
>
> $$
> \begin{align*}
> P(X \leq 3) &= P(X = 0) + P(X = 1) + P(X = 2) + P(X = 3) \\
> &= { 8 \choose 0}(0.35)^0(1-0.35)^{8-0} + { 8 \choose 1}(0.35)^1(1-0.35)^{8-1} \\
> & \qquad + { 8 \choose 2}(0.35)^2(1-0.35)^{8-2} + { 8 \choose 3}(0.35)^3(1-0.35)^{8-3} \\
> &= (1)(0.35)^0(1-0.35)^{8} + (8)(0.35)^1(1-0.35)^{7} \\
> & \qquad + (28)(0.35)^2(1-0.35)^{6} + (56)(0.35)^3(1-0.35)^{5} \\
> &= 0.706.
> \end{align*}
> $$

> [!example] Example 3.15
> **Question.** If 40 individuals were randomly selected to participate in the experiment, how many individuals would be expected to refuse to administer the worst shock? What is the standard deviation of the number of people expected to refuse?
>
> **Answer.**
>
> Both quantities can directly be computed from the formulas in Equation ([3.12](#^eq-3-12)). The expected value (mean) is given by: $\mu=np = 40\times 0.35 = 14$. The standard deviation is: $\sigma = \sqrt{np(1-p)} = \sqrt{40\times 0.35\times 0.65} = 3.02$.

> [!question] Guided practice 3.16
> The probability that a smoker will develop a severe lung condition in their lifetime is about 0.30. Suppose that 5 smokers are randomly selected from the population. What is the probability that (a) one will develop a severe lung condition? (b) that no more than one will develop a severe lung condition? (c) that at least one will develop a severe lung condition?
>
> > [!success]- Answer
> > Let $p = 0.30$; $X \sim \text{Bin}(5, 0.30)$. (a) $P(X=1) = {5 \choose 1}(0.30)^1(1-0.30)^{5-1} = 0.36$ (b) $P(X \leq 1) = P(X=0) + P(X=1) = {5 \choose 0}(0.30)^0(1-0.30)^{5-0} + 0.36 = 0.53$ (c) $P(X \geq 1) = 1 - P(X=0) = 1 - 0.36 = 0.83$

## 3.3 Normal distribution

Among the many distributions seen in practice, one is by far the most common: the **normal distribution**, which has the shape of a symmetric, unimodal bell curve. Many variables are nearly normal, which makes the normal distribution useful for a variety of problems. For example, characteristics such as human height closely follow the normal distribution.

### 3.3.1 Normal distribution model

The normal distribution model always describes a symmetric, unimodal, bell-shaped curve. However, the curves can differ in center and spread; the model can be adjusted using mean and standard deviation. Changing the mean shifts the bell curve to the left or the right, while changing the standard deviation stretches or constricts the curve. [Figure 3.5](#^fig-3-5) shows the normal distribution with mean $0$ and standard deviation $1$ in the left panel and the normal distribution with mean $19$ and standard deviation $4$ in the right panel. [Figure 3.6](#^fig-3-6) shows these distributions on the same axis.

![Both curves represent the normal distribution; however, they differ in their center and spread. The normal distribution with mea|586](images/twosamplenormals.webp)

**Figure 3.5:** Both curves represent the normal distribution; however, they differ in their center and spread. The normal distribution with mean 0 and standard deviation 1 is called the **standard normal distribution**. ^fig-3-5

![The normal models shown in Figure 3.5 but plotted together and on the same scale.|407](images/twosamplenormalsstacked.webp)

**Figure 3.6:** The normal models shown in [Figure 3.5](#^fig-3-5) but plotted together and on the same scale. ^fig-3-6

For any given normal distribution with mean $\mu$ and standard deviation $\sigma$, the distribution can be written as $N(\mu, \sigma)$; $\mu$ and $\sigma$ are the parameters of the normal distribution. For example, $N(0, 1)$ refers to the standard normal distribution, as shown in [Figure 3.5](#^fig-3-5).

> [!info] Notation: $N(\mu, \sigma)$: Normal dist. with mean $\mu$ & st. dev. $\sigma$

Unlike the Bernoulli and binomial distributions, the normal distribution is a continuous distribution.

### 3.3.2 Standardizing with Z-scores

The **Z-score** of an observation quantifies how far the observation is from the mean, in units of standard deviation(s). If $x$ is an observation from a distribution $N(\mu, \sigma)$, the Z-score is mathematically defined as:

$$
\begin{align*}
Z = \frac{x-\mu}{\sigma}.
\end{align*}
$$

> [!info] Notation: $Z$: Z-score, the standardized observation

An observation equal to the mean has a Z-score of 0. Observations above the mean have positive Z-scores, while observations below the mean have negative Z-scores. For example, if an observation is one standard deviation above the mean, it has a Z-score of 1; if it is 1.5 standard deviations below the mean, its Z-score is -1.5.

Z-scores can be used to identify which observations are more extreme than others, and are especially useful when comparing observations from different normal distributions. One observation $x_1$ is said to be more unusual than another observation $x_2$ if the absolute value of its Z-score is larger than the absolute value of the other observation’s Z-score: $|Z_1| > |Z_2|$. In other words, the further an observation is from the mean in either direction, the more extreme it is.

> [!example] Example 3.17
> **Question.** The SAT and the ACT are two standardized tests commonly used for college admissions in the United States. The distribution of test scores are both nearly normal. For the SAT, $N(1500, 300)$; for the ACT, $N(21, 5)$. While some colleges request that students submit scores from both tests, others allow students the choice of either the ACT or the SAT. Suppose that one student scores an 1800 on the SAT (Student A) and another scores a 24 on the ACT (Student B). A college admissions officer would like to compare the scores of the two students to determine which student performed better.
>
> **Answer.**
>
> Calculate a Z-score for each student; i.e., convert $x$ to Z.
>
> Using $\mu_{SAT}=1500$, $\sigma_{SAT}=300$, and $x_{A}=1800$, find Student A’s Z-score:
>
> $$
> \begin{align*}
> Z_{A} = \frac{x_{A} - \mu_{SAT}}{\sigma_{SAT}} = \frac{1800-1500}{300} = 1.
> \end{align*}
> $$
>
> For Student B:
>
> $$
> \begin{align*}
> Z_{B} = \frac{x_{B} - \mu_{ACT}}{\sigma_{ACT}} = \frac{24 - 21}{5} = 0.6.
> \end{align*}
> $$
>
> Student A’s score is 1 standard deviation above average on the SAT, while Student B’s score is 0.6 standard deviations above the mean on the ACT. As illustrated in [Figure 3.7](#^fig-3-7), Student A’s score is more extreme, indicating that Student A has scored higher with respect to other scores than Student B.

^eq-3-17

![Scores of Students A and B plotted on the distributions of SAT and ACT scores.|360](images/satactnormals.webp)

**Figure 3.7:** Scores of Students A and B plotted on the distributions of SAT and ACT scores. ^fig-3-7

> [!abstract] The Z-score
> The Z-score of an observation quantifies how far the observation is from the mean, in units of standard deviation(s). The Z-score for an observation $x$ that follows a distribution with mean $\mu$ and standard deviation $\sigma$ can be calculated using
>
> $$
> \begin{align*}
> Z = \frac{x-\mu}{\sigma}.
> \end{align*}
> $$

> [!example] Example 3.18
> **Question.** How high would a student need to score on the ACT to have a score equivalent to Student A’s score of 1800 on the SAT?
>
> **Answer.**
>
> As shown in [Example 3.7](#^fig-3-7), a score of 1800 on the SAT is 1 standard deviation above the mean. ACT scores are normally distributed with mean 21 and standard deviation 5. To convert a value from the standard normal curve (Z) to one on a normal distribution $N(\mu, \sigma)$:
>
> $$
> \begin{align*}
> x = \mu + Z\sigma.
> \end{align*}
> $$
>
> Thus, a student would need a score of $21 + 1(5) = 26$ on the ACT to have a score equivalent to 1800 on the SAT.

> [!question] Guided practice 3.19
> Systolic blood pressure (SBP) for adults in the United States aged 18-39 follow an approximate normal distribution, $N(115, 17.5)$. As age increases, systolic blood pressure also tends to increase. Mean systolic blood pressure for adults 60 years of age and older is 136 mm Hg, with standard deviation 40 mm Hg. Systolic blood pressure of 140 mm Hg or higher is indicative of hypertension (high blood pressure). (a) How many standard deviations away from the mean is a 30-year-old with systolic blood pressure of 125 mm Hg? (b) Compare how unusual a systolic blood pressure of 140 mm Hg is for a 65-year-old, versus a 30-year-old.
>
> > [!success]- Answer
> > (a) Calculate the $Z$-score: $\frac{\overline{x} - \mu}{\sigma} = \frac{125 - 115}{17.5} = 0.571$. A 30-year-old with systolic blood pressure of 125 mm Hg is about 0.6 standard deviations above the mean. (b) For $x_1=140$ mm Hg: $Z_1 = \frac{x_1 - \mu}{\sigma} = \frac{140 - 115}{17.5} = 1.43$. For $x_2=140$ mm Hg: $Z_2 = \frac{x_2 - \mu}{\sigma} = \frac{140 - 136}{40} = 0.1$. While an SBP of 140 mm Hg is almost 1.5 standard deviations above the mean for a 30-year-old, it is only 0.1 standard deviations above the mean for a 65-year-old.

^eq-3-19

### 3.3.3 The empirical rule

The empirical rule (also known as the 68-95-99.7 rule) states that for a normal distribution, almost all observations will fall within three standard deviations of the mean. Specifically, 68% of observations are within one standard deviation of the mean, 95% are within two SD’s, and 99.7% are within three SD’s.

![Probabilities for falling within 1, 2, and 3 standard deviations of the mean in a normal distribution.|504](images/6895997.webp)

**Figure 3.8:** Probabilities for falling within 1, 2, and 3 standard deviations of the mean in a normal distribution.

While it is possible for a normal random variable to take on values 4, 5, or even more standard deviations from the mean, these occurrences are extremely rare if the data are nearly normal. For example, the probability of being further than 4 standard deviations from the mean is about 1-in-30,000.

### 3.3.4 Calculating normal probabilities

The normal distribution is a continuous probability distribution. Recall from [Section 2.1.5](02-probability.md#2.1.5%20Probability%20distributions) that the total area under the density curve is always equal to 1, and the probability that a variable has a value within a specified interval is the area under the curve over that interval. By using either statistical software or normal probability tables, the normal model can be used to identify a probability or percentile based on the corresponding Z-score (and vice versa).

![The area to the left of Z represents the percentile of the observation.|638](images/normaltails.webp)

**Figure 3.9:** The area to the left of $Z$ represents the percentile of the observation.

A **normal probability table** is given in [Appendix B.1](10-distribution-tables.md#B.1%20Normal%20Probability%20Table) and abbreviated in [Figure 3.10](#^fig-3-10). This table can be used to identify the **percentile** corresponding to any particular Z-score; for instance, the percentile of $Z=0.43$ is shown in row $0.4$ and column $0.03$ in [Figure 3.10](#^fig-3-10): 0.6664, or the $66.64^{th}$ percentile. First, find the proper row in the normal probability table up through the first decimal, and then determine the column representing the second decimal value. The intersection of this row and column is the percentile of the observation. This value also represents the probability that the standard normal variable Z takes on a value of 0.43 or less; i.e. $P(Z \leq 0.43) = 0.6664$.

The table can also be used to find the Z-score associated with a percentile. For example, to identify Z for the $80^{th}$ percentile, look for the value closest to 0.8000 in the middle portion of the table: 0.7995. The Z-score for the $80^{th}$ percentile is given by combining the row and column Z values: 0.84.

*Second decimal place of $Z$*

| $Z$ | 0.00 | 0.01 | 0.02 | *0.03* | **0.04** | 0.05 | 0.06 | 0.07 | 0.08 | 0.09 |
| :-: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 0.0 | 0.5000 | 0.5040 | 0.5080 | 0.5120 | 0.5160 | 0.5199 | 0.5239 | 0.5279 | 0.5319 | 0.5359 |
| 0.1 | 0.5398 | 0.5438 | 0.5478 | 0.5517 | 0.5557 | 0.5596 | 0.5636 | 0.5675 | 0.5714 | 0.5753 |
| 0.2 | 0.5793 | 0.5832 | 0.5871 | 0.5910 | 0.5948 | 0.5987 | 0.6026 | 0.6064 | 0.6103 | 0.6141 |
| 0.3 | 0.6179 | 0.6217 | 0.6255 | 0.6293 | 0.6331 | 0.6368 | 0.6406 | 0.6443 | 0.6480 | 0.6517 |
| *0.4* | 0.6554 | 0.6591 | 0.6628 | *0.6664* | 0.6700 | 0.6736 | 0.6772 | 0.6808 | 0.6844 | 0.6879 |
| 0.5 | 0.6915 | 0.6950 | 0.6985 | 0.7019 | 0.7054 | 0.7088 | 0.7123 | 0.7157 | 0.7190 | 0.7224 |
| 0.6 | 0.7257 | 0.7291 | 0.7324 | 0.7357 | 0.7389 | 0.7422 | 0.7454 | 0.7486 | 0.7517 | 0.7549 |
| 0.7 | 0.7580 | 0.7611 | 0.7642 | 0.7673 | 0.7704 | 0.7734 | 0.7764 | 0.7794 | 0.7823 | 0.7852 |
| **0.8** | 0.7881 | 0.7910 | 0.7939 | 0.7967 | **0.7995** | 0.8023 | 0.8051 | 0.8078 | 0.8106 | 0.8133 |
| 0.9 | 0.8159 | 0.8186 | 0.8212 | 0.8238 | 0.8264 | 0.8289 | 0.8315 | 0.8340 | 0.8365 | 0.8389 |
| 1.0 | 0.8413 | 0.8438 | 0.8461 | 0.8485 | 0.8508 | 0.8531 | 0.8554 | 0.8577 | 0.8599 | 0.8621 |
| 1.1 | 0.8643 | 0.8665 | 0.8686 | 0.8708 | 0.8729 | 0.8749 | 0.8770 | 0.8790 | 0.8810 | 0.8830 |
| $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ |

**Figure 3.10:** A section of the normal probability table. The percentile for a normal random variable with $Z=0.43$ has been *highlighted*, and the percentile closest to 0.8000 has also been **highlighted**. ^fig-3-10

> [!example] Example 3.20
> **Question.** Student A from [Example 3.17](#^eq-3-17) earned a score of 1800 on the SAT, which corresponds to $Z=1$. What percentile is this score associated with?
>
> **Answer.**
>
> In this context, the **percentile** is the percentage of people who earned a lower SAT score than Student A. From the normal table, $Z$ of 1.00 is 0.8413. Thus, the student is in the $84^{th}$ percentile of test takers. This area is shaded in [Figure 3.11](#^fig-3-11).

![The normal model for SAT scores, with shaded area representing scores below 1800.|360](images/satbelow1800.webp)

**Figure 3.11:** The normal model for SAT scores, with shaded area representing scores below 1800. ^fig-3-11

> [!question] Guided practice 3.21
> Determine the proportion of SAT test takers who scored better than Student A on the SAT.
>
> > [!success]- Answer
> > If 84% had lower scores than Student A, the number of people who had better scores must be 16%.

### 3.3.5 Normal probability examples

There are two main types of problems that involve the normal distribution: calculating probabilities from a given value (whether $X$ or $Z$), or identifying the observation that corresponds to a particular probability.

> [!example] Example 3.22
> **Question.** Cumulative SAT scores are well-approximated by a normal model, $N(1500, 300)$. What is the probability that a randomly selected test taker scores at least 1630 on the SAT?
>
> **Answer.**
>
> For any normal probability problem, it can be helpful to start out by drawing the normal curve and shading the area of interest.
>
> ![|324](images/satabove1630.webp)
>
> To find the shaded area under the curve, convert 1630 to a Z-score:
>
> $$
> \begin{align*}
> Z = \frac{x - \mu}{\sigma} = \frac{1630 - 1500}{300} = \frac{130}{300} = 0.43.
> \end{align*}
> $$
>
> Look up the percentile of $Z=0.43$ in the normal probability table shown in [Figure 3.10](#^fig-3-10) or in [Appendix B.1](10-distribution-tables.md#B.1%20Normal%20Probability%20Table): 0.6664. However, note that the percentile describes those who had a Z-score *lower* than 0.43, or in other words, the area below 0.43. To find the area *above* $Z=0.43$, subtract the area of the lower tail from the total area under the curve, 1:
>
> ![|337](images/subtractingarea.webp)
>
> The probability that a student scores at least 1630 on the SAT is 0.3336.

^eq-3-22

> [!abstract] Discrete versus continuous probabilities
> Recall that the probability of a continuous random variable equaling some exact value is always 0. As a result, for a continuous random variable $X$, $P(X \leq x) = P(X < x)$ and $P(X \geq x) = P(X > x)$. It is valid to state that $P(X \geq x) = 1 - P(X \leq x) = 1 - P(X < x)$.
> This is *not* the case for discrete random variables. For example, for a discrete random variable $Y$, $P(Y \geq 2) = 1 - P(Y < 2) = 1 - P(Y \leq 1)$. It would be incorrect to claim that $P(Y \geq 2) = 1 - P(Y \leq 2)$.

> [!question] Guided practice 3.23
> What is the probability of a student scoring at most 1630 on the SAT?
>
> > [!success]- Answer
> > This probability was calculated as part of [Example 3.22](#^eq-3-22): 0.6664. A picture for this exercise is represented by the shaded area below “0.6664” in [Example 3.22](#^eq-3-22).

> [!question] Guided practice 3.24
> Systolic blood pressure for adults 60 years of age and older in the United States is approximately normally distributed: $N(136, 40)$. What is the probability of an adult in this age group having systolic blood pressure of 140 mm Hg or greater?
>
> > [!success]- Answer
> > The Z-score for this observation was calculated in [Exercise 3.19](#^eq-3-19) as 0.1. From the table, the $P(Z \ge 0.1) = 1 - 0.54 = 0.46$.

> [!example] Example 3.25
> **Question.** The height of adult males in the United States between the ages of 20 and 62 is nearly normal, with mean 70 inches and standard deviation 3.3 inches.[^9] What is the probability that a random adult male is between 5’9” and 6’2”?
>
> **Answer.**
>
> These heights correspond to 69 inches and 74 inches. First, draw the figure. The area of interest is an interval, rather than a tail area.
>
> ![|310](images/between59and62.webp)
>
> To find the middle area, find the area to the left of 74; from that area, subtract the area to the left of 69.
>
> First, convert to Z-scores:
>
> $$
> \begin{align*}
> Z_{74} = \dfrac{x-\mu}{\sigma} = \dfrac{74-70}{3.3} = 1.21, \qquad Z_{62} = \dfrac{x-\mu}{\sigma} = \dfrac{69-70}{3.3} = -0.30.
> \end{align*}
> $$
>
> From the normal probability table, the areas are respectively, $0.8868$ and $0.3821$. The middle area is $0.8868 - 0.3821 = 0.5048$. The probability of being between heights 5’9” and 6’2” is 0.5048.
>
> ![|438](images/subtracting2areas.webp)

> [!question] Guided practice 3.26
> What percentage of adults in the United States ages 60 and older have blood pressure between 145 and 130 mm Hg?
>
> > [!success]- Answer
> > First calculate Z-scores, then find the percent below 145 mm Hg and below 130 mm Hg: $Z_{145} = 0.23 \to 0.5890$, $Z_{130} = -0.15 \to 0.4404$ (area above). Final answer: $0.5890 - 0.4404 = 0.1486$.

> [!example] Example 3.27
> **Question.** How tall is a man with height in the 40$^{th}$ percentile?
>
> **Answer.**
>
> First, draw a picture. The lower tail probability is 0.40, so the shaded area must start before the mean.
>
> ![|252](images/height40perc.webp)
>
> Determine the Z-score associated with the $40^{th}$ percentile. Because the percentile is below 50%, $Z$ will be negative. Look for the probability inside the negative part of table that is closest to 0.40: 0.40 falls in row $-0.2$ and between columns $0.05$ and $0.06$. Since it falls closer to $0.05$, choose $Z=-0.25$.
>
> Convert the Z-score to $X$, where $X \sim N(70, 3.3)$.
>
> $$
> \begin{align*}
> X = \mu + \sigma Z = 70 + (-0.25)(3.3) = 69.18.
> \end{align*}
> $$
>
> A man with height in the 40$^{th}$ percentile is 69.18 inches tall, or about 5’ 9”.

^eq-3-27

> [!question] Guided practice 3.28
> (a) What is the $95^{th}$ percentile for SAT scores? (b) What is the $97.5^{th}$ percentile of the male heights?
>
> > [!success]- Answer
> > (a) Look for 0.95 in the probability portion (middle part) of the normal probability table: row 1.6 and (about) column 0.05, i.e. $Z_{95}=1.65$. Knowing $Z_{95}=1.65$, $\mu = 1500$, and $\sigma = 300$, convert Z to $x$: $1500 + (1.65)(300) = 1995$. (b) Similarly, find $Z_{97.5} = 1.96$, and convert to $x$: $x_{97.5} = 76.5$ inches.

> [!tip]- Code: Normal probabilities and percentiles
>
> > [!example]+ Python
> > ```python
> > from scipy.stats import norm
> >
> > sat = norm(loc=1500, scale=300)
> > height = norm(loc=70, scale=3.3)
> >
> > print(f"P(SAT >= 1630)         = {sat.sf(1630):.4f}")
> > print(f"P(69 < height < 74)    = {height.cdf(74) - height.cdf(69):.4f}")
> > print(f"40th percentile height = {height.ppf(0.40):.2f} in")
> > print(f"95th percentile SAT    = {sat.ppf(0.95):.0f}")
> > print(f"97.5th percentile height = {height.ppf(0.975):.2f} in")
> > ```
> >
> > Output:
> >
> > ```text
> > P(SAT >= 1630)         = 0.3324
> > P(69 < height < 74)    = 0.5063
> > 40th percentile height = 69.16 in
> > 95th percentile SAT    = 1993
> > 97.5th percentile height = 76.47 in
> > ```
>
> > [!example]- TypeScript
> > ```typescript
> > import jStat from "jstat";
> >
> > const { cdf, inv } = jStat.normal; // both take (x or p, mean, sd)
> >
> > console.log(`P(SAT >= 1630)         = ${(1 - cdf(1630, 1500, 300)).toFixed(4)}`);
> > console.log(`P(69 < height < 74)    = ${(cdf(74, 70, 3.3) - cdf(69, 70, 3.3)).toFixed(4)}`);
> > console.log(`40th percentile height = ${inv(0.4, 70, 3.3).toFixed(2)} in`);
> > console.log(`95th percentile SAT    = ${inv(0.95, 1500, 300).toFixed(0)}`);
> > console.log(`97.5th percentile height = ${inv(0.975, 70, 3.3).toFixed(2)} in`);
> > ```
> >
> > Output:
> >
> > ```text
> > P(SAT >= 1630)         = 0.3324
> > P(69 < height < 74)    = 0.5063
> > 40th percentile height = 69.16 in
> > 95th percentile SAT    = 1993
> > 97.5th percentile height = 76.47 in
> > ```
>
> > [!example]- Rust
> > ```rust
> > use statrs::distribution::{ContinuousCDF, Normal};
> >
> > fn main() {
> >     let sat = Normal::new(1500.0, 300.0).unwrap();
> >     let height = Normal::new(70.0, 3.3).unwrap();
> >
> >     println!("P(SAT >= 1630)         = {:.4}", sat.sf(1630.0));
> >     println!("P(69 < height < 74)    = {:.4}", height.cdf(74.0) - height.cdf(69.0));
> >     println!("40th percentile height = {:.2} in", height.inverse_cdf(0.40));
> >     println!("95th percentile SAT    = {:.0}", sat.inverse_cdf(0.95));
> >     println!("97.5th percentile height = {:.2} in", height.inverse_cdf(0.975));
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > P(SAT >= 1630)         = 0.3324
> > P(69 < height < 74)    = 0.5063
> > 40th percentile height = 69.16 in
> > 95th percentile SAT    = 1993
> > 97.5th percentile height = 76.47 in
> > ```
>
> The answers differ slightly from the table-based ones (1993 rather than 1995 for the 95th percentile SAT score) because the code does not round Z to two decimals.
>
> File: `c03_normal`. [Setup and helper code](11-code-setup.md)

### 3.3.6 Normal approximation to the binomial distribution

The normal distribution can be used to approximate other distributions, such as the binomial distribution. The binomial formula is cumbersome when sample size is large, particularly when calculating probabilities for a large number of observations. Under certain conditions, the normal distribution can be used to approximate binomial probabilities. This method was widely used when calculating binomial probabilities by hand was the only option. Nowadays, modern statistical software is capable of calculating exact binomial probabilities even for very large $n$. The normal approximation to the binomial is discussed here since it is an important result that will be revisited in later chapters.

Consider the binomial model when probability of success is $p=0.10$. [Figure 3.12](#^fig-3-12) shows four hollow histograms for simulated samples from the binomial distribution using four different sample sizes: $n=10, 30, 100, 300$. As the sample size increases from $n=10$ to $n=300$, the distribution is transformed from a blocky and skewed distribution into one resembling the normal curve.

![Hollow histograms of samples from the binomial model when p=0.10. The sample sizes for the four plots are n=10, 30, 100, and 30|580](images/fourbinomialmodelsshowingapproxtonormal.webp)

**Figure 3.12:** Hollow histograms of samples from the binomial model when $p=0.10$. The sample sizes for the four plots are $n=10$, 30, 100, and 300, respectively. ^fig-3-12

> [!abstract] Normal approximation of the binomial distribution
> The binomial distribution with probability of success $p$ is nearly normal when the sample size $n$ is sufficiently large such that $np$ and $n(1-p)$ are both at least 10. The approximate normal distribution has parameters corresponding to the mean and standard deviation of the binomial distribution:
>
> $$
> \begin{align*}
> \mu &= np
> &&\sigma= \sqrt{np(1-p)}
> \end{align*}
> $$

> [!example] Example 3.29
> **Question.** Approximately 20% of the US population smokes cigarettes. A local government commissioned a survey of 400 randomly selected individuals to investigate whether their community might have a lower smoker rate than 20%. The survey found that 59 of the 400 participants smoke cigarettes. If the true proportion of smokers in the community is 20%, what is the probability of observing 59 or fewer smokers in a sample of 400 people?
>
> **Answer.**
>
> The desired probability is equivalent to the sum of the individual probabilities of observing $k=0$, 1, ..., 58, or 59 smokers in a sample of $n=400$: $P(X \leq 59)$. Confirm that the normal approximation is valid: $np=400\times 0.20=80$, $n(1-p)=400\times 0.8=320$. To use the normal approximation, calculate the mean and standard deviation from the binomial model:
>
> $$
> \begin{align*}
> \mu &= np = 80
>         &\sigma &= \sqrt{np(1-p)} = 8.
> \end{align*}
> $$
>
> Convert 59 to a Z-score: $Z = \dfrac{59-80}{8} = -2.63$. Use the normal probability table to identify the left tail area, which is 0.0043.
>
> This estimate is very close to the answer derived from the exact binomial calculation:
>
> $$
> P(k=0\text{ or }k=1\text{ or }\cdots\text{ or } k=59) = P(k=0) + P(k=1) + \cdots + P(k=59) = 0.0041.
> $$

> [!tip]- Code: Exact binomial against the normal approximation
>
> > [!example]+ Python
> > ```python
> > from math import sqrt
> > from scipy.stats import binom, norm
> >
> > n, p, k = 400, 0.20, 59
> > mu, sigma = n * p, sqrt(n * p * (1 - p))
> >
> > print(f"exact binomial:       {binom.cdf(k, n, p):.4f}")
> > print(f"normal approximation: {norm.cdf(k, mu, sigma):.4f}")
> > # Adding 0.5 (a continuity correction) allows for the binomial being discrete
> > print(f"with the correction:  {norm.cdf(k + 0.5, mu, sigma):.4f}")
> > ```
> >
> > Output:
> >
> > ```text
> > exact binomial:       0.0041
> > normal approximation: 0.0043
> > with the correction:  0.0052
> > ```
>
> > [!example]- TypeScript
> > ```typescript
> > import jStat from "jstat";
> >
> > const [n, p, k] = [400, 0.2, 59];
> > const [mu, sigma] = [n * p, Math.sqrt(n * p * (1 - p))];
> >
> > console.log(`exact binomial:       ${jStat.binomial.cdf(k, n, p).toFixed(4)}`);
> > console.log(`normal approximation: ${jStat.normal.cdf(k, mu, sigma).toFixed(4)}`);
> > // Adding 0.5 (a continuity correction) allows for the binomial being discrete
> > console.log(`with the correction:  ${jStat.normal.cdf(k + 0.5, mu, sigma).toFixed(4)}`);
> > ```
> >
> > Output:
> >
> > ```text
> > exact binomial:       0.0041
> > normal approximation: 0.0043
> > with the correction:  0.0052
> > ```
>
> > [!example]- Rust
> > ```rust
> > use statrs::distribution::{Binomial, ContinuousCDF, DiscreteCDF, Normal};
> >
> > fn main() {
> >     let (n, p, k) = (400u64, 0.20, 59u64);
> >     let mu = n as f64 * p;
> >     let normal = Normal::new(mu, (mu * (1.0 - p)).sqrt()).unwrap();
> >
> >     println!("exact binomial:       {:.4}", Binomial::new(p, n).unwrap().cdf(k));
> >     println!("normal approximation: {:.4}", normal.cdf(k as f64));
> >     // Adding 0.5 (a continuity correction) allows for the binomial being discrete
> >     println!("with the correction:  {:.4}", normal.cdf(k as f64 + 0.5));
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > exact binomial:       0.0041
> > normal approximation: 0.0043
> > with the correction:  0.0052
> > ```
>
> File: `c03_normal_approx`. [Setup and helper code](11-code-setup.md)

However, even when the conditions for using the approximation are met, the normal approximation to the binomial tends to perform poorly when estimating the probability of a small range of counts. Suppose the normal approximation is used to compute the probability of observing 69, 70, or 71 smokers in 400 when $p=0.20$. In this setting, the exact binomial and normal approximation result in notably different answers: the approximation gives 0.0476, while the binomial returns 0.0703.

The cause of this discrepancy is illustrated in [Figure 3.13](#^fig-3-13), which shows the areas representing the binomial probability (outlined) and normal approximation (shaded). Notice that the width of the area under the normal distribution is 0.5 units too slim on both sides of the interval.

![A normal curve with the area between 69 and 71 shaded. The outlined area represents the exact binomial probability.|539](images/normapproxtobinomfail.webp)

**Figure 3.13:** A normal curve with the area between 69 and 71 shaded. The outlined area represents the exact binomial probability. ^fig-3-13

The normal approximation can be improved if the cutoff values for the range of observations is modified slightly: the lower value should be reduced by 0.5 and the upper value increased by 0.5. The normal approximation with continuity correction gives 0.0687 for the probability of observing 69, 70, or 71 smokers in 400 when $p = 0.20$, which is closer to the exact binomial result of 0.0703.

This adjustment method is known as a continuity correction, which allows for increased accuracy when a continuous distribution is used to approximate a discrete one. The modification is typically not necessary when computing a tail area, since the total interval in that case tends to be quite wide.

### 3.3.7 Evaluating the normal approximation

The normal model can also be used to approximate data distributions. While using a normal model can be convenient, it is important to remember that normality is always an approximation. Testing the appropriateness of the normal assumption is a key step in many data analyses.

![A sample of 100 male heights. Since the observations are rounded to the nearest whole inch, the points in the normal probabilit|576](images/fcidmheights.webp)

**Figure 3.14:** A sample of 100 male heights. Since the observations are rounded to the nearest whole inch, the points in the normal probability plot appear to jump in increments. ^fig-3-14

[Example 3.27](#^eq-3-27) suggests the distribution of heights of US males is well approximated by the normal model. There are two visual methods used to assess the assumption of normality. The first is a simple histogram with the best fitting normal curve overlaid on the plot, as shown in the left panel of [Figure 3.14](#^fig-3-14). The sample mean $\bar{x}$ and standard deviation $s$ are used as the parameters of the best fitting normal curve. The closer this curve fits the histogram, the more reasonable the normal model assumption. More commonly, a **normal probability plot** is used, such as the one shown in the right panel of [Figure 3.14](#^fig-3-14).[^10] If the points fall on or near the line, the data closely follow the normal model.

> [!example] Example 3.30
> **Question.** Three datasets were simulated from a normal distribution, with sample sizes $n = 40$, $n = 100$, and $n = 400$; the histograms and normal probability plots of the datasets are shown in [Figure 3.15](#^fig-3-15). What happens as sample size increases?
>
> **Answer.**
>
> As sample size increases, the data more closely follows the normal distribution; the histograms become more smooth, and the points on the Q-Q plots show fewer deviations from the line.
>
> It is important to remember that when evaluating normality in a small dataset, apparent deviations from normality may simply be due to small sample size. Remember that all three of these simulated datasets are drawn from a normal distribution.
>
> When assessing the normal approximation in real data, it will be rare to observe a Q-Q plot as clean as the one shown for $n = 400$. Typically, the normal approximation is reasonable even if there are some small observed departures from normality in the tails, such as in the plot for $n = 100$.

![Histograms and normal probability plots for three simulated normal data sets; n=40 (left), n=100 (middle), n=400 (right).|714](images/normalexamples.webp)

**Figure 3.15:** Histograms and normal probability plots for three simulated normal data sets; $n=40$ (left), $n=100$ (middle), $n=400$ (right). ^fig-3-15

> [!example] Example 3.31
> **Question.** Would it be reasonable to use the normal distribution to accurately calculate percentiles of heights of NBA players? Consider all 435 NBA players from the 2008-9 season presented in [Figure 3.16](#^fig-3-16).[^11]
>
> **Answer.**
>
> The histogram in the left panel is slightly left skewed, and the points in the normal probability plot do not closely follow a straight line, particularly in the upper quantiles. The normal model is not an accurate approximation of NBA player heights.

![Histogram and normal probability plot for the NBA heights from the 2008-9 season.|565](images/nbanormal.webp)

**Figure 3.16:** Histogram and normal probability plot for the NBA heights from the 2008-9 season. ^fig-3-16

> [!example] Example 3.32
> **Question.** Consider the poker winnings of an individual over 50 days. A histogram and normal probability plot of these data are shown in [Figure 3.17](#^fig-3-17) Evaluate whether a normal approximation is appropriate.
>
> **Answer.**
>
> The data are very strongly right skewed in the histogram, which corresponds to the very strong deviations on the upper right component of the normal probability plot. These data show very strong deviations from the normal model; the normal approximation should not be applied to these data.

![A histogram of poker data with the best fitting normal plot and a normal probability plot.|610](images/pokernormal.webp)

**Figure 3.17:** A histogram of poker data with the best fitting normal plot and a normal probability plot. ^fig-3-17

> [!question] Guided practice 3.33
> Determine which data sets represented in [Figure 3.18](#^fig-3-18) plausibly come from a nearly normal distribution.
>
> > [!success]- Answer
> > Answers may vary. The top-left plot shows some deviations in the smallest values in the dataset; specifically, the left tail shows some large outliers. The top-right and bottom-left plots do not show any obvious or extreme deviations from the lines for their respective sample sizes, so a normal model would be reasonable. The bottom-right plot has a consistent curvature that suggests it is not from the normal distribution. From examining the vertical coordinates of the observations, most of the data are between -20 and 0, then there are about five observations scattered between 0 and 70; this distribution has strong right skew.

^eq-3-33

![Four normal probability plots for Guided Practice 3.33.|567](images/normalquantileexer.webp)

**Figure 3.18:** Four normal probability plots for [Guided Practice 3.33](#^eq-3-33). ^fig-3-18

When observations spike downwards on the left side of a normal probability plot, this indicates that the data have more outliers in the left tail expected under a normal distribution. When observations spike upwards on the right side, the data have more outliers in the right tail than expected under the normal distribution.

> [!question] Guided practice 3.34
> [Figure 3.19](#^fig-3-19) shows normal probability plots for two distributions that are skewed. One distribution is skewed to the low end (left skewed) and the other to the high end (right skewed). Which is which?
>
> > [!success]- Answer
> > Examine where the points fall along the vertical axis. In the first plot, most points are near the low end with fewer observations scattered along the high end; this describes a distribution that is skewed to the high end. The second plot shows the opposite features, and this distribution is skewed to the low end.

^eq-3-34

![Normal probability plots for Guided Practice 3.34.|563](images/normalquantileexeradditional.webp)

**Figure 3.19:** Normal probability plots for [Guided Practice 3.34](#^eq-3-34). ^fig-3-19

## 3.4 Poisson distribution

The **Poisson distribution** is a discrete distribution used to calculate probabilities for the number of occurrences of a rare event. In technical terms, it is used as a model for count data. For example, historical records of hospitalizations in New York City indicate that among a population of approximately 8 million people, 4.4 people are hospitalized each day for an acute myocardial infarction (AMI), on average. A histogram of showing the distribution of the number of AMIs per day on 365 days for NYC is shown in [Figure 3.20](#^fig-3-20).[^12]

![A histogram of the number of people hospitalized for an AMI on 365 days for NYC, as simulated from a Poisson distribution with|475](images/amiincidencesover100days.webp)

**Figure 3.20:** A histogram of the number of people hospitalized for an AMI on 365 days for NYC, as simulated from a Poisson distribution with mean 4.4. ^fig-3-20

> [!abstract] Poisson distribution
> The Poisson distribution is a probability model for the number of events that occur in a population. The probability that exactly $k$ events occur is given by
>
> $$
> \begin{align*}
> P(X = k) = \frac{e^{-\lambda}(\lambda)^{k}}{k!},
> \end{align*}
> $$
>
> where $k$ may take a value 0, 1, 2, …The mean and standard deviation of this distribution are $\lambda$ and $\sqrt{\lambda}$, respectively. A Poisson random variable $X$ can be expressed as $X \sim \text{Pois}(\lambda)$.

> [!info] Notation: $\text{Pois}(\lambda)$: Poisson dist. with rate $\lambda$

When events accumulate over time in such a way that the probability an event occurs in an interval is proportional to the length of an interval and that the number of events in non-overlapping intervals are independent, the parameter $\lambda$ (the Greek letter *lambda*) represents the average number of events per unit time; i.e., the rate per unit time.

> [!info] Notation: $\lambda$: Rate for the Poisson dist.

In this setting, the number of events in $t$ units of time has probability

$$
P(X = k) = \frac{e^{-\lambda t}(\lambda t)^{k}}{k!},
$$

where $k$ takes on values 0, 1, 2, …. When used this way, the mean and standard deviation are $\lambda t$ and $\sqrt{\lambda t}$, respectively. The rate parameter $\lambda$ represents the expected number of events per unit time, while the quantity $\lambda t$ represents the expected number events over a time period of $t$ units.

The histogram in [Figure 3.20](#^fig-3-20) approximates a Poisson distribution with rate equal to 4.4 events per day, for a population of 8 million.

> [!tip]- Code: Poisson probabilities for the heart attack example
>
> > [!example]+ Python
> > ```python
> > from scipy.stats import poisson
> >
> > ami = poisson(4.4)  # admissions per day
> > print(f"P(no admissions)        = {ami.pmf(0):.4f}")
> > print(f"P(exactly 4)            = {ami.pmf(4):.4f}")
> > print(f"P(more than 8)          = {ami.sf(8):.4f}")
> > ```
> >
> > Output:
> >
> > ```text
> > P(no admissions)        = 0.0123
> > P(exactly 4)            = 0.1917
> > P(more than 8)          = 0.0358
> > ```
>
> > [!example]- TypeScript
> > ```typescript
> > import jStat from "jstat";
> >
> > const rate = 4.4; // admissions per day
> > console.log(`P(no admissions)        = ${jStat.poisson.pdf(0, rate).toFixed(4)}`);
> > console.log(`P(exactly 4)            = ${jStat.poisson.pdf(4, rate).toFixed(4)}`);
> > console.log(`P(more than 8)          = ${(1 - jStat.poisson.cdf(8, rate)).toFixed(4)}`);
> > ```
> >
> > Output:
> >
> > ```text
> > P(no admissions)        = 0.0123
> > P(exactly 4)            = 0.1917
> > P(more than 8)          = 0.0358
> > ```
>
> > [!example]- Rust
> > ```rust
> > use statrs::distribution::{Discrete, DiscreteCDF, Poisson};
> >
> > fn main() {
> >     let ami = Poisson::new(4.4).unwrap(); // admissions per day
> >     println!("P(no admissions)        = {:.4}", ami.pmf(0));
> >     println!("P(exactly 4)            = {:.4}", ami.pmf(4));
> >     println!("P(more than 8)          = {:.4}", ami.sf(8));
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > P(no admissions)        = 0.0123
> > P(exactly 4)            = 0.1917
> > P(more than 8)          = 0.0358
> > ```
>
> File: `c03_poisson`. [Setup and helper code](11-code-setup.md)

> [!example] Example 3.35
> **Question.** In New York City, what is the probability that 2 individuals are hospitalized for AMI in seven days, if the rate is known to be 4.4 deaths per day?
>
> **Answer.**
>
> From the given information, $\lambda = 4.4$, $k = 2$, and $t = 7$.
>
> $$
> \begin{align*}
> P(X = k) =& \frac{e^{-\lambda t}(\lambda t)^{k}}{k!} \\
> P(X = 2) =& \frac{e^{-4.4 \times 7}(4.4 \times 7)^{2}}{2!} = 1.99 \times 10^{-11}.
> \end{align*}
> $$

> [!question] Guided practice 3.36
> In New York City, what is the probability that (a) at most 2 individuals are hospitalized for AMI in seven days, (b) at least 3 individuals are hospitalized for AMI in seven days?
>
> > [!success]- Answer
> > (a) $P(X \leq 2) = P(X=0) + P(X=1) + P(X=2) = \frac{e^{-4.4 \times 7}(4.4 \times 7)^{0}}{0!} + \frac{e^{-4.4 \times 7}(4.4 \times 7)^{1}}{1!} + \frac{e^{-4.4 \times 7}(4.4 \times 7)^{2}}{2!} = 2.12 \times 10^{-11}$ (b) $P(X \geq 3) = 1 - P(X < 3) = 1 - P(X \leq 2) = 1 - 2.12 \times 10^{-11} \approx 1$

A rigorous set of conditions for the Poisson distribution is not discussed here. Generally, the Poisson distribution is used to calculate probabilities for rare events that accumulate over time, such as the occurrence of a disease in a population.

> [!example] Example 3.37
> **Question.** For children ages 0 - 14, the incidence rate of acute lymphocytic leukemia (ALL) was approximately 30 diagnosed cases per million children per year in 2010. Approximately 20% of the US population of 319,055,000 are in this age range. What is the expected number of cases of ALL in the US over five years?
>
> **Answer.**
>
> The incidence rate for one year can be expressed as $30/1,000,000 = 0.00003$; for five years, the rate is $(5)(0.00003) = 0.00015$. The number of children age 0-14 in the population is $(0.20)(319,055,000) \approx 63,811,000$.
>
> $$
> \begin{align*}
> \lambda &= \text{(relevant population size)(rate per child)} \\
> &= 63,811,000 \times 0.00015 \\
> &= 9,571.5
> \end{align*}
> $$
>
> The expected number of cases over five years is 9,571.5 cases.

## 3.5 Distributions related to Bernoulli trials

The binomial distribution is not the only distribution that can be built from a series of repeated Bernoulli trials. This section discusses the geometric, negative binomial, and hypergeometric distributions.

### 3.5.1 Geometric distribution

The geometric distribution describes the waiting time until one success for a series of independent Bernoulli random variables, in which the probability of success $p$ remains constant.

> [!example] Example 3.38
> **Question.** Recall that in the Milgram shock experiments, the probability of a person refusing to give the most severe shock is $p = 0.35$. Suppose that participants are tested one at a time until one person refuses; i.e., until the first occurrence of a successful trial. What are the chances that the first occurrence happens with the first trial? The second trial? The third?
>
> **Answer.**
>
> The probability that the first trial is successful is simply $p = 0.35$.
>
> If the second trial is the first successful one, then the first one must have been unsuccessful. Thus, the probability is given by $(0.65)(0.35) = 0.228$.
>
> Similarly, the probability that the first success is the third trial: $(0.65)(0.65)(0.35) = 0.148$.
>
> This can be stated generally. If the first success is on the $n^{th}$ trial, then there are $n-1$ failures and finally 1 success, which corresponds to the probability $(0.65)^{n-1}(0.35)$.

^eq-3-38

The geometric distribution from [Example 3.38](#^eq-3-38) is shown in [Figure 3.21](#^fig-3-21). In general, the probabilities for a geometric distribution decrease **exponentially**.

![The geometric distribution when the probability of success is p=0.35.|538](images/geometricdist35.webp)

**Figure 3.21:** The geometric distribution when the probability of success is p=0.35. ^fig-3-21

> [!abstract] Geometric Distribution
> If the probability of a success in one trial is $p$ and the probability of a failure is $1-p$, then the probability of finding the first success in the $k^{th}$ trial is given by
>
> $$
> \begin{align*}
> P(X = k) = (1-p)^{k-1}p.
> \end{align*}
> $$
>
> The mean (i.e. expected value), variance, and standard deviation of this wait time are given by
>
> $$
> \begin{align*}
> \mu &= \frac{1}{p}
>     &\sigma^2&=\frac{1-p}{p^2}
>     &\sigma &= \sqrt{\frac{1-p}{p^2}}
> \end{align*}
> $$
>
> A geometric random variable $X$ can be expressed as $X \sim \text{Geom}(p)$.

> [!info] Notation: $\text{Geom}(p)$: Geometric dist. with $p$ prob. of success

> [!question] Guided practice 3.39
> If individuals were examined until one did not administer the most severe shock, how many might need to be tested before the first success?
>
> > [!success]- Answer
> > About $1/p = 1/0.35 = 2.86$ individuals.

> [!example] Example 3.40
> **Question.** What is the probability of the first success occurring within the first 4 people?
>
> **Answer.**
>
> This is the probability it is the first ($k=1$), second ($k=2$), third ($k=3$), or fourth ($k=4$) trial that is the first success, which represent four disjoint outcomes. Compute the probability of each case and add the separate results:
>
> $$
> \begin{align*}
> &P(X=1, 2, 3,\text{ or }4) \\
> & \quad = P(X=1)+P(X=2)+P(X=3)+P(X=4) \\
> & \quad = (0.65)^{1-1}(0.35) + (0.65)^{2-1}(0.35) + (0.65)^{3-1}(0.35) + (0.65)^{4-1}(0.35) \\
> & \quad = 0.82.
> \end{align*}
> $$
>
> Alternatively, find the complement of P(X = 0), since the described event is the complement of no success in 4 trials: $1 - (0.65)^{4}(0.35)^{0} = 0.82$.
>
> There is a 0.82 probability that the first success occurs within 4 trials.

Note that there are differing conventions for defining the geometric distribution; while this text uses the definition that the distribution describes the total number of trials *including* the success, others define the distribution as the number of trials required before the success is obtained. In R, the latter definition is used.

### 3.5.2 Negative binomial distribution

The geometric distribution describes the probability of observing the first success on the $k^{th}$ trial. The **negative binomial distribution** is more general: it describes the probability of observing the $r^{th}$ success on the $k^{th}$ trial.

Suppose a research assistant needs to successfully extract RNA from four plant samples before leaving the lab for the day. Yesterday, it took 6 attempts to attain the fourth successful extraction. The last extraction must have been a success; that leaves three successful extractions and two unsuccessful ones that make up the first five attempts. There are ten possible sequences, which are shown in [3.22](#^fig-3-22).

| Extraction Attempt |  |  |  |  |  |  |
| :-: | :-: | :-: | :-: | :-: | --- | --: |
|  | 1 | 2 | 3 | 4 | 56 |  |
| 1 | $F$ | $F$ | $\stackrel{1}{S}$ | $\stackrel{2}{S}$ | $\stackrel{3}{S}$ | $\stackrel{4}{S}$ |
| 2 | $F$ | $\stackrel{1}{S}$ | $F$ | $\stackrel{2}{S}$ | $\stackrel{3}{S}$ | $\stackrel{4}{S}$ |
| 3 | $F$ | $\stackrel{1}{S}$ | $\stackrel{2}{S}$ | $F$ | $\stackrel{3}{S}$ | $\stackrel{4}{S}$ |
| 4 | $F$ | $\stackrel{1}{S}$ | $\stackrel{2}{S}$ | $\stackrel{3}{S}$ | $F$ | $\stackrel{4}{S}$ |
| 5 | $\stackrel{1}{S}$ | $F$ | $F$ | $\stackrel{2}{S}$ | $\stackrel{3}{S}$ | $\stackrel{4}{S}$ |
| 6 | $\stackrel{1}{S}$ | $F$ | $\stackrel{2}{S}$ | $F$ | $\stackrel{3}{S}$ | $\stackrel{4}{S}$ |
| 7 | $\stackrel{1}{S}$ | $F$ | $\stackrel{2}{S}$ | $\stackrel{3}{S}$ | $F$ | $\stackrel{4}{S}$ |
| 8 | $\stackrel{1}{S}$ | $\stackrel{2}{S}$ | $F$ | $F$ | $\stackrel{3}{S}$ | $\stackrel{4}{S}$ |
| 9 | $\stackrel{1}{S}$ | $\stackrel{2}{S}$ | $F$ | $\stackrel{3}{S}$ | $F$ | $\stackrel{4}{S}$ |
| 10 | $\stackrel{1}{S}$ | $\stackrel{2}{S}$ | $\stackrel{3}{S}$ | $F$ | $F$ | $\stackrel{4}{S}$ |

**Figure 3.22:** The ten possible sequences when the fourth successful extraction is on the sixth attempt. ^fig-3-22

> [!question] Guided practice 3.41
> Each sequence in [Figure 3.22](#^fig-3-22) has exactly two failures and four successes with the last attempt always being a success. If the probability of a success is $p=0.8$, find the probability of the first sequence.
>
> > [!success]- Answer
> > The first sequence: $0.2\times0.2\times0.8\times0.8\times0.8\times0.8 = 0.0164$.

^eq-3-41

If the probability of a successful extraction is $p=0.8$, what is the probability that it takes exactly six attempts to reach the fourth successful extraction? As expressed by [3.41](#^eq-3-41), there are 10 different ways that this event can occur. The probability of the first sequence was identified in [Guided Practice 3.41](#^eq-3-41) as 0.0164, and each of the other sequences have the same probability. Thus, the total probability is $(10)(0.0164) = 0.164$.

A general formula for computing a negative binomial probability can be generated using similar logic as for binomial probability. The probability is comprised of two pieces: the probability of a single sequence of events, and then the number of possible sequences. The probability of observing $r$ successes out of $k$ attempts can be expressed as $(1-p)^{k-r} p^{r}$. Next, identify the number of possible sequences. In the above example, 10 sequences were identified by fixing the last observation as a success and looking for ways to arrange the other observations. In other words, the goal is to arrange $r-1$ successes in $k-1$ trials. This can be expressed as:

$$
{k-1 \choose r-1} = \frac{(k-1)!}{(r-1)! \left((k-1) - (r-1)\right)!} = \frac{(k-1)!}{(r-1)! \left(k - r\right)!}.
$$

> [!abstract] Negative binomial distribution
> The negative binomial distribution describes the probability of observing the $r^{th}$ success on the $k^{th}$ trial, for independent trials:
>
> $$
> \begin{align*}
> P(X = k) = {k-1 \choose r-1} p^{r}(1-p)^{k-r}, \tag{3.42}
> \end{align*}
> $$
>
> where $p$ is the probability an individual trial is a success.
>
> The mean and variance are given by
>
> $$
> \begin{align*}
> \mu &= \frac{r}{p}
> &\sigma^2&=\frac{r(1-p)}{p^2}
> \end{align*}
> $$
>
> A negative binomial random variable $X$ can be expressed as $X \sim \text{NB}(r, p)$.

> [!info] Notation: $\text{NB}(r, p)$: Neg. Bin. dist. with $k$ successes & $p$ prob. of success

> [!abstract] Is it negative binomial? Four conditions to check.
> (1) The trials are independent.
> (2) Each trial outcome can be classified as a success or failure.
> (3) The probability of a success ($p$) is the same for each trial.
> (4) The last trial must be a success.

> [!example] Example 3.43
> **Question.** Calculate the probability of a fourth successful extraction on the fifth attempt.
>
> **Answer.**
>
> The probability of a single success is $p=0.8$, the number of successes is $r=4$, and the number of necessary attempts under this scenario is $k=5$.
>
> $$
> \begin{align*}
> {k-1 \choose r-1}p^r(1-p)^{k-r}\
>     =\ \frac{4!}{3!1!} (0.8)^4 (0.2)\
>     =\ 4 \times 0.08192\
>     =\ 0.328.
> \end{align*}
> $$

> [!question] Guided practice 3.44
> Assume that each extraction attempt is independent. What is the probability that the fourth success occurs within 5 attempts?
>
> > [!success]- Answer
> > If the fourth success ($r=4$) is within five attempts, it either took four or five tries ($k=4$ or $k=5$):
> >
> > $$
> > \begin{align*}
> > & P(k=4\text{ OR }k=5) = P(k=4) + P(k=5) \\
> > &\quad = {4-1 \choose 4-1} 0.8^4 + {5-1 \choose 4-1} (0.8)^4(1-0.8) = 1\times 0.41 + 4\times 0.082 = 0.41 + 0.33 = 0.74.
> > \end{align*}
> > $$

> [!abstract] Binomial versus negative binomial
> The binomial distribution is used when considering the number of successes for a fixed number of trials. For negative binomial problems, there is a fixed number of successes and the goal is to identify the number of trials necessary for a certain number of successes (note that the last observation must be a success).

> [!question] Guided practice 3.45
> On 70% of days, a hospital admits at least one heart attack patient. On 30% of the days, no heart attack patients are admitted. Identify each case below as a binomial or negative binomial case, and compute the probability. (a) What is the probability the hospital will admit a heart attack patient on exactly three days this week? (b) What is the probability the second day with a heart attack patient will be the fourth day of the week? (c) What is the probability the fifth day of next month will be the first day with a heart attack patient?
>
> > [!success]- Answer
> > In each part, $p=0.7$. (a) The number of days is fixed, so this is binomial. The parameters are $k=3$ and $n=7$: 0.097. (b) The last "success" (admitting a patient) is fixed to the last day, so apply the negative binomial distribution. The parameters are $r=2$, $k=4$: 0.132. (c) This problem is negative binomial with $r=1$ and $k=5$: 0.006. Note that the negative binomial case when $r=1$ is the same as using the geometric distribution.

> [!tip]- Code: Binomial, negative binomial and geometric
>
> > [!example]+ Python
> > ```python
> > from scipy.stats import binom, geom, nbinom
> >
> > p = 0.7
> > print(f"(a) {binom.pmf(3, 7, p):.3f}")
> > # scipy counts failures before the r-th success: 4 days with 2 successes is 2 failures
> > print(f"(b) {nbinom.pmf(4 - 2, 2, p):.3f}")
> > # scipy's geom counts trials, so pass 5. R's dgeom counts failures, so it would take 4
> > print(f"(c) {geom.pmf(5, p):.3f}")
> > ```
> >
> > Output:
> >
> > ```text
> > (a) 0.097
> > (b) 0.132
> > (c) 0.006
> > ```
>
> > [!example]- TypeScript
> > ```typescript
> > import jStat from "jstat";
> >
> > const p = 0.7;
> > console.log(`(a) ${jStat.binomial.pdf(3, 7, p).toFixed(3)}`);
> > // jstat counts failures before the r-th success: 4 days with 2 successes is 2 failures
> > console.log(`(b) ${jStat.negbin.pdf(4 - 2, 2, p).toFixed(3)}`);
> > // jstat has no geometric distribution, but it is one line: 4 failures, then a success
> > console.log(`(c) ${((1 - p) ** 4 * p).toFixed(3)}`);
> > ```
> >
> > Output:
> >
> > ```text
> > (a) 0.097
> > (b) 0.132
> > (c) 0.006
> > ```
>
> > [!example]- Rust
> > ```rust
> > use statrs::distribution::{Binomial, Discrete, Geometric, NegativeBinomial};
> >
> > fn main() {
> >     let p = 0.7;
> >     println!("(a) {:.3}", Binomial::new(p, 7).unwrap().pmf(3));
> >     // statrs counts failures before the r-th success: 4 days with 2 successes is 2 failures
> >     println!("(b) {:.3}", NegativeBinomial::new(2.0, p).unwrap().pmf(4 - 2));
> >     // Geometric counts trials, so pass 5
> >     println!("(c) {:.3}", Geometric::new(p).unwrap().pmf(5));
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > (a) 0.097
> > (b) 0.132
> > (c) 0.006
> > ```
>
> File: `c03_negative_binomial`. [Setup and helper code](11-code-setup.md)

In R, the negative binomial distribution is defined as the number of failures that occur before a target number of successes is reached; i.e., $k - r$. In this text, the distribution is defined in terms of the total number of trials required to observe $r$ successes, where the last trial is necessarily a success.

### 3.5.3 Hypergeometric distribution

Suppose that a large number of deer live in a forest. Researchers are interested in using the capture-recapture method to estimate total population size. A number of deer are captured in an initial sample and marked, then released; at a later time, another sample of deer are captured, and the number of marked and unmarked deer are recorded.[^13] An estimate of the total population can be calculated based on the assumption that the proportion of marked deer in the second sample should equal the proportion of marked deer in the entire population. For example, if 50 deer were initially captured and marked, and then 5 out of 40 deer (12.5%) in a second sample are found to be marked, then the population estimate is 400 deer, since 50 out of 400 is 12.5%.

The capture-recapture method sets up an interesting scenario that requires a new probability distribution. Let $N$ represent the total number of deer in the forest, $m$ the number of marked deer captured in the original sample, and $n$ the number of deer in the second sample. What are the probabilities of obtaining $0, 1, ... , m$ marked deer in the second sample, if $N$ and $m$ are known?

It is helpful to think in terms of a series of Bernoulli trials, where each capture in the second sample represents a trial; consider the trial a success if a marked deer is captured, and a failure if an unmarked deer is captured. If the deer were sampled *with replacement*, such that one deer was sampled, checked if it were marked versus unmarked, then released before another deer was sampled, then the probability of obtaining some number of marked deer in the second sample would be binomially distributed with probability of success $m/N$ (out of $n$ trials). The trials are independent, and the probability of success remains constant across trials.

However, in capture-recapture, the goal is to collect a representative sample such that the proportion of marked deer in the sample can be used to estimate the total population—the sampling is done *without replacement*. Once a trial occurs and a deer is sampled, it is not returned to the population before the next trial. The probability of success is not constant from trial to trial; i.e., these trials are dependent. For example, if a marked deer has just been sampled, then the probability of sampling a marked deer in the next trial decreases, since there is one fewer marked deer available.

Suppose that out of 9 deer, 4 are marked. What is the probability of observing 1 marked deer in a sample of size 3, if the deer are sampled without replacement? First, consider the total number of ways to draw 3 deer from the population; As shown in [Figure 3.23](#^fig-3-23), samples may consist of 3, 2, 1, or 0 marked deer. There are ${4 \choose 3}$ ways to obtain a sample consisting of 3 marked deer out of the 4 total marked deer. By independence, there are ${4 \choose 2} {5 \choose 1}$ ways to obtain a sample consisting of exactly 2 marked deer and 1 unmarked deer. In total, there are 84 possible combinations; this quantity is equivalent to ${9 \choose 3}$. Only ${4 \choose 1} {5 \choose 2} = 40$ of those combinations represent the desired event of exactly 1 marked deer. Thus, the probability of observing 1 marked deer in a sample of size 3, under sampling without replacement, equals $40/84 = 0.476$.

![Possible samples of marked and unmarked deer in a sample n = 3, where m = 4 and N - m = 5. Striped circles represent marked dee|454](images/hgeomschematic.webp)

**Figure 3.23:** Possible samples of marked and unmarked deer in a sample $n = 3$, where $m = 4$ and $N - m = 5$. Striped circles represent marked deer, and empty circles represent unmarked deer. ^fig-3-23

> [!question] Guided practice 3.46
> Suppose that out of 9 deer, 4 are marked. What is the probability of observing 1 marked deer in a sample of size 3, if the deer are sampled with replacement?
>
> > [!success]- Answer
> > Let $X$ represent the number of marked deer in the sample of size 3. If the deer are sampled with replacement, $X \sim \text{Bin}(3, 4/9)$, and $P(X = 1) = { 3 \choose 1 } (4/9)^1 (5/9)^2 = 0.412$.

> [!abstract] Hypergeometric distribution
> The hypergeometric distribution describes the probability of observing $k$ successes in a sample of size $n$, from a population of size $N$, where there are $m$ successes, and individuals are sampled without replacement:
>
> $$
> \begin{align*}
> P(X = k) = \dfrac{{m \choose k} {N - m \choose n-k}}{{N \choose n}}.
> \end{align*}
> $$
>
> Let $p = m/N$, the probability of success. The mean and variance are given by
>
> $$
> \begin{align*}
> \mu &= np
> &\sigma^2&=np(1-p)\frac{N-n}{N-1}
> \end{align*}
> $$
>
> A hypergeometric random variable $X$ can be written as $X \sim \text{HGeom}(m, N-m, n)$.

> [!abstract] Is it hypergeometric? Three conditions to check.
> (1) The trials are dependent.
> (2) Each trial outcome can be classified as a success or failure.
> (3) The probability of a success is different for each trial.

> [!question] Guided practice 3.47
> A small clinic would like to draw a random sample of 10 individuals from their patient list of 120, of which 30 patients are smokers. (a) What is the probability of 6 individuals in the sample being smokers? (b) What is the probability that at least 2 individuals in the sample smoke?
>
> > [!success]- Answer
> > (a) Let $X$ represent the number of smokers in the sample. $P(X = 6) = \dfrac{{30 \choose 6}{90 \choose 4}}{{120 \choose 10}} = 0.013$. (b) $P(X \geq 2) = 1 - P(X \leq 1) = 1 - P(X = 0) - P(X = 1) = 1 - \dfrac{{30 \choose 0}{90 \choose 10}}{{120 \choose 10}} - \dfrac{{30 \choose 1}{90 \choose 9}}{{120 \choose 10}} = 0.768$.

## 3.6 Distributions for pairs of random variables

[Example 3.8](#^eq-3-8) calculated the variability in health care costs for an employee and her partner relying on the assumption that the number of health episodes between the two are not related. It could be reasonable to assume that the health status of one person gives no information about the other’s health, given that the two are not physically related and were not previously living together. However, associations between random variables can be subtle. For example, couples are often attracted to each other because of common interests or lifestyles, which suggests that health status may actually be related.

The relationship between a pair of discrete random variables is a feature of the **joint distribution** of the pair. In this example the joint distribution of annual costs is a table of all possible combinations of costs for the employee and her partner, using the probabilities and costs from the last 10 years (these costs were previously calculated in [Example 3.6](#^eq-3-6) and [Guided Practice 3.7](#^eq-3-7)). Entries in the table are probabilities of pairs of annual costs. For example, the entry 0.25 in the second row and second column of [Figure 3.24](#^fig-3-24) indicates that in approximately 25% of the last 10 years, the employee paid \$1,008 in costs while her partner paid \$988.

|  | **Partner costs, $Y$** |  |
| :-: | --: | --: |
| **Employee costs, $X$** | **\$968** | **\$988** |
| **\$968** | 0.18 | 0.12 |
| **\$1,008** | 0.15 | 0.25 |
| **\$1,028** | 0.04 | 0.16 |
| **\$1,108** | 0.03 | 0.07 |

**Figure 3.24:** Joint distribution of health care costs. ^fig-3-24

More generally, the definition of a joint distribution for a pair of random variables $X$ and $Y$ uses the notion of joint probabilities discussed in [Section 2.2.1](02-probability.md#2.2.1%20Marginal%20and%20joint%20probabilities).

> [!abstract] Joint distribution
> The **joint distribution** $p_{X, Y}(x, y)$ for a pair of random variables $(X, Y)$ is the collection of probabilities
>
> $$
> \begin{align*}
> p(x_i,y_j) = P(X=x_i \text{ and } Y = y_j)
> \end{align*}
> $$
>
> for all pairs of values $(x_i,y_j)$ that the random variables $X$ and $Y$ take on.

Joint distributions are often displayed in tabular form as in [Figure 3.24](#^fig-3-24). If $X$ and $Y$ have $k_1$ and $k_2$ possible values respectively, there will be $(k_1)(k_2)$ possible $(x,y)$ pairs. This is unlike pairs of values $(x,y)$ observed in a dataset, where each observed value of $x$ is usually paired with only one value of $y$. A joint distribution is often best displayed as a table of probabilities, with $(k_1)(k_2)$ entries. [Figure 3.25](#^fig-3-25) shows the general form of the table for the joint distribution of two discrete distributions.

***Values of $Y$***

| **Values of $X$** | $y_1$ | $y_2$ | $\cdots$ | $y_{k_2}$ |
| :-: | :-: | :-: | :-: | :-: |
| $x_1$ | $p(x_1, y_1)$ | $p(x_1, y_2)$ | $\cdots$ | $p(x_1, y_{k_2})$ |
| $x_2$ | $p(x_2, y_1)$ | $p(x_2, y_2)$ | $\cdots$ | $p(x_2, y_{k_2})$ |
| $\vdots$ | $\cdots$ | $\cdots$ | $\cdots$ | $\cdots$ |
| $x_{k_1}$ | $p(x_{k_1}, y_1)$ | $p(x_{k_1}, y_2)$ | $\cdots$ | $p(x_{k_1}, y_{k_2})$ |

**Figure 3.25:** Table for a joint distribution. Entries are probabilities for pairs ($x_i, y_j$). These probabilities can be written as $p(x_i, y_j)$ or more specifically, $p_{X, Y}(x_i, y_j)$. ^fig-3-25

When two variables $X$ and $Y$ have a joint distribution, the **marginal distribution** of $X$ is the collection of probabilities for $X$ when $Y$ is ignored.[^14] If $X$ represents employee costs and $Y$ represents partner costs, the event $(X = \$968)$ consists of the two disjoint events $(X = \$968, Y = \$968)$ and $(X = \$968, Y = \$988)$, so $P(X = \$968) = 0.18 + 0.12 = 0.30$, the sum of the first row of the table. The row sums are the values of the marginal distribution of $X$, while the column sums are the values of the marginal distributions of $Y$. The marginal distributions of $X$ and $Y$ are shown in [Figure 3.26](#^fig-3-26), along with the joint distribution of $X$ and $Y$. The term marginal distribution is apt in this setting—the marginal probabilities appear in the table margins.

|  | **Partner Costs, $Y$** |  |  |
| :-: | --: | --: | :-: |
| **Employee costs, $X$** | **\$968** | **\$988** | **Marg. Dist., $X$** |
| **\$968** | 0.18 | 0.12 | 0.30 |
| **\$1,008** | 0.15 | 0.25 | 0.40 |
| **\$1,028** | 0.04 | 0.16 | 0.20 |
| **\$1,108** | 0.03 | 0.07 | 0.10 |
| **Marg. Dist., $Y$** | 0.40 | 0.60 | 1.00 |

**Figure 3.26:** Joint and marginal distributions of health care costs ^fig-3-26

For a pair of random variables $X$ and $Y$, the **conditional distribution** of $Y$ given a value $x$ of the variable $X$ is the probability distribution of $Y$ when its values are restricted to the value $x$ for $X$. Just as marginal and joint probabilities are used to calculate conditional probabilities, joint and marginal distributions can be used to obtain conditional distributions. If information is observed about the value of one of the correlated random variables, such as $X$, then this information can be used to obtain an updated distribution for $Y$; unlike the marginal distribution of $Y$, the conditional distribution of $Y$ given $X$ accounts for information from $X$.

> [!abstract] Conditional distribution
> The **conditional distribution** $p_{Y|X}(y|x)$ for a pair of random variables $(X, Y)$ is the collection of probabilities
>
> $$
> \begin{align*}
> P(Y = y_j| X = x_i) = \dfrac{P(Y = y_j \text{ and } X = x_i)}{P(X = x_j)}
> \end{align*}
> $$
>
> for all pairs of values $(x_i,y_j)$ that the random variables $X$ and $Y$ take on.

> [!example] Example 3.48
> **Question.** If it is known that the employee’s annual health care cost is \$968, what is the conditional distribution of the partner’s annual health care cost?
>
> **Answer.**
>
> Note that there is a different conditional distribution of $Y$ for every possible value of $X$; this problem specifically asks for the conditional distribution of $Y$ given that $X = \$968$.
>
> $$
> p_{Y|X}(\$968|\$968) = P(Y = \$968 | X = \$968) = \dfrac{P(Y = \$968 \text{ and } X = \$968)}{P(X = \$968)} = \dfrac{0.18}{0.30} = 0.60
> $$
>
> $$
> p_{Y|X}(\$988|\$968) = P(Y = \$988 | X = \$968) = \dfrac{P(Y = \$988 \text{ and } X = \$968)}{P(X = \$968)} = \dfrac{0.12}{0.30} = 0.40
> $$
>
> With the knowledge that the employee’s annual health care cost is \$968, there is a probability of 0.60 that the partner’s cost is \$968 and 0.40 that the partner’s cost is \$988.

^eq-3-48

> [!question] Guided practice 3.49
> Consider two random variables, $X$ and $Y$, with the joint distribution shown in [Figure 3.27](#^fig-3-27).
> (a) Compute the marginal distributions of $X$ and $Y$.
> (b) Identify the joint probability $p_{X,Y}(1, 2)$.
> (c) What is the value of $p_{X, Y}(2, 1)$?
> (d) Compute the conditional distribution of $X$ given that $Y = 2$.
>
> > [!success]- Answer
> > (a)  The marginal distribution of $X$: $p_X(1) = 0.60$, $p_X(4) = 0.40$. The marginal distribution of $Y$: $p_Y(1) = 0.50$, $p_Y(2) = 0.50$ (b) $p_{X,Y}(1, 2) = P(X = 1, Y = 2) = 0.40$ (c) Since $X$ cannot take on value 2, $p_{X, Y}(2, 1) = 0$. (d)  The conditional distribution of $X$ given that $Y = 2$: $p_{X|Y}(1|2) = \frac{p_{X, Y}(1, 2)}{p_Y(2)} = \frac{0.40}{0.50} = 0.80$, $p_{X|Y}(4|2) = \frac{p_{X, Y}(4, 2)}{p_Y(2)} = \frac{0.10}{0.50} = 0.20$.

|  | $Y = 1$ | $Y = 2$ |
| --: | --: | --: |
| $X = 1$ | 0.20 | 0.40 |
| $X = 4$ | 0.30 | 0.10 |

**Figure 3.27:** Joint distribution of $X$ and $Y$ ^fig-3-27

The variance calculation in [Example 3.8](#^eq-3-8) relied on the assumption that the patterns of health care expenses for the two partners were unrelated. In [Example 3.48](#^eq-3-48), 0.40 is the conditional probability that the partner’s health care costs will be \$988, given that the employee’s cost is \$968. The marginal probability that the partner’s health care cost is \$988 is 0.60, which is different from 0.40. The patterns of health care costs are related in that knowing the value of the employee’s costs changes the probabilities associated with partner’s costs. The marginal and conditional distributions of the partner’s costs are not the same.

The notion of independence of two events discussed in [Chapter 2](02-probability.md) can be applied to the setting of random variables. Recall that two events $A$ and $B$ are independent if the conditional probability $P(A|B)$ equals the marginal probability $P(A)$ or equivalently, if the product of the marginal probabilities $P(A)$ and $P(B)$ equals the joint probability $P(A \text{ and }B)$.

A pair $(X,Y)$ of random variables are called **independent random variables** if the conditional distribution for $Y$, given any value of $X$, is the same as the marginal distribution of $Y$. Additionally, if all joint probabilities $P(X = x_i, Y = y_j)$ that comprise the joint distribution of $X$ and $Y$ can be computed from the product of the marginal probabilities, $P(X = x_i)P(Y = y_j)$, $X$ and $Y$ are independent.

> [!abstract] Independent Random Variables
> Two random variables $X$ and $Y$ are independent if the probabilities
>
> $$
> \begin{align*}
> P(Y = y_j| X = x_i) = P(Y = y_j)
> \end{align*}
> $$
>
> for all pairs of values $(x_i,y_j)$.
> Equivalently, $X$ and $Y$ are independent if the probabilities
>
> $$
> \begin{align*}
> P(Y = y_j \text{ and } X = x_i) = P(Y = y_j)P(X = x_i)
> \end{align*}
> $$
>
> for all pairs of values $(x_i,y_j)$.

> [!example] Example 3.50
> **Question.** Demonstrate that the employee’s health care costs and the partner’s health care costs are not independent random variables.
>
> **Answer.**
>
> As shown in [Example 3.48](#^eq-3-48), the conditional distribution of the partner’s annual health care cost given that the employee’s annual cost is \$968 is $P(Y = \$968 | X = \$ 968) = 0.60$, $P(Y = \$988 | X = \$ 968) = 0.40$. However, the marginal distribution of the partner’s annual health care cost is $P(Y = \$968) = 0.40$, $P(Y = \$968) = 0.60$. Thus, $X$ and $Y$ are not independent.
>
> This can also be demonstrated from examining the joint distribution, as shown in [Figure 3.26](#^fig-3-26). The probability that the employee’s cost and partner’s cost are both \$968 is 0.18. The marginal probabilities $P(X = \$968)$ and $P(Y = \$968)$, respectively, are 0.30 and 0.40. Since $(0.40)(0.30) \neq 0.18$, $X$ and $Y$ are dependent random variables.
>
> Note that demonstrating $P(Y = y_j| X = x_i) = P(Y = y_j)$ or $P(Y = y_j \text{ and } X = x_i) = P(Y = y_j)P(X = x_i)$ does not hold for any one $(x_i, y_j)$ pair is sufficient to prove that $X$ and $Y$ are not independent, since independence requires these conditions to hold over *all* pairs of values $(x_i, y_j)$.

> [!question] Guided practice 3.51
> Based on [Figure 3.27](#^fig-3-27), check whether $X$ and $Y$ are independent.
>
> > [!success]- Answer
> > $X$ and $Y$ are not independent. One way to demonstrate this is to compare $p_X(1)$ with $p_{X|Y}(1|2)$. If $X$ were independent of $Y$, then conditioning on $Y = 2$ should not provide any information about $X$, and $p_X(1)$ should equal $p_{X|Y}(1|2)$. However, $p_X(1) = 0.60$ and $p_{X|Y}(1|2) = 0.80$. Thus, $X$ and $Y$ are not independent.

Two random variables that are not independent are called **correlated random variables**. The correlation between two random variables is a measure of the strength of the relationship between them, just as it was for pairs of data points explored in [Section 1.6.1](01-introduction-to-data.md#1.6.1%20Two%20numerical%20variables). There are many examples of correlated random variables, such as height and weight in a population of individuals, or the gestational age and birth weight of newborns.

When two random variables are positively correlated, they tend to increase or decrease together. If one of the variables increases while the other decreases (or vice versa) they are negatively correlated. Correlation is easy to identify in a scatterplot, but is more difficult to identify in a table of a joint distribution. Fortunately, there is a formula to calculate correlation for a joint distribution specified in a table.

Correlation between random variables is similar to correlation between pairs of observations in a dataset, with some important differences. Calculating a correlation $r$ in a dataset was introduced in [Section 1.6.1](01-introduction-to-data.md#1.6.1%20Two%20numerical%20variables) and uses the formula:

$$
\begin{align*}
r &=  \frac{1}{n-1}\sum^{n}_{i=1}
\left(\frac{x_{i}-\overline{x}}
{s_{x}}\right)\left(\frac{y_{i}-\overline{y}}{s_{y}}\right). \tag{3.52}
\end{align*}
$$

The correlation coefficient $r$ is an average of products, with each term in the product measuring the distance between $x$ and its mean $\overline{x}$ and the distance between $y$ and its mean $\overline{y}$, after the distances have been scaled by respective standard deviations.

The compact formula for the correlation between two random variables $X$ and $Y$ uses the same idea:

$$
\rho_{X,Y} = E\left(\frac{X - \mu_x}{\sigma_X}\right)\left(\frac{Y - \mu_Y}{\sigma_Y} \right), \tag{3.53}
$$

^eq-3-53

where $\rho_{X,Y}$ is the correlation between the two variables, and $\mu_X, \mu_Y$, $\sigma_X, \sigma_Y$ are the respective means and standard deviations for $X$ and $Y$. Just as with the mean of a random variable, the expectation in the formula for correlation is a weighted sum of products, with each term weighted by the probability of values for the pair $(X,Y)$. [Equation 3.53](#^eq-3-53) is useful for understanding the analogy between correlation of random variables and correlation of observations in a dataset, but it cannot be used to calculate $\rho_{X,Y}$ without the probability weights. The weights come from the **joint distribution** of the pair of variables $(X,Y)$.

[Equation 3.54](#^eq-3-54) is an expansion of [Equation 3.53](#^eq-3-53). The double summation adds up terms over all combinations of the indices $i$ and $j$.

$$
\rho_{X,Y} = \sum_{i} \sum_{j} p(i,j)\frac{(x_i - \mu_X)}{\text{sd}(X)}\frac{(y_j - \mu_Y)}{\text{sd}(Y)}. \tag{3.54}
$$

^eq-3-54

> [!example] Example 3.55
> **Question.** Compute the correlation between annual health care costs for the employee and her partner.
>
> **Answer.**
>
> As calculated previously, $E(X) = \$1010$, $\text{Var}(X) = 1556$, $E(Y) = \$980$, and $\text{Var}(Y)= 96$. Thus, $SD(X) = \$39.45$ and $SD(Y) = \$9.80$.
>
> $$
> \begin{align*}
> \rho_{X,Y} &= p(x_1,y_1) \frac{(x_1 - \mu_X)}{\text{sd}(X)}\frac{(y_1 - \mu_Y)}{\text{sd}(Y)}
>     + p(x_1,y_2)\frac{(x_1 - \mu_X)}{\text{sd}(X)}\frac{(y_2 - \mu_Y)}{\text{sd}(Y)} \\
> &\phantom{{}=1} + \cdots + p(x_4,y_1)\frac{(x_4 - \mu_X)}{\text{sd}(X)}\frac{(y_1 - \mu_Y)}{\text{sd}(Y)} + p(x_4,y_2)\frac{(x_4 - \mu_X)}{\text{sd}(X)}\frac{(y_2 - \mu_Y)}{\text{sd}(Y)} \\
> &= (0.18) \frac{(968 - 1010)}{39.45}\frac{(968 - 980)}{9.8}
>     + (0.12)\frac{(968 - 1010)}{39.45}\frac{(988 - 980)}{9.8} \\
> &\phantom{{}=1} + \cdots + (0.03)\frac{(1108 - 1010)}{39.45}\frac{(968 - 980)}{9.8} + (0.07)\frac{(1108 - 1010)}{39.45}\frac{(988 - 980)}{9.8} \\
> &= 0.22.
> \end{align*}
> $$
>
> The correlation between annual health care costs for these two individuals is positive. It is reasonable to expect that there might be a positive correlation in health care costs for two individuals in a relationship; for example, if one person contracts the flu, then it is likely the other person will also contract the flu, and both may need to see a doctor.

> [!question] Guided practice 3.56
> Based on [Figure 3.27](#^fig-3-27), compute the correlation between $X$ and $Y$. For your convenience, the following values are provided: $E(X) = 2.2$, $\text{Var}(X) = 2.16$, $E(Y) = 1.5$, $\text{Var}(Y) = 0.25$.
>
> > [!success]- Answer
> > The correlation between $X$ and $Y$ is $\rho_{X, Y} = (0.20)\frac{(1 - 2.2)}{\sqrt{2.16}}\frac{(1 - 1.5)}{\sqrt{0.25}} + \dots + (0.10)\frac{(4 - 2.2)}{\sqrt{2.16}}\frac{(2 - 1.5)}{\sqrt{0.25}} = -0.0208.$

When two random variables $X$ and $Y$ are correlated:

$$
\text{Variance}(X + Y) = \text{Variance}(X) + \text{Variance}(Y) + 
2 \sigma_X \sigma_Y\text{Correlation}(X,Y) \tag{3.57}
$$

^eq-3-57

$$
\text{Variance}(X - Y) = \text{Variance}(X) + \text{Variance}(Y) - 
2 \sigma_X \sigma_Y\text{Correlation}(X,Y). \tag{3.58}
$$

When random variables are positively correlated the variance of the sum or the difference of two variables will be larger than the sum of the two variances. When they are negatively correlated the variance of the sum or difference will be smaller than the sum of the two variances.

The standard deviation for the sum or difference will always be the square root of the variance.

> [!example] Example 3.59
> **Question.** Calculate the standard deviation of the sum of the health care costs for the couple.
>
> **Answer.**
>
> This calculation uses [Equation 3.57](#^eq-3-57) to calculate the variance of the sum. The standard deviation will be the square root of the variance.
>
> $$
> \begin{align*}
> \text{Var}(X + Y) &= \text{Var}(X) + \text{Var}(Y) +
>     2 \sigma_X \sigma_Y \rho_{X,Y} \\
> &= (1556 + 96) + (2)(39.45)(9.80)(0.22) \\
> & = 1822.10.
> \end{align*}
> $$
>
> The standard deviation is $\sqrt{1822.10} = \$42.69$. Because the health care costs are correlated, the standard deviation of the total cost is larger than the value calculated in [Example 3.8](#^eq-3-8) under the assumption that the annual costs were independent.

> [!question] Guided practice 3.60
> Compute the standard deviation of $X - Y$ for the pair of random variables shown in [Figure 3.27](#^fig-3-27).
>
> > [!success]- Answer
> > $\text{Var}(X - Y) = \text{Var}(X) + \text{Var}(Y) - 2\sigma_X \sigma_Y \rho_{X, Y} = 2.16 + 0.25 - 2(\sqrt{2.16})(\sqrt{0.25})(-0.0208) = 2.44$. Thus, $SD(X - Y) = \sqrt{2.44} = 1.56.$

> [!example] Example 3.61
> **Question.** The Association of American Medical Colleges (AAMC) introduced a new version of the Medical College Admission Test (MCAT) in the spring of 2015. Data from the scores were recently released by AAMC.[^15] The test consists of 4 components: chemical and physical foundations of biological systems; critical analysis and reasoning skills; biological and biochemical foundations of living systems; psychological, social and biological foundations of behavior. The overall score is the sum of the individual component scores. The grading for each of the four components is scaled so that the mean score is 125. The means and standard deviations for the four components and the total scores for the population taking the exam in May 2015 exam are shown in [Figure 3.28](#^fig-3-28).
>
> Show that the standard deviation in the table for the total score does not agree with that obtained under the assumption of independence.
>
> **Answer.**
>
> The variance of each component of the score is the square of each standard deviation. Under the assumption of independence, the variance of the total score would be
>
> $$
> \begin{align*}
> \text{Var(Total Score)} &= 3.0^2 + 3.0^2 + 3.0^2 + 3.1^2 \\
> &= 36.61,
> \end{align*}
> $$
>
> so the standard deviation is 6.05, which is less than 10.6.
>
> Since the observed standard deviation is larger than that calculated under independence, this suggests the component scores are positively correlated.
>
> It would not be reasonable to expect that the component scores are independent. Think about a student taking the MCAT exam: someone who scores well on one component of the exam is likely to score well on the other parts.

| **Component** | **Mean** | **Standard Deviation** |
| --- | --: | --: |
| Chem. Phys. Found. | 125 | 3.0 |
| Crit. Analysis | 125 | 3.0 |
| Living Systems | 125 | 3.0 |
| Found. Behavior | 125 | 3.1 |
| **Total Score** | 500 | 10.6 |

**Figure 3.28:** Means and Standard Deviations for MCAT Scores ^fig-3-28

## 3.7 Notes

Thinking in terms of random variables and distributions of probabilities makes it easier to describe all possible outcomes of an experiment or process of interest, versus only considering probabilities on the scale of individual outcomes or sets of outcomes. Several of the fundamental concepts of probability can naturally be extended to probability distributions. For example, the process of obtaining a conditional distribution is analogous to the one for calculating a conditional probability.

Many processes can be modeled using a specific named distribution. The statistical techniques discussed in later chapters, such as hypothesis testing and regression, are often based on particular distributional assumptions. In particular, many methods rely on the assumption that data are normally distributed.

The discussion of random variables and their distribution provided in this chapter only represents an introduction to the topic. In this text, properties of random variables such as expected value or correlation are presented in the context of discrete random variables; these concepts are also applicable to continuous random variables. A course in probability theory will cover additional named distributions as well as more advanced methods for working with distributions.

Lab 1 introduces the general notion of a random variable and its distribution using a simulation, then discusses the binomial distribution. Lab 2 discusses the normal distribution and working with normal probabilities, as well as the Poisson distribution. Lab 3 covers the geometric, negative binomial, and hypergeometric distributions. All three labs include practice problems that illustrate the use of R functions for probability distributions and introduce additional features of the R programming language. Lab 4 discusses distributions for pairs of random variables and some R functions useful for matrix calculations.

## 3.8 Exercises

### 3.8.1 Random variables

#### 3.1 College smokers

At a university, 13% of students smoke.

- (a) Calculate the expected number of smokers in a random sample of 100 students from this university.
- (b) The university gym opens at 9 am on Saturday mornings. One Saturday morning at 8:55 am there are 27 students outside the gym waiting for it to open. Should you use the same approach from part (a) to calculate the expected number of smokers among these 27 students?

[Solution](09-exercise-solutions.md#Solution%203.1)

#### 3.2 Ace of clubs wins

Consider the following card game with a well-shuffled deck of cards. If you draw a red card, you win nothing. If you get a spade, you win \$5. For any club, you win \$10 plus an extra \$20 for the ace of clubs.

- (a) Create a probability model for the amount you win at this game. Also, find the expected winnings for a single game and the standard deviation of the winnings.
- (b) What is the maximum amount you would be willing to pay to play this game? Explain your reasoning.

#### 3.3 Hearts win

In a new card game, you start with a well-shuffled full deck and draw 3 cards without replacement. If you draw 3 hearts, you win \$50. If you draw 3 black cards, you win \$25. For any other draws, you win nothing.

- (a) Create a probability model for the amount you win at this game, and find the expected winnings. Also compute the standard deviation of this distribution.
- (b) If the game costs \$5 to play, what would be the expected value and standard deviation of the net profit (or loss)?
- (c) If the game costs \$5 to play, should you play this game? Explain.

[Solution](09-exercise-solutions.md#Solution%203.3)

#### 3.4 Baggage fees

An airline charges the following baggage fees: \$25 for the first bag and \$35 for the second. Suppose 54% of passengers have no checked luggage, 34% have one piece of checked luggage and 12% have two pieces. We suppose a negligible portion of people check more than two bags.

- (a) Build a probability model, compute the average revenue per passenger, and compute the corresponding standard deviation.
- (b) About how much revenue should the airline expect for a flight of 120 passengers? With what standard deviation? Note any assumptions you make and if you think they are justified.

#### 3.5 Gull clutch size

Large black-tailed gulls usually lay one to three eggs, and rarely have a fourth egg clutch. It is thought that clutch sizes are effectively limited by how effectively parents can incubate their eggs. Suppose that on average, gulls have a 25% of laying 1 egg, 40% of laying 2 eggs, 30% chance of laying 3 eggs, and 5% chance of laying 4 eggs.

- (a) Calculate the expected number of eggs laid by a random sample of 100 gulls.
- (b) Calculate the standard deviation of the number of eggs laid by a random sample of 100 gulls.

[Solution](09-exercise-solutions.md#Solution%203.5)

#### 3.6 Scooping ice cream

Ice cream usually comes in 1.5 quart boxes (48 fluid ounces), and ice cream scoops hold about 2 ounces. However, there is some variability in the amount of ice cream in a box as well as the amount of ice cream scooped out. We represent the amount of ice cream in the box as $X$ and the amount scooped out as $Y$. Suppose these random variables have the following means, standard deviations, and variances:

|  | mean | SD | variance |
| --- | :-: | :-: | :-: |
| $X$ | 48 | 1 | 1 |
| $Y$ | 2 | 0.25 | 0.0625 |

- (a) An entire box of ice cream, plus 3 scoops from a second box is served at a party. How much ice cream do you expect to have been served at this party? What is the standard deviation of the amount of ice cream served?
- (b) How much ice cream would you expect to be left in the box after scooping out one scoop of ice cream? That is, find the expected value of $X-Y$. What is the standard deviation of the amount left in the box?
- (c) Using the context of this exercise, explain why we add variances when we subtract one random variable from another.

### 3.8.2 Binomial distribution

#### 3.7 Underage drinking, Part I

Data collected by the Substance Abuse and Mental Health Services Administration (SAMSHA) suggests that 69.7% of 18-20 year olds consumed alcoholic beverages in any given year.[^16]

- (a) Suppose a random sample of ten 18-20 year olds is taken. Is the use of the binomial distribution appropriate for calculating the probability that exactly six consumed alcoholic beverages? Explain.
- (b) Calculate the probability that exactly 6 out of 10 randomly sampled 18- 20 year olds consumed an alcoholic drink.
- (c) What is the probability that exactly four out of ten 18-20 year olds have *not* consumed an alcoholic beverage?
- (d) What is the probability that at most 2 out of 5 randomly sampled 18-20 year olds have consumed alcoholic beverages?
- (e) What is the probability that at least 1 out of 5 randomly sampled 18-20 year olds have consumed alcoholic beverages?

[Solution](09-exercise-solutions.md#Solution%203.7)

#### 3.8 Chickenpox, Part I

The US CDC estimates that 90% of Americans have had chickenpox by the time they reach adulthood.

- (a) Suppose we take a random sample of 100 American adults. Is the use of the binomial distribution appropriate for calculating the probability that exactly 97 out of 100 randomly sampled American adults had chickenpox during childhood? Explain.
- (b) Calculate the probability that exactly 97 out of 100 randomly sampled American adults had chickenpox during childhood.
- (c) What is the probability that exactly 3 out of a new sample of 100 American adults have *not* had chickenpox in their childhood?
- (d) What is the probability that at least 1 out of 10 randomly sampled American adults have had chickenpox?
- (e) What is the probability that at most 3 out of 10 randomly sampled American adults have *not* had chickenpox?

#### 3.9 Underage drinking, Part II

We learned in [Exercise 3.7](#3.7%20Underage%20drinking,%20Part%20I) that about 70% of 18-20 year olds consumed alcoholic beverages in any given year. We now consider a random sample of fifty 18-20 year olds.

- (a) How many people would you expect to have consumed alcoholic beverages? And with what standard deviation?
- (b) Would you be surprised if there were 45 or more people who have consumed alcoholic beverages?
- (c) What is the probability that 45 or more people in this sample have consumed alcoholic beverages? How does this probability relate to your answer to part (b)?

[Solution](09-exercise-solutions.md#Solution%203.9)

#### 3.10 Chickenpox, Part II

We learned in [Exercise 3.8](#3.8%20Chickenpox,%20Part%20I) that about 90% of American adults had chickenpox before adulthood. We now consider a random sample of 120 American adults.

- (a) How many people in this sample would you expect to have had chickenpox in their childhood? And with what standard deviation?
- (b) Would you be surprised if there were 105 people who have had chickenpox in their childhood?
- (c) What is the probability that 105 or fewer people in this sample have had chickenpox in their childhood? How does this probability relate to your answer to part (b)?

#### 3.11 Donating blood

When patients receive blood transfusions, it is critical that the blood type of the donor is compatible with the patients, or else an immune system response will be triggered. For example, a patient with Type O- blood can only receive Type O- blood, but a patient with Type O+ blood can receive either Type O+ or Type O-. Furthermore, if a blood donor and recipient are of the same ethnic background, the chance of an adverse reaction may be reduced. According to a 10-year donor database, 0.37 of white, non-Hispanic donors are O+ and 0.08 are O-.

- (a) Consider a random sample of 15 white, non-Hispanic donors. Calculate the expected value of individuals who could be a donor to a patient with Type O+ blood. With what standard deviation?
- (b) What is the probability that 3 or more of the people in this sample could donate blood to a patient with Type O- blood?

[Solution](09-exercise-solutions.md#Solution%203.11)

#### 3.12 Sickle cell anemia

Sickle cell anemia is a genetic blood disorder where red blood cells lose their flexibility and assume an abnormal, rigid, “sickle" shape, which results in a risk of various complications. If both parents are carriers of the disease, then a child has a 25% chance of having the disease, 50% chance of being a carrier, and 25% chance of neither having the disease nor being a carrier. If two parents who are carriers of the disease have 3 children, what is the probability that

- (a) two will have the disease?
- (b) none will have the disease?
- (c) at least one will neither have the disease nor be a carrier?
- (d) the first child with the disease will the be $3^{rd}$ child?

#### 3.13 Hepatitis C

Hepatitis C is spread primarily through contact with the blood of an infected person, and is nearly always transmitted through needle sharing among intravenous drug users. Suppose that in a month’s time, an IV drug user has a 30% chance of contracting hepatitis C through needle sharing. What is the probability that 3 out of 5 IV drug users contract hepatitis C in a month? Assume that the drug users live in different parts of the country.

[Solution](09-exercise-solutions.md#Solution%203.13)

#### 3.14 Arachnophobia

A Gallup Poll found that 7% of teenagers (ages 13 to 17) suffer from arachnophobia and are extremely afraid of spiders. At a summer camp there are 10 teenagers sleeping in each tent. Assume that these 10 teenagers are independent of each other. [^17]

- (a) Calculate the probability that at least one of them suffers from arachnophobia.
- (b) Calculate the probability that exactly 2 of them suffer from arachnophobia.
- (c) Calculate the probability that at most 1 of them suffers from arachnophobia.
- (d) If the camp counselor wants to make sure no more than 1 teenager in each tent is afraid of spiders, does it seem reasonable for him to randomly assign teenagers to tents?

#### 3.15 Wolbachia infection

Approximately 12,500 stocks of *Drosophila melanogaster* flies are kept at The Bloomington *Drosophila* Stock Center for research purposes. A 2006 study examined how many stocks were infected with Wolbachia, an intracellular microbe that can manipulate host reproduction for its own benefit. About 30% of stocks were identified as infected. Researchers working with infected stocks should be cautious of the potential confounding effects that Wolbachia infection may have on experiments. Consider a random sample of 250 stocks.

- (a) Calculate the probability that exactly 60 stocks are infected.
- (b) Calculate the probability that at most 60 stocks are infected.
- (c) Calculate the probability that at least 80 stocks are infected.
- (d) If a researcher wants to make sure that no more than 40% of the stocks used for an experiment are infected, does it seem reasonable to take a random sample of 250?

[Solution](09-exercise-solutions.md#Solution%203.15)

#### 3.16 Male children

While it is often assumed that the probabilities of having a boy or a girl are the same, the actual probability of having a boy is slightly higher at 0.51. Suppose a couple plans to have 3 kids.

- (a) Use the binomial model to calculate the probability that two of them will be boys.
- (b) Write out all possible orderings of 3 children, 2 of whom are boys. Use these scenarios to calculate the same probability from part (a) but using the addition rule for disjoint outcomes. Confirm that your answers from parts (a) and (b) match.
- (c) If we wanted to calculate the probability that a couple who plans to have 8 kids will have 3 boys, briefly describe why the approach from part (b) would be more tedious than the approach from part (a).

#### 3.17 Hyponatremia

Hyponatremia (low sodium levels) occurs in a certain proportion of marathon runners during a race. Suppose that historically, the proportion of runners who develop hyponatremia is 0.12. In a certain marathon, there are 200 runners participating.

- (a) How many cases of hyponatremia are expected during the marathon?
- (b) What is the probability of more than 30 cases of hyponatremia occurring?

[Solution](09-exercise-solutions.md#Solution%203.17)

#### 3.18 Sleep deprivation

Consider a senior Statistics concentrator with a packed extracurricular schedule, taking five classes, and writing a thesis. Each time she takes an exam, she either scores very well (at least two standard deviations above the mean) or does not. Her performance on any given exam depends on whether she is operating on a reasonable amount of sleep the night before (more than 7 hours), relatively little sleep (between 4 - 7 hours, inclusive), or practically no sleep (less than 4 hours).

When she has had practically no sleep, she scores very well about 30% of the time. When she has had relatively little sleep, she scores very well 40% of the time. When she has had a reasonable amount of sleep, she scores very well 42% of the time. Over the course of a semester, she has a reasonable amount of sleep 50% of nights, and practically no sleep 30% of nights.

- (a) What is her overall probability of scoring very well on an exam?
- (b) What is the probability she had practically no sleep the night before an exam where she scored very well?
- (c) Suppose that one day she has three exams scheduled. What is the probability that she scores very well on exactly two of the exams, under the assumption that her performance on each exam is independent of her performance on another exam?
- (d) What is the probability that she had practically no sleep the night prior to a day when she scored very well on exactly two out of three exams?

### 3.8.3 Normal distribution

#### 3.19 Area under the curve, Part I

What percent of a standard normal distribution $N(\mu=0, \sigma=1)$ is found in each region? Be sure to draw a graph.

- (a) $Z < -1.35$
- (b) $Z > 1.48$
- (c) $-0.4 < Z < 1.5$
- (d) $|Z| > 2$

[Solution](09-exercise-solutions.md#Solution%203.19)

#### 3.20 Area under the curve, Part II

What percent of a standard normal distribution $N(\mu=0, \sigma=1)$ is found in each region? Be sure to draw a graph.

- (a) $Z > -1.13$
- (b) $Z < 0.18$
- (c) $Z > 8$
- (d) $|Z| < 0.5$

#### 3.21 The standard normal distribution

Consider the standard normal distribution with mean $\mu = 0$ and standard deviation $\sigma=1$.

- (a) What is the probability that an outcome $Z$ is greater than 2.60?
- (b) What is the probability that $Z$ is less than 1.35?
- (c) What is the probability that $Z$ is between -1.70 and 3.10?
- (d) What value of $Z$ cuts off the upper 15% of the distribution?
- (e) What value of $Z$ marks off the lower 20% of the distribution?

[Solution](09-exercise-solutions.md#Solution%203.21)

#### 3.22 Triathlon times

In triathlons, it is common for racers to be placed into age and gender groups. The finishing times of men ages 30-34 has mean of 4,313 seconds with a standard deviation of 583 seconds. The finishing times of the women ages 25-29 has a mean of 5,261 seconds with a standard deviation of 807 seconds. The distribution of finishing times for both groups is approximately normal. Note that a better performance corresponds to a faster finish.

- (a) If a man of the 30-34 age group finishes the race in 4,948 seconds, what percent of the triathletes in the group did he finish faster than?
- (b) If a woman of the 25-29 age group finishes the race in 5,513 seconds, what percent of the triathletes in the group did she finish faster than?
- (c) Calculate the cutoff time for the fastest 5% of athletes in the men’s group.
- (d) Calculate the cutoff time for the slowest 10% of athletes in the women’s group.

#### 3.23 GRE scores

The Graduate Record Examination (GRE) is a standardized test commonly taken by graduate school applicants in the United States. The total score is comprised of three components: Quantitative Reasoning, Verbal Reasoning, and Analytical Writing. The first two components are scored from 130 - 170. The mean score for Verbal Reasoning section for all test takers was 151 with a standard deviation of 7, and the mean score for the Quantitative Reasoning was 153 with a standard deviation of 7.67. Suppose that both distributions are nearly normal.

- (a) A student scores 160 on the Verbal Reasoning section and 157 on the Quantitative Reasoning section. Relative to the scores of other students, which section did the student perform better on?
- (b) Calculate the student’s percentile scores for the two sections. What percent of test takers performed better on the Verbal Reasoning section?
- (c) Compute the score of a student who scored in the 80$^{th}$ percentile on the Quantitative Reasoning section.
- (d) Compute the score of a student who scored worse than 70% of the test takers on the Verbal Reasoning section.

[Solution](09-exercise-solutions.md#Solution%203.23)

#### 3.24 Osteoporosis

The World Health Organization defines osteoporosis in young adults as a measured bone mineral density 2.5 or more standard deviations below the mean for young adults. Assume that bone mineral density follows a normal distribution in young adults. What percentage of young adults suffer from osteoporosis according to this criterion?

#### 3.25 LA weather

The average daily high temperature in June in LA is 77° F with a standard deviation of 5° F. Suppose that the temperatures in June closely follow a normal distribution.

- (a) What is the probability of observing an 83° F temperature or higher in LA during a randomly chosen day in June?
- (b) How cold are the coldest 10% of the days during June in LA?

[Solution](09-exercise-solutions.md#Solution%203.25)

#### 3.26 Clutch volume

A study investigating maternal investment in a frog species found on the Tibetan Plateau reported data on the volume of egg clutches measured across 11 study sites. The distribution is roughly normal, with approximate distribution $N(882.5, 380) \ mm^{3}$.

- (a) What is the probability of observing an egg clutch between volume 700-800 $mm^{3}$?
- (b) How large are the largest 5% of egg clutches?

#### 3.27 Glucose levels

Fasting blood glucose levels for normal non-diabetic individuals are normally distributed in the population, with mean $\mu = 85$ mg/dL and standard deviation $\sigma = 7.5$ mg/dL.

- (a) What is the probability that a randomly chosen member of the population has a fasting glucose level higher than 100 mg/dL?
- (b) What value of fasting glucose level defines the lower $5^{th}$ percentile of the distribution?

[Solution](09-exercise-solutions.md#Solution%203.27)

#### 3.28 Arsenic poisoning

Arsenic blood concentration is normally distributed with mean $\mu = 3.2$ $\mu$g/dl and standard deviation $\sigma = 1.5$ $\mu$g/dl. What range of arsenic blood concentration defines the middle 95% of this distribution?

#### 3.29 Age at childbirth

In the last decade, the average age of a mother at childbirth is 26.4 years, with standard deviation 5.8 years. The distribution of age at childbirth is approximately normal.

- (a) What proportion of women who give birth are 21 years of age or older?
- (b) Giving birth at what age puts a woman in the upper 2.5% of the age distribution?

[Solution](09-exercise-solutions.md#Solution%203.29)

#### 3.30 Find the SD

Find the standard deviation of the distribution in the following situations.

- (a) MENSA is an organization whose members have IQs in the top 2% of the population. IQs are normally distributed with mean 100, and the minimum IQ score required for admission to MENSA is 132.
- (b) Cholesterol levels for women aged 20 to 34 follow an approximately normal distribution with mean 185 milligrams per deciliter (mg/dl). Women with cholesterol levels above 220 mg/dl are considered to have high cholesterol and about 18.5% of women fall into this category.

#### 3.31 Underage drinking, Part III

As first referenced in [Exercise 3.7](#3.7%20Underage%20drinking,%20Part%20I), about 70% of 18-20 year olds consumed alcoholic beverages in 2008. Consider a random sample of fifty 18-20 year olds.

- (a) Of these fifty people, how many would be expected to have consumed alcoholic beverages? With what standard deviation?
- (b) Evaluate the conditions for using the normal approximation to the binomial. What is the probability that 45 or more people in this sample have consumed alcoholic beverages?

[Solution](09-exercise-solutions.md#Solution%203.31)

#### 3.32 Chickenpox, Part III

As first referenced in [Exercise 3.8](#3.8%20Chickenpox,%20Part%20I), about 90% of American adults had chickenpox before adulthood. Consider a random sample of 120 American adults.

- (a) How many people in this sample would be expected to have had chickenpox in their childhood? With what standard deviation?
- (b) Evaluate the conditions for using the normal approximation to the binomial. What is the probability that 105 or fewer people in this sample have had chickenpox in their childhood?

#### 3.33 University admissions

Suppose a university announced that it admitted 2,500 students for the following year’s freshman class. However, the university has dorm room spots for only 1,786 freshman students. If there is a 70% chance that an admitted student will decide to accept the offer and attend this university, what is the approximate probability that the university will not have enough dormitory room spots for the freshman class?

[Solution](09-exercise-solutions.md#Solution%203.33)

#### 3.34 SAT scores

SAT scores (out of 2400) are distributed normally with a mean of 1500 and a standard deviation of 300. Suppose a school council awards a certificate of excellence to all students who score at least 1900 on the SAT, and suppose we pick one of the recognized students at random. What is the probability this student’s score will be at least 2100? (The material covered in [Section 2.2](02-probability.md#2.2%20Conditional%20probability) would be useful for this question.)

#### 3.35 Scores on stats final

The final exam scores of 20 introductory statistics students are plotted below. Do these data appear to follow a normal distribution? Explain your reasoning.

![|304](images/stats-scores-hist.webp)    ![|324](images/stats-scores-qq.webp)

[Solution](09-exercise-solutions.md#Solution%203.35)

#### 3.36 Heights of female college students

The heights of 25 female college students are plotted below. Do these data appear to follow a normal distribution? Explain your reasoning.

![|304](images/college-fem-heights-hist.webp)    ![|324](images/college-fem-heights-qq.webp)

### 3.8.4 Poisson distribution

#### 3.37 Computing Poisson probabilities

This is a simple exercise in computing probabilities for a Poisson random variable. Suppose that $X$ is a Poisson random variable with rate parameter $\lambda = 2$. Calculate $P(X = 2)$, $P(X \leq 2)$, and $P(X \geq 3)$.

[Solution](09-exercise-solutions.md#Solution%203.37)

#### 3.38 Stenographer’s typos

A very skilled court stenographer makes one typographical error (typo) per hour on average.

- (a) What are the mean and the standard deviation of the number of typos this stenographer makes in an hour?
- (b) Calculate the probability that this stenographer makes at most 3 typos in a given hour.
- (c) Calculate the probability that this stenographer makes at least 5 typos over 3 hours.

#### 3.39 Customers at a coffee shop

A coffee shop serves an average of 75 customers per hour during the morning rush.

- (a) What are the mean and the standard deviation of the number of customers this coffee shop serves in one hour during this time of day?
- (b) Would it be considered unusually low if only 60 customers showed up to this coffee shop in one hour during this time of day?
- (c) Calculate the probability that this coffee shop serves 70 customers in one hour during this time of day.

[Solution](09-exercise-solutions.md#Solution%203.39)

#### 3.40 Osteosarcoma in NYC

Osteosarcoma is a relatively rare type of bone cancer. It occurs most often in young adults, age 10 - 19; it is diagnosed in approximately 8 per 1,000,000 individuals per year in that age group. In New York City (including all five boroughs), the number of young adults in this age range is approximately 1,400,000.

- (a) What is the expected number of cases of osteosarcoma in NYC in a given year?
- (b) What is the probability that 15 or more cases will be diagnosed in a given year?
- (c) The largest concentration of young adults in NYC is in the borough of Brooklyn, where the population in that age range is approximately 450,000. What is the probability of 10 or more cases in Brooklyn in a given year?
- (d) Suppose that in a given year, 10 cases of osteosarcoma were observed in NYC, with all 10 cases occurring among young adults living in Brooklyn. An official from the NYC Public Health Department claims that the probability of this event (that is, the probability of 10 or more cases being observed, and all of them occurring in Brooklyn) is what was calculated in part c). Is the official correct? Explain your answer. You may assume that your answer to part c) is correct. This question can be answered without doing any calculations.
- (e) Suppose that over five years, there was one year in which 10 or more cases of osteosarcoma were observed in Brooklyn. Is the probability of this event equal to the probability calculated in part c)? Explain your answer.

#### 3.41 How many cars show up?

For Monday through Thursday when there isn’t a holiday, the average number of vehicles that visit a particular retailer between 2pm and 3pm each afternoon is 6.5, and the number of cars that show up on any given day follows a Poisson distribution.

- (a) What is the probability that exactly 5 cars will show up next Monday?
- (b) What is the probability that 0, 1, or 2 cars will show up next Monday between 2pm and 3pm?
- (c) There is an average of 11.7 people who visit during those same hours from vehicles. Is it likely that the number of people visiting by car during this hour is also Poisson? Explain.

[Solution](09-exercise-solutions.md#Solution%203.41)

#### 3.42 Lost baggage

Occasionally an airline will lose a bag. Suppose a small airline has found it can reasonably model the number of bags lost each weekday using a Poisson model with a mean of 2.2 bags.

- (a) What is the probability that the airline will lose no bags next Monday?
- (b) What is the probability that the airline will lose 0, 1, or 2 bags on next Monday?
- (c) Suppose the airline expands over the course of the next 3 years, doubling the number of flights it makes, and the CEO asks you if it’s reasonable for them to continue using the Poisson model with a mean of 2.2. What is an appropriate recommendation? Explain.

#### 3.43 Hemophilia

Hemophilia is a sex-linked bleeding disorder that slows the blood clotting process. In severe cases of hemophilia, continued bleeding occurs after minor trauma or even in the absence of injury. Hemophilia affects 1 in 5,000 male births. In the United States, about 400 males are born with hemophilia each year; there are approximately 4,000,000 births per year. *Note: this problem is best done using statistical software.*

- (a) What is the probability that at most 380 newborns in a year are born with hemophilia?
- (b) What is the probability that 450 or more newborns in a year are born with hemophilia?
- (c) Consider a hypothetical country in which there are approximately 1.5 million births per year. If the incidence rate of hemophilia is equal to that in the US, how many newborns are expected to have hemophilia in a year, with what standard deviation?

[Solution](09-exercise-solutions.md#Solution%203.43)

#### 3.44 Opioid overdose

The US Centers for Disease Control (CDC) has been monitoring the rate of deaths from opioid overdoses for at least the last 15 years. In 2013, the rate of opioid-related deaths has risen to 6.8 deaths per year per 100,000 non-Hispanic white members. In 2014-2015, the population of Essex County, MA, was approximately 769,000, of whom 73% are non-Hispanic white. Assume that incidence rate of opioid deaths in Essex County is the same as the 2013 national rate. *Note: this problem is best done using statistical software.*

- (a) In 2014, Essex County reported 146 overdose fatalities from opioids. Assume that all of these deaths occurred in the non-Hispanic white members of the population. What is the probability of 146 or more such events a year?
- (b) What was the observed rate of opioid-related deaths in Essex County in 2014, stated in terms of deaths per 100,000 non-Hispanic white members of the population?
- (c) In 2015, Essex County reported 165 opioid-related deaths in its non-Hispanic white population. Using the rate from part (b), calculate the probability of 165 or more such events.

### 3.8.5 Distributions related to Bernoulli trials

#### 3.45 Married women

The 2010 American Community Survey estimates that 47.1% of women ages 15 years and over are married. Suppose that a random sample of women in this age group are selected for a research study. [^18]

- (a) On average, how many women would need to be sampled in order to select a married woman? What is the standard deviation?
- (b) If the proportion of married women were actually 30%, what would be the new mean and standard deviation?
- (c) Based on the answers to parts (a) and (b), how does decreasing the probability of an event affect the mean and standard deviation of the wait time until success?

[Solution](09-exercise-solutions.md#Solution%203.45)

#### 3.46 Donating blood, Part II

Recall from [Problem 3.11](#3.11%20Donating%20blood) that a patient with Type O+ blood can receive either Type O+ or Type O- blood, while a patient with Type O- blood can only receive Type O- blood. According to data collected from blood donors, 0.37 of white, non-Hispanic donors are Type O+ and 0.08 are Type O-. For the following questions, assume that only white, non-Hispanic donors are being tested.

- (a) On average, how many donors would need to be randomly sampled for a Type O+ donor to be identified? With what standard deviation?
- (b) What is the probability that 4 donors must be sampled to identify a Type O+ donor?
- (c) What is the probability that more than 4 donors must be sampled to identify a Type O+ donor?
- (d) What is the probability of the first Type O- donor being found within the first 4 people?
- (e) On average, how many donors would need to be randomly sampled for a Type O- donor to be identified? With what standard deviation?
- (f) What is the probability that fewer than 4 donors must be tested before a Type O- donor is found?

#### 3.47 Wolbachia infection, Part II

Recall from [Problem 3.15](#3.15%20Wolbachia%20infection) that 30% of the *Drosophila* stocks at the BDSC are infected with Wolbachia. Suppose a research assistant randomly samples a stock one at a time until identifying an infected stock.

- (a) Calculate the probability that an infected stock is found within the first 5 stocks sampled.
- (b) What is the probability that no more than 5 stocks must be tested before an infected one is found?
- (c) Calculate the probability that at least 3 stocks must be tested for an infected one to be found.

[Solution](09-exercise-solutions.md#Solution%203.47)

#### 3.48 With and without replacement

In the following situations assume that half of the specified population is male and the other half is female.

- (a) Suppose you’re sampling from a room with 10 people. What is the probability of sampling two females in a row when sampling with replacement? What is the probability when sampling without replacement?
- (b) Now suppose you’re sampling from a stadium with 10,000 people. What is the probability of sampling two females in a row when sampling with replacement? What is the probability when sampling without replacement?
- (c) We often treat individuals who are sampled from a large population as independent. Using your findings from parts (a) and (b), explain whether or not this assumption is reasonable.

#### 3.49 Eye color

A husband and wife both have brown eyes but carry genes that make it possible for their children to have brown eyes (probability 0.75), blue eyes (0.125), or green eyes (0.125).

- (a) What is the probability the first blue-eyed child they have is their third child? Assume that the eye colors of the children are independent of each other.
- (b) On average, how many children would such a pair of parents have before having a blue-eyed child? What is the standard deviation of the number of children they would expect to have until the first blue-eyed child?

[Solution](09-exercise-solutions.md#Solution%203.49)

#### 3.50 Defective rate

A machine that produces a special type of transistor (a component of computers) has a 2% defective rate. The production is considered a random process where each transistor is independent of the others.

- (a) What is the probability that the $10^{th}$ transistor produced is the first with a defect?
- (b) What is the probability that the machine produces no defective transistors in a batch of 100?
- (c) On average, how many transistors would you expect to be produced before the first with a defect? What is the standard deviation?
- (d) Another machine that also produces transistors has a 5% defective rate where each transistor is produced independent of the others. On average how many transistors would you expect to be produced with this machine before the first with a defect? What is the standard deviation?
- (e) Based on your answers to parts (c) and (d), how does increasing the probability of an event affect the mean and standard deviation of the wait time until success?

#### 3.51 Rolling a die

Calculate the following probabilities and indicate which probability distribution model is appropriate in each case. You roll a fair die 5 times. What is the probability of rolling

- (a) the first 6 on the fifth roll?
- (b) exactly three 6s?
- (c) the third 6 on the fifth roll?

[Solution](09-exercise-solutions.md#Solution%203.51)

#### 3.52 Playing darts

Calculate the following probabilities and indicate which probability distribution model is appropriate in each case. A very good darts player can hit the direct center of the board 65% of the time. What is the probability that a player:

- (a) hits the bullseye for the $10^{th}$ time on the $15^{th}$ try?
- (b) hits the bullseye 10 times in 15 tries?
- (c) hits the first bullseye on the third try?

#### 3.53 Cilantro preference

Cilantro leaves are widely used in many world cuisines. While some people enjoy it, others claim that it has a soapy, pungent aroma. A recent study conducted on participants of European ancestry identified a genetic variant that is associated with soapy-taste detection. In the initial questionnaire, 1,994 respondents out of 14,604 reported that they thought cilantro tasted like soap. Suppose that participants are randomly selected one by one.

- (a) What is the probability that the first soapy-taste detector is the third person selected?
- (b) What is the probability that in a sample of ten people, no more than two are soapy-taste detectors?
- (c) What is the probability that three soapy-taste detectors are identified from sampling ten people?
- (d) What is the mean and standard deviation of the number of people that must be sampled if the goal is to identify four soapy-taste detectors?

[Solution](09-exercise-solutions.md#Solution%203.53)

#### 3.54 Serving in volleyball

A not-so-skilled volleyball player has a 15% chance of making the serve, which involves hitting the ball so it passes over the net on a trajectory such that it will land in the opposing team’s court. Suppose that serves are independent of each other.

- (a) What is the probability that on the $10^{th}$ try, the player makes their $3^{rd}$ successful serve?
- (b) Suppose that the player has made two successful serves in nine attempts. What is the probability that their $10^{th}$ serve will be successful?
- (c) Even though parts (a) and (b) discuss the same scenario, explain the reason for the discrepancy in probabilities.

#### 3.55 Cilantro preference, Part II

Recall from [Problem 3.53](#3.53%20Cilantro%20preference) that in a questionnaire, 1,994 respondents out of 14,604 reported that they thought cilantro tasted like soap. Suppose that a random sample of 15 individuals are selected for further study.

- (a) What is the mean and variance of the number of people sampled that are soapy-taste detectors?
- (b) What is the probability that 4 of the people sampled are soapy-taste detectors?
- (c) What is the probability that at most 2 of the people sampled are soapy-taste detectors?
- (d) Suppose that the 15 individuals were sampled with replacement. What is the probability of selecting 4 soapy-taste detectors?
- (e) Compare the answers from parts (b) and (d). Explain why the answers are essentially the same.

[Solution](09-exercise-solutions.md#Solution%203.55)

#### 3.56 Dental caries

A study to examine oral health of schoolchildren in Belgium found that of the 4,351 children examined, 44% were caries free (i.e., free of decay, restorations, and missing teeth). Suppose that children are sampled one by one.

- (a) What is the probability that at least three caries free children are identified from sampling seven children?
- (b) What is the probability that the first caries free child is the second one selected?
- (c) Suppose that in a single school of 350 children, the incidence rate of caries equals the national rate. If 10 schoolchildren are selected at random, what is the probability that at most 2 have caries?
- (d) What is the probability that in a sample of 50 children, no more than 15 are caries free?

### 3.8.6 Distributions for pairs of random variables

#### 3.57 Joint distributions, Part I

Suppose $X$ and $Y$ have the following joint distribution.

|  | Y = -1 | Y = 1 |
| --: | --: | --: |
| X = 0 | 0.20 | 0.40 |
| X = 1 | 0.30 | 0.10 |

- (a) Calculate the marginal distributions of $X$ and $Y$.
- (b) Calculate the mean, variance, and standard deviation of $X$.
- (c) What are the standardized values of $X$?
- (d) The mean and standard deviation of $Y$ are 0 and 1, respectively, and the two standardized values for $Y$ are -1 and 1. Calculate $\rho_{X,Y}$, the correlation coefficient of $X$ and $Y$.
- (e) Are $X$ and $Y$ independent? Explain your answer.

[Solution](09-exercise-solutions.md#Solution%203.57)

#### 3.58 Joint distributions, Part II

Suppose $X$ and $Y$ have the following joint distribution.

|  | Y = -1 | Y = 1 |
| --: | --: | --: |
| X = 0 | 0.25 | 0.25 |
| X = 1 | 0.25 | 0.25 |

- (a) Are $X$ and $Y$ independent?
- (b) Calculate the correlation between $X$ and $Y$.
- (c) Are your answers to parts (a) and (b) consistent? Explain your answer.

#### 3.59 Joint distributions, Part III

Consider the following joint probability distribution:

|  |  | Y |  |
| :-: | :-: | :-: | :-: |
| X | -1 | 0 | 1 |
| -1 | 0.10 | 0 | 0.35 |
| 0 | 0 | 0.10 | 0.10 |
| 1 | 0.15 | 0.10 | 0.10 |

- (a) Calculate the marginal distributions.
- (b) Compute $\mu_X$.
- (c) Compute $\sigma^2_Y$.
- (d) Calculate the conditional distribution of $X$, given $Y = 0$.

[Solution](09-exercise-solutions.md#Solution%203.59)

#### 3.60 Dice rolls and coin tosses

Let $X$ represent the outcome from a roll of a fair six-sided die. Then, toss a fair coin $X$ times and let $Y$ denote the number of tails observed.

- (a) Consider the joint probability table of $X$ and $Y$. How many entries are in the table for the joint distribution of $X$ and $Y$? How many entries equal 0?
- (b) Compute the joint probability $P(X = 1, Y = 0)$.
- (c) Compute the joint probability $P(X = 1, Y = 2)$.
- (d) Compute the joint probability $P(X = 6, Y = 3)$.

#### 3.61 Health insurance claims

In the health insurance example introduced in [Example 3.6](#^eq-3-6), the largest annual expense for the annual employee (\$1,108) was caused by 8 visits to a provider for a knee injury requiring physical therapy. The couple has confidence that this or a similar injury will not happen again in the coming year, and wonders about the effect of reduced visits on expected total health care costs and its variability.

A new joint distribution of health care cost for the couple is shown in the following table:

|  | **Partner costs, $Y$** |  |
| :-: | --: | --: |
| **Employee costs, $X$** | **\$968** | **\$988** |
| **\$968** | 0.18 | 0.12 |
| **\$1,008** | 0.15 | 0.25 |
| **\$1,028** | 0.07 | 0.23 |

- (a) For the partner, will there be a change to the expected cost and its standard deviation?
- (b) Calculated the expected value and standard deviation for the employee’s costs.
- (c) Calculate the expected total cost for the couple.
- (d) Calculate the new correlation for employee and partner costs.
- (e) Calculate the standard deviation of the total cost.

[Solution](09-exercise-solutions.md#Solution%203.61)

[^1]: Some discrete random variables have an infinite number of possible values, such as all the non-negative integers.
[^2]: Formulas in [Section 3.2](#3.2%20Binomial%20distribution) can be used to show that the exact probability is slightly larger than 0.0001.
[^3]: The expected value $E(X)$ can also be expressed as $\mu$, e.g. $\mu=1.5$
[^4]: The deductible also includes care and supplies that are not covered by insurance.
[^5]: Note that the standard deviation always has the same units as the original measurements.
[^6]: Find further information on Milgram’s experiment at    [www.cnr.berkeley.edu/ucce50/ag-labor/7article/article35.htm](http://www.openintro.org/redirect.php?go=textbook-milgram).
[^7]: Other notation for $n$ choose $k$ includes $_nC_k$, $C_n^k$, and $C(n,k)$.
[^8]: $0! = 1$ , $1! = 1$, $2! = 2 \times 1 = 2$, $\dots$, $n! = n\times (n-1) \times \dots 2 \times 1$.
[^9]: As based on a sample of 100 men, from the USDA Food Commodity Intake Database.
[^10]: Also called a **quantile-quantile plot**, or Q-Q plot.
[^11]: These data were collected from [www.nba.com](http://www.openintro.org/redirect.php?go=textbook-nba_com).
[^12]: These data are simulated. In practice, it would be important to check for an association between successive days.
[^13]: It is assumed that enough time has passed so that the marked deer redistribute themselves in the population, and that marked and unmarked deer have equal probability of being captured in the second sample.
[^14]: The marginal distribution of $X$ can be written as $p_X(x)$, and a specific value in the marginal distribution written as $p_X(x_i)$.
[^15]: <https://www.aamc.org/students/download/434504/data/percentilenewmcat.pdf>
[^16]: SAMHSA, Office of Applied Studies, National Survey on Drug Use and Health, 2007 and 2008. [(link)](http://www.openintro.org/redirect.php?go=textbook-SAMHSA_2007_8)
[^17]: Gallup Poll, What Frightens America’s Youth?, March 29, 2005. [(link)](http://www.openintro.org/redirect.php?go=textbook-frightens_youth_2005)
[^18]: U.S. Census Bureau, 2010 American Community Survey, Marital Status. [(link)](http://www.openintro.org/redirect.php?go=textbook-acs_marriage_2010)

---

[← Chapter 2: Probability](02-probability.md) · [Contents](00-contents.md) · [Chapter 4: Foundations for inference →](04-foundations-for-inference.md)
