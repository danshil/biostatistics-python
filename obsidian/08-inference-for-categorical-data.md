# Chapter 8: Inference for categorical data

[← Chapter 7: Multiple linear regression](07-multiple-linear-regression.md) · [Contents](00-contents.md) · [Exercise solutions →](09-exercise-solutions.md)

Previous chapters discussed methods of inference for numerical data; in this chapter, those methods are extended to categorical data, such as binomial proportions or data in two-way tables. While various details of the methods may change, such as the calculations for a test statistic or the distributions used to find a $p$-value, the core ideas and principles behind inference remain the same.

Categorical data arise frequently in medical research because disease outcomes and patient characteristics are often recorded in natural categories such as types of treatment received, whether or not disease advanced to a later stage, or whether or not a patient responded initially to a treatment. In the simplest settings, a binary outcome (yes/no, success/failure, etc) is recorded for a single group of participants, in hopes of learning more about the population from which the participants were drawn. The binomial distribution is often used for the statistical model in this setting, and inference about the binomial probability of success provides information about a population proportion $p$. In more complex settings, participant characteristics are recorded in a categorical variable with two or more levels, and the outcome or response variable itself has two or more levels. In these instances, data are usually summarized in two-way tables with two or more rows and two or more columns.

As with all methods of inference, it is important to understand how the data were collected and whether the data may be viewed as a random sample from a well-identified population, at least approximately. This issue is at least as important as the formulas for test statistics and confidence intervals, and is often overlooked.

Be careful about the notation in this chapter—since $p$ is the standard notation for a population proportion and for a probability, $p$ does double duty in this chapter as a population parameter and significance level.

## 8.1 Inference for a single proportion

Advanced melanoma is an aggressive form of skin cancer that until recently was almost uniformly fatal. In rare instances, a patient’s melanoma stopped progressing or disappeared altogether when the patient’s immune system successfully mounted a response to the cancer. Those observations led to research into therapies that might trigger an immune response in cancer. Some of the most notable successes have been in melanoma, particularly with two new therapies, nivolumab and ipilimumab[^1].

A 2013 report in the New England Journal of Medicine by Wolchok et al. reported the results of a study in which patients were treated with both nivolumab and ipilimumab.[^2] Fifty-three patients were given the new regimens concurrently, and the response to therapy could be evaluated in 52 of the 53. Of the 52 evaluable patients, 21 (40%) experienced a response according to commonly accepted criteria. In previous studies, the proportion of patients responding to one of these agents was 30% or less. How might one compare the new data to past results?

The data from this study are binomial data, with success defined as a response to therapy. Suppose the number of patients who respond in a study like this is represented by the random variable $X$, where $X$ is binomial with parameters $n$ (the number of trials, where each trial is represented by a patient) and $p$ (the unknown population proportion of response). From formulas discussed in [Chapter 3](03-distributions-of-random-variables.md), the mean of $X$ is $np$ and the standard deviation of $X$ is $\sqrt{np(1-p)}$.

Inference about $p$ is based on the sample proportion $\hat{p}$, where $\hat{p} = X/n$. In this case, $\hat{p} = 21/52 = 0.404$. If the sample proportion is nearly normally distributed, the normal approximation to the binomial distribution can be used to conduct inference; this method is commonly used. When $X$ does not have an approximately normal distribution, exact inference can based on the binomial distribution for $X$. Both the normal approximation and exact methods are covered in this chapter.

### 8.1.1 Inference using the normal approximation

A **sample proportion** can be described as a sample mean. If each success in the melanoma data is represented as a `1` and each failure as a `0`, then the sample proportion is the mean of the 52 numerical outcomes:

$$
\begin{align*}
\hat{p} = \frac{\ 0 + 1 + 1 + \cdots + 0\ }{52} = 0.404.
\end{align*}
$$

The distribution of $\hat{p}$ is nearly normal when the distribution of successes and failures is not too strongly skewed.

> [!abstract] Conditions for the sampling distribution of $\boldsymbol{\hat{p}}$ being nearly normal
> The sampling distribution for $\hat{p}$, calculated from a sample of size $n$ from a population with a success proportion $p$, is nearly normal when
>
> 1. the sample observations are independent and
> 2. at least 10 successes and 10 failures are expected in the sample, i.e. $np\geq10$ and $n(1-p)\geq10$. This is called the **success-failure condition**.
>
> If these conditions are met, then the sampling distribution of $\hat{p}$ is approximately normal with mean $p$ and standard error
>
> $$
> \begin{align*}
> SE_{\hat{p}} = \sqrt{\frac{p(1-p)}{n}}. \tag{8.1}
> \end{align*}
> $$

> [!info] Notation: $\hat{p}$: sample proportion; $p$: population proportion

When conducting inference, the population proportion $p$ is unknown. Thus, to construct a confidence interval, the sample proportion $\hat{p}$ can be substituted for $p$ to check the success-failure condition and compute the standard error. In a hypothesis test, $p_0$ is substituted for $p$.

#### Confidence intervals for a proportion

When using the normal approximation to the sampling distribution of $\hat{p}$, a confidence interval for a proportion has the same structure as a confidence interval for a mean; it is centered at the point estimate, with a margin of error calculated from the standard error and appropriate $z^{\star}$ value. The formula for a 95% confidence interval is

$$
\hat{p} \pm 1.96 \sqrt{\frac{\hat{p}(1-\hat{p})}{n}}.
$$

> [!example] Example 8.2
> **Question.** Using the normal approximation, construct an approximate 95% confidence interval for the response probability for patients with advanced melanoma who were administered the combination of nivolumab and ipilimumab.
>
> **Answer.**
>
> The independence and success-failure assumptions should be checked first. Since the outcome of one patient is unlikely to influence that of other patients, the observations are independent. The success-failure condition is satisfied since $n\hat{p} = (52)(.404) = 21 > 10$ and $n\hat{p}(1 - \hat{p}) = (52)(.596) = 31 > 10$.
>
> The point estimate for the response probability, based on a sample of size $n = 52$, is $\hat{p} = 0.404$. For a 95% confidence interval, $z^{\star} = 1.96$. The standard error is estimated as: $\sqrt{\frac{\ \hat{p}(1-\hat{p})\ }{n}} = \sqrt{\frac{(0.404)(1-0.404)}{52}} = 0.068$. The confidence interval is
>
> $$
> 0.404 \pm 1.96 (0.068) \rightarrow (0.27, 0.54)
> $$
>
> The approximate 95% confidence interval for $p$, the population response probability of melanoma patients to the combination of these new drugs, is (0.27, 0.54) or (27%, 54%).

> [!question] Guided practice 8.3
> In New York City on October 23rd, 2014, a doctor who had recently been treating Ebola patients in Guinea went to the hospital with a slight fever and was subsequently diagnosed with Ebola. Soon after, a survey conducted by the Marist Poll, an organization with a carefully designed methodology for drawing random samples from identified populations, found that 82% of New Yorkers favored a "mandatory 21-day quarantine for anyone who has come in contact with an Ebola patient."
>
> > [!success]- Answer
> > [Poll ID NY141026 on maristpoll.marist.edu](http://www.openintro.org/redirect.php?go=textbook-maristpoll_ebola_201410).
>
> a) Verify that the sampling distribution of $\hat{p}$ is nearly normal. b) Construct a 95% confidence interval for $p$, the proportion of New York adults who supported a quarantine for anyone who has come into contact with an Ebola patient.
>
> > [!success]- Answer
> > a) The poll is based on a simple random sample and consists of fewer than 10% of the adult population of New York, which makes independence a reasonable assumption. The success-failure condition is satisfied since, $1042(0.82) > 5$ and $1042(1-0.82) > 5$. b) $0.82 \pm 1.96\sqrt{\frac{0.82(1-0.82)}{1042}} \rightarrow (0.796, 0.844)$.

Did the participants in the melanoma trial constitute a random sample? Patients who participate in clinical trials are unlikely to be a random sample of patients with the disease under study since the patients or their physicians must be aware of the trial, and patients must be well enough to travel to a major medical center and be willing to receive an experimental therapy that may have serious side effects.

Investigators in the melanoma trial were aware that the observed proportion of patients responding in a clinical trial may be different than the hypothetical response probability in the population of patients with advanced melanoma. Study teams try to minimize these systematic differences by following strict specifications for deciding whether patients are eligible for a study. However, there is no guarantee that the results observed in a sample will be replicated in the general population.

Small, initial studies in which there is no control group, like the one described here, are early steps in exploring the value of a new therapy and are used to justify further study of a treatment when the results are substantially different than expected. The largest observed response rate in previous trials of 30% was close to the lower bound of the confidence interval from the study (27%, 54%), so the results were considered adequate justification for continued research on this treatment.

#### Hypothesis testing for a proportion

Just as with inference for population means, confidence intervals for population proportions can be used when deciding whether to reject a null hypothesis. It is useful in most settings, however, to calculate the $p$-value for a test as a measure of the strength of the evidence contradicting the null hypothesis.

When using the normal approximation for the distribution of $\hat{p}$ to conduct a hypothesis test, one should always verify that $\hat{p}$ is nearly normal under $H_0$ by checking the independence and success-failure conditions. Since a hypothesis test is based on the distribution of the test statistic under the null hypothesis, the success-failure condition is checked using the null proportion $p_0$, not the estimate $\hat{p}$.

According to the normal approximation to the binomial distribution, the number of successes in $n$ trials is normally distributed with mean $np_0$ and standard deviation $\sqrt{np(1-p_0)}$. This approximation is valid when $np_0$ and $n(1-p_0)$ are both at least 10.[^3]

Under the null hypothesis, the sample proportion $\hat{p} = X/n$ is approximately distributed as

$$
N \left(p_0, \sqrt{\frac{p_0(1-p_0)}{n}} \right).
$$

The test statistic $z$ for the null hypothesis $H_0: p = p_0$ based on a sample of size $n$ is

$$
\begin{align*}
z &= \dfrac{\text{point estimate - null value}}{SE} \\
&= \dfrac{\hat{p} - p_0}{\sqrt{\frac{(p_0)(1-p_0)}{n}}}.
\end{align*}
$$

> [!example] Example 8.4
> **Question.** Suppose that out of a cohort of 120 patients with stage 1 lung cancer at the Dana-Farber Cancer Institute (DFCI) treated with a new surgical approach, 80 of the patients survive at least 5 years, and suppose that National Cancer Institute statistics indicate that the 5-year survival probability for stage 1 lung cancer patients nationally is 0.60. Do the data collected from 120 patients support the claim that the DFCI population treated with this new form of surgery has a different 5-year survival probability than the national population? Let $\alpha = 0.10$, since this is an early study of the new surgery.
>
> **Answer.**
>
> Test the hypothesis $H_0: p = 0.60$ versus the alternative, $H_A: p \neq 0.60$, using $\alpha = 0.10$. If we assume that the outcome of one patient at DFCI does not influence the outcome of other patients, the independence condition is met, and the success-failure condition is satisfied since $(120)(0.60) = 80 > 5$ and $(120)(1-0.60) = 40 > 5.$ The test statistic is the $z$-score of the point estimate:
>
> $$
> z = \dfrac{\text{point estimate - null value}}{SE} = \dfrac{0.67 - 0.60}{\sqrt{\frac{(0.60)(1-0.60)}{120}}} = 1.57.
> $$
>
> The $p$-value is the probability that a standard normal variable is larger than 1.57 or smaller than -1.57, $P(|Z| > 1.57) = 0.12$ ; since the $p$-value is greater than 0.10, there is insufficient evidence to reject $H_0$ in favor of $H_A$. There is not convincing evidence that the survival probability at DFCI differs from the national survival probability. Had a more traditional 0.05 significance level been used, the data would be even less convincing.

> [!example] Example 8.5
> **Question.** Using the data from the study in advanced melanoma, use the normal approximation to the sampling distribution of $\hat{p}$ to test the null hypothesis that the response probability to the novel combined therapy is 30% against a one-sided alternative that the response proportion is greater than 30%. Let $\alpha = 0.10$.
>
> **Answer.**
>
> The test statistic has value
>
> $$
> z = (0.404 - 0.30)/\sqrt{(0.30)(0.70)/52} = 1.64.
> $$
>
> The one-sided $p$-value is $P(Z \geq 1.64) = 0.05$; there is sufficient evidence to reject the null hypothesis at $\alpha = 0.10$. This is an example of where a two-sided test and a one-sided test yield different conclusions.

> [!question] Guided practice 8.6
> One of the questions on the National Health and Nutrition Examination Survey (introduced in [Chapter 5](05-inference-for-numerical-data.md)) asked participants whether they participated in moderate or vigorous intensity sports, fitness, or recreational activities. In a random sample of 135 adults, 76 answered "Yes" to the question. Based on this evidence, are a majority of American adults physically active?
>
> > [!success]- Answer
> > The observations are independent. Check success-failure: $np_0 = n(1-p_0) = 135(0.5) > 10$. $H_0: p = 0.5$; $H_A: p > 0.5$. Calculate the $z$-score: $z = \frac{0.56 - 0.50}{\sqrt{\frac{0.5(1-0.5)}{135}}} = 1.39$. The $p$-value is 0.08. Since the $p$-value is larger than 0.05, there is insufficient evidence to reject $H_0$; there is not convincing evidence that a majority of Americans are physically active, although the data suggest that may be the case.

### 8.1.2 Inference using exact methods

When the normal approximation to the distribution of $\hat{p}$ may not be accurate, inference is based on exact binomial probabilities. Calculating confidence intervals and $p$-values based on the binomial distribution can be done by hand, with tables of the binomial distribution, or (more easily and accurately) with statistical software. The logic behind computing a $p$-value is discussed here, but the formulas for a confidence interval are complicated and are not shown.

The $p$-value for a hypothesis test corresponds to the sum of the probabilities of all events that are as or more extreme than the sample result. Let $X$ be a binomial random variable with parameters $n$ and $p_0$, where $\hat{p} = x/n$ and $x$ is the observed number of events. If $\hat{p} \leq p_0$, then the one-tail probability equals $P(X \leq x)$; if $\hat{p} > p_0$, then the one-tail probability equals $P(X \geq x)$. These probabilities are calculated using the approaches from [Chapter 3](03-distributions-of-random-variables.md). Two-tailed probabilities are calculated by doubling the appropriate one-tailed value.

> [!example] Example 8.7
> **Question.** In 2009, the FDA Oncology Drug Advisory Committee (ODAC) recommended that the drug Avastin be approved for use in glioblastoma, a form of brain cancer. Tumor shrinkage after taking a drug is called a response; out of 85 patients, 24 exhibited a response. Historically, response probabilities for brain cancer drugs were approximately 0.05, or about 5%. Assess whether there is evidence that the response probability for Avastin is different from previous drugs.
>
> **Answer.**
>
> $H_0: p = 0.05$; $H_A: p \neq 0.05$. Let $\alpha = 0.05$.
>
> The independence condition is satisfied, but the success-failure condition is not, since $np_0 = (85)(0.05) = 4.25 < 5$, so this is a setting where exact binomial probabilities should be used to calculate a $p$-value.
>
> The sample proportion $\hat{p}$ equals $x/n = 24/85 = 0.28$. Since $\hat{p} > p_0$, calculate the two-sided $p$-value from $2 \times P(X \geq 24)$, where $X \sim \text{Binom}(85, 0.05)$.
>
> Calculating the $p$-value is best done in software; the R command `pbinom` returns a value of $5.3486 \times 10^{-12}$.[^4]
>
> The $p$-value is highly significant and suggests that the response probability for Avastin is higher than for previous brain cancer drugs. The FDA staff considered this evidence sufficiently strong to justify approval for the use of the drug, even though the FDA normally requires evidence from two independently conducted randomized trials.

> [!tip]- Code: Exact binomial test (R’s `pbinom`)
>
> > [!example]+ Python
> > ```python
> > from scipy.stats import binom
> >
> > # R: 2 * pbinom(q = 23, size = 85, p = 0.05, lower.tail = FALSE)
> > # P(X >= 24) is P(X > 23), so the cutoff is 23, not 24
> > p_value = 2 * binom.sf(23, n=85, p=0.05)
> > print(f"p = {p_value:.4e}")
> > ```
> >
> > Output:
> >
> > ```text
> > p = 5.3486e-12
> > ```
>
> > [!example]- TypeScript
> > ```typescript
> > import jStat from "jstat";
> >
> > // R: 2 * pbinom(q = 23, size = 85, p = 0.05, lower.tail = FALSE)
> > // 1 - cdf loses precision this far into the tail, so add up P(X = 24) to P(X = 85)
> > let upper = 0;
> > for (let k = 24; k <= 85; k++) upper += jStat.binomial.pdf(k, 85, 0.05);
> > console.log(`p = ${(2 * upper).toExponential(4)}`);
> > ```
> >
> > Output:
> >
> > ```text
> > p = 5.3486e-12
> > ```
>
> > [!example]- Rust
> > ```rust
> > use statrs::distribution::{Binomial, DiscreteCDF};
> >
> > fn main() {
> >     // R: 2 * pbinom(q = 23, size = 85, p = 0.05, lower.tail = FALSE)
> >     // P(X >= 24) is P(X > 23), so the cutoff is 23, not 24
> >     let responses = Binomial::new(0.05, 85).unwrap();
> >     println!("p = {:.4e}", 2.0 * responses.sf(23));
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > p = 5.3486e-12
> > ```
>
> File: `c08_exact_binomial`. [Setup and helper code](11-code-setup.md)

> [!question] Guided practice 8.8
> Medical consultants assist patients with all aspects of an organ donation surgery, with the goal of reducing the possibility of complications during the medical procedure and recovery. To attract customers, one consultant noted that while the usual proportion of complications in liver donation surgeries in the United States is about 10%, only 3 out of her 62 clients experienced complications with liver donor surgeries. Is there evidence to suggest that the proportion of complications in her patients is lower than the national average?
>
> > [!success]- Answer
> > Assume that the 62 patients in her dataset may be viewed as a random sample from patients receiving a donated liver. The sample proportion $\hat{p} = 3/62 = 0.048$. Under the null hypothesis, the expected number of complications is $62(0.10) = 6.2$, so the normal approximation may not be accurate and it is best to use exact binomial probabilities. Since $\hat{p} \leq p_0$, find the $p$-value by calculating $P(X \leq 3)$ when $X$ has a binomial distribution with parameters $n = 62,\, p = 0.10$: $P(X \leq 3) = 0.121$. There is not sufficient evidence to suggest that the proportion of complications among her patients is lower than the national average.

### 8.1.3 Choosing a sample size when estimating a proportion

Whenever possible, a sample size for a study should be estimated before data collection begins. [Section 5.4](05-inference-for-numerical-data.md#5.4%20Power%20calculations%20for%20a%20difference%20of%20means) explored the calculation of sample sizes that allow a hypothesis test comparing two groups to have adequate power. When estimating a proportion, preliminary sample size calculations are often done to estimate a sample size large enough to make the **margin of error** $m$ in a confidence interval sufficiently small for the interval to be useful. Recall that the margin of error $m$ is the term that is added to and subtracted from the point estimate. Statistically, this means estimating a sample size $n$ so that the sample proportion is within some margin of error $m$ of the actual proportion with a certain level of confidence. When the normal approximation is used for a binomial proportion, a sample size sufficiently large to have a margin of error of $m$ will satisfy

$$
\begin{align*}
m = (z^{\star})(\text{s.e.}(\hat{p})) = z^{\star} \sqrt{\frac{(p)(1 - p)}{n}}.
\end{align*}
$$

Algebra can be used to show that the above equation implies

$$
\begin{align*}
n = \frac{(z^{\star})^2(p)(1 - p)}{m^2}.
\end{align*}
$$

In some settings a preliminary estimate for $p$ can be used to calculate $n$. When no estimate is available, calculus can be used to show that $p(1 - p)$ has its largest value when $p = 0.50$, and that conservative value for $p$ is often used to ensure that $n$ is sufficiently large regardless of the value of the unknown population proportion $p$. In that case, $n$ satisfies

$$
\begin{align*}
n \geq \frac{(z^{\star})^2(0.50)(1-0.50)}{m^2} = \frac{(z^{\star})^2}{4m^2}.
\end{align*}
$$

> [!example] Example 8.9
> **Question.** Donor organs for organ transplant are scarce. Studies are conducted to explore whether the population of eligible organs can be expanded. Suppose a research team is studying the possibility of transplanting lungs from hepatitis C positive individuals; recipients can be treated with one of the new drugs that cures hepatitis C. Preliminary studies in organ transplant are often designed to estimate the probability of a successful organ graft 6 months after the transplant. How large should a study be so that the 95% confidence interval for the probability of a successful graft at 6 months is no wider than 20%?
>
> **Answer.**
>
> A confidence interval no wider than 20% has a margin of error of 10%, or 0.10. Using the conservative value p = 0.50,
>
> $$
> n = \frac{(1.96)^2}{(4)(0.10^2)} =  96.04.
> $$
>
> Sample sizes are always rounded up, so the study should have 97 patients.
>
> Since the study will likely yield a value $\hat{p}$ different from 0.50, the final margin of error will be smaller than $\pm 0.10$.

When the confidence coefficient is 95%, 1.96 can replaced by 2 and the sample size formula reduces to

$$
\begin{align*}
n = 1/m^2.
\end{align*}
$$

This remarkably simple formula is often used by practitioners for a quick estimate of sample size.

> [!question] Guided practice 8.10
> A 2015 estimate of Congress’ approval rating was 19%.
>
> > [!success]- Answer
> > [www.gallup.com/poll/183128/five-months-gop-congress-approval-remains-low.aspx](http://www.openintro.org/redirect.php?go=textbook-congress_at_19_in_May2015)
>
> Using this estimate, how large should an additional survey be to produce a margin of error of 0.04 with 95% confidence?
>
> > [!success]- Answer
> > Apply the formula
> >
> > $$
> > \begin{align*}
> > 1.96\times \sqrt{\frac{p(1-p)}{n}} \approx
> > 1.96\times \sqrt{\frac{0.19(1-0.19)}{n}} &\leq 0.04 \qquad\to\qquad n \geq 369.5.
> > \end{align*}
> > $$
> >
> > A sample size of 370 or more would be reasonable.

## 8.2 Inference for the difference of two proportions

Just as inference can be done for the difference of two population means, conclusions can also be drawn about the difference of two population proportions: $p_1 - p_2$.

### 8.2.1 Sampling distribution of the difference of two proportions

The normal model can be applied to $\hat{p}_1 - \hat{p}_2$ if the sampling distribution for each sample proportion is nearly normal and if the samples are independent random samples from the relevant populations.

> [!abstract] Conditions for the sampling distribution of $\hat{p}_1 - \hat{p}_2$ to be approximately normal
> The difference $\hat{p}_1 - \hat{p}_2$ tends to follow a normal model when
>
> - each of the two samples are random samples from a population,
> - the two samples are independent of each other, and
> - each sample proportion follows (approximately) a normal model. This condition is satisfied when $n_1p_1, n_1(1 - p_1), n_2 p_2$ and $n_2(1 - p_2)$ are all $\geq 10$.
>
> The standard error of the difference in sample proportions is
>
> $$
> \begin{align*}
> SE_{\hat{p}_1 - \hat{p}_2}
>     = \sqrt{SE_{\hat{p}_1}^2 + SE_{\hat{p}_2}^2}
>     = \sqrt{\frac{p_1(1-p_1)}{n_1} + \frac{p_2(1-p_2)}{n_2}}, \tag{8.11}
> \end{align*}
> $$
>
> where $p_1$ and $p_2$ are the population proportions, and $n_1$ and $n_2$ are the two sample sizes.

^eq-8-11

### 8.2.2 Confidence intervals for ${p_1 - p_2}$

When calculating confidence intervals for a difference of two proportions using the normal approximation to the binomial, the two sample proportions are used to verify the success-failure condition and to compute the standard error.

> [!example] Example 8.12
> **Question.** The way a question is phrased can influence a person’s response. For example, Pew Research Center conducted a survey with the following question:[^5]
>
> > As you may know, by 2014 nearly all Americans will be required to have health insurance. \[People who do not buy insurance will pay a penalty\] while \[People who cannot afford it will receive financial help from the government\]. Do you approve or disapprove of this policy?
>
> For each randomly sampled respondent, the statements in brackets were randomized: either they were kept in the order given above, or the order of the two statements was reversed. [Figure 8.1](#^fig-8-1) shows the results of this experiment. Calculate and interpret a 90% confidence interval of the difference in the probability of approval of the policy.
>
> **Answer.**
>
> First the conditions for the use of a normal model must be verified. The Pew Research Center uses sampling methods that produce random samples of the US population (at least approximately) and because each group was a simple random sample from less than 10% of the population, the observations are independent, both within the samples and between the samples. The success-failure condition also holds for each sample, so the normal model can be used for confidence intervals for the difference in approval proportions. The point estimate of the difference in support, where $\hat{p}_1$ corresponds to the original ordering and $\hat{p}_2$ to the reversed ordering:
>
> $$
> \hat{p}_{1} - \hat{p}_{2} = 0.47 - 0.34 = 0.13.
> $$
>
> The standard error can be computed from [Equation (8.11)](#^eq-8-11) using the sample proportions:
>
> $$
> SE \approx \sqrt{\frac{0.47(1-0.47)}{771} + \frac{0.34(1-0.34)}{732}} = 0.025.
> $$
>
> For a 90% confidence interval, $z^{\star} = 1.65$:
>
> $$
> point estimate \ \pm\ z^{\star} \times SE \quad \to \quad 0.13 \ \pm\ 1.65 \times  0.025 \quad \to \quad (0.09, 0.17).
> $$
>
> With 90% confidence, the proportion approving the 2010 health care law ranged between 9% and 17% depending on the phrasing of the question. The Pew Research Center interpreted this modestly large difference as an indication that for most of the public, opinions were still fluid on the health insurance mandate. The law eventually passed as the Affordable Health Care Act (ACA).

|  | Sample size ($n_i$) | Approve (%) | Disapprove (%) | Other |
| :-: | :-: | :-: | :-: | :-: |
| Original ordering | 771 | 47 | 49 | 3 |
| Reversed ordering | 732 | 34 | 63 | 3 |

**Figure 8.1:** Results for a Pew Research Center poll where the ordering of two statements in a question regarding healthcare were randomized. ^fig-8-1

### 8.2.3 Hypothesis testing for ${p_1 - p_2}$

Hypothesis tests for $p_1 - p_2$ are usually testing the null hypothesis of no difference between $p_1$ and $p_2$; i.e. $H_0:\,p_1 - p_2 = 0$. Under the null hypothesis, $\hat{p}_1 - \hat{p}_2$ is normally distributed with mean 0 and standard deviation $\sqrt{p(1-p)(\frac{1}{n_1} + \frac{1}{n_2})}$, where under the null hypothesis $p = p_1 = p_2$.

Since $p$ is unknown, an estimate is used to compute the standard error of $\hat{p}_1 - \hat{p}_2$; $p$ can be estimated by $\hat{p}$, the weighted average of the sample proportions $\hat{p}_1$ and $\hat{p}_2$:

$$
\hat{p} = \dfrac{n_{1}\hat{p}_1 + n_{2}\hat{p}_2}{n_{1} + n_{2}} = \dfrac{x_{1} + x_{2}}{n_{1} + n_{2}},
$$

where $x_1$ is the number of observed events in the first sample and $x_2$ is the number of observed events in the second sample. This pooled proportion $\hat{p}$ is also used to check the success-failure condition.

The test statistic $z$ for testing $H_0:\, p_1 = p_2$ versus $H_A: p_1 \neq p_2$ equals:

$$
z = \dfrac{\hat{p}_1 - \hat{p}_2}{\sqrt{\hat{p}(1-\hat{p})\left(\frac{1}{n_1} + \frac{1}{n_2} \right)}}.
$$

> [!example] Example 8.13
> **Question.** The use of screening mammograms for breast cancer has been controversial for decades because the overall benefit on breast cancer mortality is uncertain. Several large randomized studies have been conducted in an attempt to estimate the effect of mammogram screening. A 30-year study to investigate the effectiveness of mammograms versus a standard non-mammogram breast cancer exam was conducted in Canada with 89,835 female participants.[^6] During a 5-year screening period, each woman was randomized to either receive annual mammograms or standard physical exams for breast cancer. During the 25 years following the screening period, each woman was screened for breast cancer according to the standard of care at her health care center.
>
> At the end of the 25 year follow-up period, 1,005 women died from breast cancer. The results by intervention are summarized in [Figure 8.2](#^fig-8-2).
>
> Assess whether the normal model can be used to analyze the study results.
>
> **Answer.**
>
> Since the participants were randomly assigned to each group, the groups can be treated as independent, and it is reasonable to assume independence of patients within each group. Participants in randomized studies are rarely random samples from a population, but the investigators in the Canadian trial recruited participants using a general publicity campaign, by sending personal invitation letters to women identified from general population lists, and through contacting family doctors. In this study, the participants can reasonably be thought of as a random sample.
>
> The pooled proportion $\hat{p}$ is
>
> $$
> \hat{p} = \dfrac{x_{1} + x_{2}}{n_{1} + n_{2}} = \dfrac{500 + 505}{500 + 44,425 + 505 + 44,405} = 0.0112.
> $$
>
> Checking the success-failure condition for each group:
>
> $$
> \begin{align*}
> \hat{p} \times n_{mgm} &= 0.0112 \times \text{44,925} = 503
> & (1 - \hat{p}) \times n_{mgm} &= 0.9888 \times \text{44,925} = \text{44,422} \\
> \hat{p} \times n_{ctrl} &= 0.0112 \times \text{44,910} = 503
> & (1 - \hat{p}) \times n_{ctrl} &= 0.9888 \times \text{44,910} = \text{44,407}
> \end{align*}
> $$
>
> All values are at least 10.
>
> The normal model can be used to analyze the study results.

|  | Death from breast cancer? |  |  |
| --: | --: | :-: | :-: |
|  |  | Yes | No |
| Mammogram |  | 500 | 44,425 |
| Control |  | 505 | 44,405 |

**Figure 8.2:** Summary results for the mammogram study. ^fig-8-2

> [!example] Example 8.14
> **Question.** Do the results from the study provide convincing evidence of a difference in the proportion of breast cancer deaths between women who had annual mammograms during the screening period versus women who received annual screening with physical exams?
>
> **Answer.**
>
> The null hypothesis is that the probability of a breast cancer death is the same for the women in the two groups. If group 1 represents the mammogram group and group 2 the control group, $H_0: p_1 = p_2$ and $H_A: p_1 \neq p_2$. Let $\alpha = 0.05$.
>
> Calculate the test statistic $z$:
>
> $$
> z = \dfrac{0.01113 - 0.01125}{\sqrt{(0.0112)(1-0.0112)\left(\frac{1}{44,925} + \frac{1}{44,910} \right)}} = -0.17.
> $$
>
> The two-sided $p$-value is $P|Z| \ge 0.17 = 0.8650$, which is greater than 0.05. There is insufficient evidence to reject the null hypothesis; the observed difference in breast cancer death rates is reasonably explained by chance.
>
> Evaluating medical treatments typically requires accounting for additional evidence that cannot be evaluated from a statistical test. For example, if mammograms are much more expensive than a standard screening and do not offer clear benefits, there is reason to recommend standard screenings over mammograms. This study also found that a higher proportion of diagnosed breast cancer cases in the mammogram screening arm (3250 in the mammogram group vs 3133 in the physical exam group), despite the nearly equal number of breast cancer deaths. The investigators inferred that mammograms may cause over-diagnosis of breast cancer, a phenomenon in which a breast cancer diagnosed with mammogram and subsequent biopsy may never become symptomatic. The possibility of over-diagnosis is one of the reasons mammogram screening remains controversial.

^eq-8-14

> [!example] Example 8.15
> **Question.** Calculate a 95% confidence interval for the difference in proportions of deaths from breast cancer from the Canadian study.
>
> **Answer.**
>
> The independence and random sampling conditions have already been discussed. The success failure condition should be checked for each sample, since this is not a hypothesis testing context (i.e., there is no null hypothesis). For the mammogram group, $\hat{p}_1 = 0.01113$; $n_1 \hat{p}_1 = (0.1113)(44,925) = 500$ and $n_1 (1 - \hat{p}_1) = 39,925.$ It is easy to show that the success failure condition is holds for the control group as well.
>
> The point estimate for the difference in the probability of death is
>
> $$
> \hat{p}_{1} - \hat{p}_{2} = 0.01113 - 0.01125 = -0.00012,
> $$
>
> or 0.012%.
>
> The standard error for the estimated difference uses the individual estimates of the probability of a death:
>
> $$
> SE \approx \sqrt{\frac{0.01113(1-0.01113)}{44,925} + \frac{0.01125(1-0.01125)}{44,910}} = 0.0007.
> $$
>
> The 95% confidence interval is given by
>
> $$
> -0.00012 \pm (1.96) (0.0007) = (-0.0015, 0.0013).
> $$
>
> With 95% confidence, the difference in the probability of death is between -0.15% and 0.13%. As expected from the large $p$-value, the confidence interval contains the null value 0.

> [!tip]- Code: Comparing two proportions
>
> > [!example]+ Python
> > ```python
> > from math import sqrt
> > from scipy.stats import norm
> >
> > x1, n1 = 500, 44_925  # deaths and total, mammogram group
> > x2, n2 = 505, 44_910  # control group
> > p1, p2 = x1 / n1, x2 / n2
> >
> > # The test pools the groups, because H0 says they share one proportion
> > pooled = (x1 + x2) / (n1 + n2)
> > z = (p1 - p2) / sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n2))
> > print(f"z = {z:.2f}, p = {2 * norm.sf(abs(z)):.3f}")
> >
> > # The interval does not pool
> > margin = norm.ppf(0.975) * sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
> > print(f"95% CI: ({p1 - p2 - margin:.4f}, {p1 - p2 + margin:.4f})")
> > ```
> >
> > Output:
> >
> > ```text
> > z = -0.16, p = 0.870
> > 95% CI: (-0.0015, 0.0013)
> > ```
>
> > [!example]- TypeScript
> > ```typescript
> > import jStat from "jstat";
> >
> > const [x1, n1] = [500, 44_925]; // deaths and total, mammogram group
> > const [x2, n2] = [505, 44_910]; // control group
> > const [p1, p2] = [x1 / n1, x2 / n2];
> >
> > // The test pools the groups, because H0 says they share one proportion
> > const pooled = (x1 + x2) / (n1 + n2);
> > const z = (p1 - p2) / Math.sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n2));
> > console.log(`z = ${z.toFixed(2)}, p = ${(2 * jStat.normal.cdf(-Math.abs(z), 0, 1)).toFixed(3)}`);
> >
> > // The interval does not pool
> > const se = Math.sqrt((p1 * (1 - p1)) / n1 + (p2 * (1 - p2)) / n2);
> > const margin = jStat.normal.inv(0.975, 0, 1) * se;
> > console.log(`95% CI: (${(p1 - p2 - margin).toFixed(4)}, ${(p1 - p2 + margin).toFixed(4)})`);
> > ```
> >
> > Output:
> >
> > ```text
> > z = -0.16, p = 0.870
> > 95% CI: (-0.0015, 0.0013)
> > ```
>
> > [!example]- Rust
> > ```rust
> > use statrs::distribution::{ContinuousCDF, Normal};
> >
> > fn main() {
> >     let dist = Normal::standard();
> >     let (x1, n1) = (500.0, 44_925.0); // deaths and total, mammogram group
> >     let (x2, n2) = (505.0, 44_910.0); // control group
> >     let (p1, p2): (f64, f64) = (x1 / n1, x2 / n2);
> >
> >     // The test pools the groups, because H0 says they share one proportion
> >     let pooled: f64 = (x1 + x2) / (n1 + n2);
> >     let z = (p1 - p2) / (pooled * (1.0 - pooled) * (1.0 / n1 + 1.0 / n2)).sqrt();
> >     println!("z = {z:.2}, p = {:.3}", 2.0 * dist.sf(z.abs()));
> >
> >     // The interval does not pool
> >     let se = (p1 * (1.0 - p1) / n1 + p2 * (1.0 - p2) / n2).sqrt();
> >     let margin = dist.inverse_cdf(0.975) * se;
> >     println!("95% CI: ({:.4}, {:.4})", p1 - p2 - margin, p1 - p2 + margin);
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > z = -0.16, p = 0.870
> > 95% CI: (-0.0015, 0.0013)
> > ```
>
> Exact counts give z = −0.16 and p = 0.870. The book’s −0.17 and 0.865 come from rounding the proportions first.
>
> File: `c08_two_proportions`. [Setup and helper code](11-code-setup.md)

## 8.3 Inference for two or more groups

The comparison of the proportion of breast cancer deaths between the two groups can also be approached using a two-way contingency table, which contains counts for combinations of outcomes for two variables. The results for the mammogram study in this format are shown in [Figure 8.3](#^fig-8-3).

Previously, the main question of interest was stated as, "Is there evidence of a difference in the proportion of breast cancer deaths between the two screening groups?" If the probability of a death from breast cancer does not depend the method of screening, then screening method and outcome are independent. Thus, the question can be re-phrased: "Is there evidence that screening method is associated with outcome?"

Hypothesis testing in a two-way table assesses whether the two variables of interest are associated (i.e., not independent). The approach can be applied to settings with two or more groups and for responses that have two or more categories. The observed number of counts in each table cell are compared to the number of **expected counts**, where the expected counts are calculated under the assumption that the null hypothesis of no association is true. A $\chi^2$ test of significance is based on the differences between observed and expected values in the cells.

| Death from BC | Yes | No | Total |
| --- | --- | --- | --- |
| Mammogram | 500 | 44,425 | 44,925 |
| Control | 505 | 44,405 | 44,910 |
| Total | 1,005 | 88,830 | 89,835 |

**Figure 8.3:** Results of the mammogram study, as a contingency table with marginal totals. ^fig-8-3

> [!question] Guided practice 8.16
> Formulate hypotheses for a contingency-table approach to analyzing the mammogram data.
>
> > [!success]- Answer
> > $H_0$: There is no association between type of breast cancer screening and death from breast cancer. $H_A$: There is an association between type of breast cancer screening and death from breast cancer.

### 8.3.1 Expected counts

If type of breast cancer screening had no effect on outcome in the mammogram data, what would the expected results be?

Recall that if two events $A$ and $B$ are independent, then $P(A \cap B) = P(A)P(B)$. Let $A$ represent assignment to the mammogram group and $B$ the event of death from breast cancer. Under independence, the number of individuals out of 89,835 that are expected to be in the mammogram screening group and die from breast cancer equals:

$$
(89,835) P(A)P(B) = (89,835) \left(\frac{44,925}{89,835}\right) \left(\frac{1,005}{89,835} \right) = 502.6.
$$

Note that the quantities 44,925 and 1,005 are the row and column totals corresponding to the upper left cell of [Figure 8.3](#^fig-8-3), and 89,835 is the total number $n$ of observations in the table. A general formula for computing expected counts for any cell can be written from the marginal totals and the total number of observations.

> [!abstract] Computing expected counts in a two-way table
> To calculate the expected count for the $i^{th}$ row and $j^{th}$ column, compute
>
> $$
> Expected Count_{row i, col j} = \frac{(row {i} total) \times  (column {j} total)}{table total}.
> $$

> [!example] Example 8.17
> **Question.** Calculate expected counts for the data in [Figure 8.3](#^fig-8-3).
>
> **Answer.**
>
> $$
> E_{1,1} = \dfrac{44,925 \times 1,005}{89,835} = 502.6 \qquad E_{1,2} = \dfrac{44,925 \times 88,830}{89,835} = 44,422.4
> $$
>
> $$
> E_{2,1} = \dfrac{2,922 \times 1,005}{89,835} = 502.4 \qquad E_{2,2} = \dfrac{7,078 \times 88,830}{89,835} = 44,407.6
> $$

| Death from BC | Yes | No | Total |
| --- | --- | --- | --- |
| Mammogram | 500 **(502.6)** | 44,425 **(44,422.4)** | 44,925 |
| Control | 505 **(502.4)** | 44,405 **(44,407.6)** | 44,910 |
| Total | 1,005 | 88,830 | 89,835 |

**Figure 8.4:** Results of the mammogram study, with **(expected counts)**. The expected counts should also sum to the row and column totals; this can be a useful check for accuracy.

> [!example] Example 8.18
> **Question.** If a newborn is HIV$^+$, should he or she be treated with nevirapine (NVP) or a more expensive drug, lopinarvir (LPV)? In this setting, success means preventing virologic failure; i.e., growth of the virus. A randomized study was conducted to assess whether there is an association between treatment and outcome.[^7] Of the 147 children administered NVP, about 41% experienced virologic failure; of the 140 children administered LPV, about 19% experienced virologic failure. Construct a table of observed counts and a table of expected counts.
>
> **Answer.**
>
> Convert the proportions to count data: 41% of 147 is approximately 60, and 19% of 140 is approximately 27. The observed results are given in [Figure 8.5](#^fig-8-5).
>
> Calculate the expected counts for each cell:
>
> $$
> E_{1, 1} = \dfrac{87 \times 147}{287} = 44.6 \qquad E_{1, 2} = \dfrac{87 \times 140}{287} = 42.4
> $$
>
> $$
> E_{2, 1} = \dfrac{200 \times 147}{287} = 102.4 \qquad E_{2, 2} = \dfrac{200 \times 140}{287} = 97.6
> $$
>
> The expected counts are summarized in [Figure 8.6](#^fig-8-6).

|  | NVP | LPV | Total |
| --- | --- | --- | --- |
| Virologic Failure | 60 | 27 | 87 |
| Stable Disease | 87 | 113 | 200 |
| Total | 147 | 140 | 287 |

**Figure 8.5:** Observed counts for the HIV study. ^fig-8-5

|  | NVP | LPV | Total |
| --- | --- | --- | --- |
| Virologic Failure | 44.6 | 42.4 | 87 |
| Stable Disease | 102.4 | 97.6 | 200 |
| Total | 147 | 140 | 287 |

**Figure 8.6:** Expected counts for the HIV study. ^fig-8-6

### 8.3.2 The ${\chi^2}$ test statistic

Previously, test statistics have been constructed by calculating the difference between a point estimate and a null value, then dividing by the standard error of the point estimate to standardize the difference. The $\chi^2$ statistic is based on a different idea. In each cell of a table, the difference *observed* - *expected* is a measure of the discrepancy between what was observed in the data and what should have been observed under the null hypothesis of no association. If the row and column variables are highly associated, that difference will be large. Two adjustments are made to the differences before the final statistic is calculated. First, since both positive and negative differences suggest a lack of independence, the differences are squared to remove the effect of the sign. Second, cells with larger counts may have larger discrepancies by chance alone, so the squared differences in each cell are scaled by the number expected in the cell under the hypothesis of independence. The final $\chi^2$ statistic is the sum of these standardized squared differences, where the sum has one term for each cell in the table.

The $\chi^2$ test statistic is calculated as:

> [!info] Notation: $\chi^2$: chi-square test statistic

$$
\chi^2 = \sum_{\text{all cells}} \frac{(\text{observed} - \text{expected})^2}{\text{expected}}.
$$

The theory behind the $\chi^2$ test and its sampling distribution relies on the same normal approximation to the binomial distribution that was introduced earlier. The cases in the dataset must be independent and each expected cell count should be at least 10. The second condition can be relaxed in tables with more than 4 cells.

> [!abstract] Conditions for the $\boldsymbol{\chi^2}$ test
> Two conditions that must be checked before performing a $\chi^2$ test:
>
> - **Independence.** Each case that contributes a count to the table must be independent of all the other cases in the table.
> - **Sample size.** Each expected cell count must be greater than or equal to 10. For tables larger than $2 \times 2$, it is appropriate to use the test if no more than 1/5 of the expected counts are less than 5, and all expected counts are greater than 1.

> [!example] Example 8.19
> **Question.** For the mammogram data, check the conditions for the $\chi^2$ test and calculate the $\chi^2$ test statistic.
>
> **Answer.**
>
> Independence is a reasonable assumption, since individuals have been randomized to either the treatment or control group. Each expected cell count is greater than 10.
>
> $$
> \begin{align*}
> \chi^2 &= \sum_{\text{all cells}} \frac{(\text{observed} - \text{expected})^2}{\text{expected}} \\
> &= \dfrac{(500 - 502.6)^2}{502.6} + \dfrac{(44,425 - 44,422.4)^2}{44,422.4} + \dfrac{(505 - 502.4)^2}{502.4} + \dfrac{(44,405 - 44,407.6)^2}{44,407.6} \\
> &=0.02.
> \end{align*}
> $$

> [!question] Guided practice 8.20
> For the HIV data, check the conditions for the $\chi^2$ test and calculate the $\chi^2$ test statistic.
>
> > [!success]- Answer
> > Independence holds, since this is a randomized study. The expected counts are greater than 10. $\chi^2 = \frac{(60-44.6)^2}{44.6} + \frac{(27-42.4)^2}{42.4} + \frac{(87-102.4)^2}{102.4} + \frac{(113-97.6)^2}{97.6} = 14.7.$

### 8.3.3 Calculating ${p}$-values for a ${\chi^2}$ distribution

The **chi-square distribution** is often used with data and statistics that are positive and right-skewed. The distribution is characterized by a single parameter, the degrees of freedom. [Figure 8.7](#^fig-8-7) demonstrates three general properties of chi-square distributions as the degrees of freedom increases: the distribution becomes more symmetric, the center moves to the right, and the variability increases.

![Three chi-square distributions with varying degrees of freedom.|643](images/chisquaredistributionwithinceasingdf.webp)

**Figure 8.7:** Three chi-square distributions with varying degrees of freedom. ^fig-8-7

The $\chi^2$ statistic from a contingency table has a sampling distribution that approximately follows a $\chi^2$ distribution with degrees of freedom $df = (r-1)(c-1)$, where $r$ is the number of rows and $c$ is the number of columns. Either statistical software or a table can be used to calculate $p$-values from the $\chi^2$ distribution. The **chi-square table** is partially shown in [Figure 8.8](#^fig-8-8), and a more complete table is presented in [Appendix B.3](10-distribution-tables.md#B.3%20Chi-Square%20Probability%20Table). This table is very similar to the $t$-table: each row provides values for distributions with different degrees of freedom, and a cut-off value is provided for specified tail areas. One important difference from the $t$-table is that the $\chi^2$ table only provides upper tail values.

| Upper tail | 0.3 | 0.2 | 0.1 | 0.05 | 0.02 | 0.01 | 0.005 | 0.001 |
| --: | --: | --: | --: | --: | --: | --: | --: | --: |
| df 1 | 1.07 | 1.64 | 2.71 | 3.84 | 5.41 | 6.63 | 7.88 | 10.83 |
| 2 | 2.41 | 3.22 | 4.61 | 5.99 | 7.82 | 9.21 | 10.60 | 13.82 |
| 3 | 3.66 | 4.64 | 6.25 | 7.81 | 9.84 | 11.34 | 12.84 | 16.27 |
| 4 | 4.88 | 5.99 | 7.78 | 9.49 | 11.67 | 13.28 | 14.86 | 18.47 |
| 5 | 6.06 | 7.29 | 9.24 | 11.07 | 13.39 | 15.09 | 16.75 | 20.52 |
| 6 | 7.23 | 8.56 | 10.64 | 12.59 | 15.03 | 16.81 | 18.55 | 22.46 |
| 7 | 8.38 | 9.80 | 12.02 | 14.07 | 16.62 | 18.48 | 20.28 | 24.32 |

**Figure 8.8:** A section of the chi-square table. A complete table is in [Appendix B.3](10-distribution-tables.md#B.3%20Chi-Square%20Probability%20Table). ^fig-8-8

> [!example] Example 8.21
> **Question.** Calculate an approximate $p$-value for the mammogram data, given that the $\chi^2$ statistic equals 0.02. Assess whether the data provides convincing evidence of an association between screening group and breast cancer death.
>
> **Answer.**
>
> The degrees of freedom in a $2 \times 2$ table is 1, so refer to the values in the first column of the probability table. The value 0.02 is less than 1.07, so the $p$-value is greater than 0.3. The data do not provide convincing evidence of an association between screening group and breast cancer death. This supports the conclusions from [Example 8.14](#^eq-8-14), where the $p$-value was calculated to be 0.8650 and is visualized in [Figure 8.9](#^fig-8-9).

![The p-value for the mammogram data is shaded on the  chi^2 distribution with df=1.The shaded area is to the right of x = 0.02.|404](images/mammogrampvalue.webp)

**Figure 8.9:** The $p$-value for the mammogram data is shaded on the $\chi^2$ distribution with $df=1$.The shaded area is to the right of x = 0.02. ^fig-8-9

> [!question] Guided practice 8.22
> Calculate an approximate $p$-value for the HIV data. Assess whether the data provides convincing evidence of an association between treatment and outcome at the $\alpha = 0.01$ significance level.
>
> > [!success]- Answer
> > The $\chi^2$ statistic is 14.7. For degrees of freedom 1, the tail area beyond 14.7 is smaller than 0.001. There is evidence to suggest that treatment is not independent of outcome.

^eq-8-22

### 8.3.4 Interpreting the results of a ${\chi^2}$ test

If the $p$-value from a $\chi^2$ test is small enough to provide evidence to reject the null hypothesis of no association, it is important to explore the results further to understand direction of the observed association. This is done by examining the residuals, the standardized differences of the *observed* - *expected*, for each cell. Instead of using squared differences, the residuals are based on the differences themselves, and the standardizing or scaling factor is $\sqrt{\text{expected}}$. Calculating residuals can be particularly helpful for understanding the results from large tables.

For each cell in a table, the residual equals:

$$
\dfrac{\text{observed} - \text{expected}}{\sqrt{\text{expected}}}.
$$

Residuals with a large magnitude contribute the most to the $\chi^2$ statistic. If a residual is positive, the observed value is greater than the expected value, and vice versa for a negative residual.

> [!example] Example 8.23
> **Question.** In the FAMuSS study introduced in [Chapter 1](01-introduction-to-data.md), researchers measured a variety of demographic and genetic characteristics for about 1,300 participants, including data on race and genotype at a specific locus on the ACTN3 gene ([Figure 8.10](#^fig-8-10)). Is there evidence of an association between genotype and race?
>
> **Answer.**
>
> First, check the assumptions for applying a $\chi^2$ test. It is reasonable to assume independence, since it is unlikely that any participants were related to each other. None of the expected counts, as shown in [Figure 8.11](#^fig-8-11), are less than 5.
>
> $H_0$: Race and genotype are independent.
>
> $H_A$: Race and genotype are not independent.
>
> Let $\alpha = 0.05$.
>
> Calculate the $\chi^2$ statistic:
>
> $$
> \begin{align*}
> \chi^2 &= \sum_{\text{all cells}} \frac{(\text{observed} - \text{expected})^2}{\text{expected}} \\
> &= \dfrac{(16-7.85)^2}{7.85} + \dfrac{(6-11.84)^2}{11.84} + ... + \dfrac{(5 - 6.22)^2}{6.22} \\
> &=19.4.
> \end{align*}
> $$
>
> Calculate the $p$-value: for a table with 3 rows and 5 columns, the $\chi^2$ statistic is distributed with $(3-1)(5-1) = 8$ degrees of freedom. From the table, a $\chi^2$ value of 19.4 corresponds to a tail area between 0.01 and 0.02. Thus, there is sufficient evidence to reject the null hypothesis of independence between race and genotype.
>
> The $p$-value can be obtained using the R function `pchisq` (`pchisq(19.4, df = 8, lower.tail = FALSE)`), which returns a value of 0.012861. To further explore the differences in genotype distribution between races, calculate residuals for each cell ([Figure 8.12](#^fig-8-12)). The largest residuals are in the first row; there are many more African Americans with the CC genotype than expected under independence, and fewer with the CT genotype than expected. The residuals in the second row indicate a similar trend for Asians, but with a less pronounced difference. These results suggest further directions for research; a future study could enroll a larger number of African American and Asian participants to examine whether the observed trend holds with a more representative sample. Geneticists might also be interested in exploring whether this genetic difference between populations has an observable phenotypic effect.

> [!tip]- Code: Chi-square test of independence (R’s `pchisq`)
>
> > [!example]+ Python
> > ```python
> > import numpy as np
> > from scipy.stats import chi2, chi2_contingency
> >
> > # Rows: genotypes CC, CT, TT. Columns: African Am, Asian, Caucasian, Hispanic, Other
> > observed = np.array([[16, 21, 125, 4, 7],
> >                      [6, 18, 216, 10, 11],
> >                      [5, 16, 126, 9, 5]])
> >
> > result = chi2_contingency(observed)
> > print(f"chi-square = {result.statistic:.1f}, df = {result.dof}, p = {result.pvalue:.4f}")
> > print((observed - result.expected_freq) / np.sqrt(result.expected_freq))  # residuals
> >
> > # R: pchisq(19.4, df = 8, lower.tail = FALSE)
> > print(f"{chi2.sf(19.4, df=8):.6f}")
> > ```
> >
> > Output:
> >
> > ```text
> > chi-square = 19.4, df = 8, p = 0.0129
> > [[ 2.90863193  1.25242978 -0.9253891  -1.03920927  0.12088363]
> >  [-1.69802497 -1.24720387  0.77888407 -0.02804356  0.28678513]
> >  [-0.8531017   0.2897136  -0.03244366  1.11294757 -0.49045147]]
> > 0.012861
> > ```
>
> > [!example]- TypeScript
> > ```typescript
> > import jStat from "jstat";
> > import { sum } from "./lib.ts";
> >
> > // Rows: genotypes CC, CT, TT. Columns: African Am, Asian, Caucasian, Hispanic, Other
> > const observed = [
> >   [16, 21, 125, 4, 7],
> >   [6, 18, 216, 10, 11],
> >   [5, 16, 126, 9, 5],
> > ];
> > const rowSums = observed.map(sum);
> > const colSums = observed[0].map((_, j) => sum(observed.map((row) => row[j])));
> > const total = sum(rowSums);
> >
> > const residuals = observed.map((row, i) => row.map((o, j) => {
> >   const expected = (rowSums[i] * colSums[j]) / total;
> >   return (o - expected) / Math.sqrt(expected);
> > }));
> > const chiSq = sum(residuals.flat().map((r) => r ** 2));
> > const df = (rowSums.length - 1) * (colSums.length - 1);
> > console.log(`chi-square = ${chiSq.toFixed(1)}, df = ${df}, p = ${(1 - jStat.chisquare.cdf(chiSq, df)).toFixed(4)}`);
> >
> > // R: pchisq(19.4, df = 8, lower.tail = FALSE)
> > console.log((1 - jStat.chisquare.cdf(19.4, 8)).toFixed(6));
> > ```
> >
> > Output:
> >
> > ```text
> > chi-square = 19.4, df = 8, p = 0.0129
> > 0.012861
> > ```
>
> > [!example]- Rust
> > ```rust
> > use statrs::distribution::{ChiSquared, ContinuousCDF};
> >
> > fn main() {
> >     // Rows: genotypes CC, CT, TT. Columns: African Am, Asian, Caucasian, Hispanic, Other
> >     let observed = [
> >         [16.0, 21.0, 125.0, 4.0, 7.0],
> >         [6.0, 18.0, 216.0, 10.0, 11.0],
> >         [5.0, 16.0, 126.0, 9.0, 5.0],
> >     ];
> >     let row_sums = observed.map(|row| row.iter().sum::<f64>());
> >     let col_sums: [f64; 5] = std::array::from_fn(|j| observed.iter().map(|row| row[j]).sum());
> >     let total: f64 = row_sums.iter().sum();
> >
> >     let mut chi_sq = 0.0;
> >     for (i, row) in observed.iter().enumerate() {
> >         for (j, o) in row.iter().enumerate() {
> >             let expected = row_sums[i] * col_sums[j] / total;
> >             chi_sq += (o - expected).powi(2) / expected;
> >         }
> >     }
> >     let dist = ChiSquared::new(8.0).unwrap(); // (3 - 1)(5 - 1)
> >     println!("chi-square = {chi_sq:.1}, p = {:.4}", dist.sf(chi_sq));
> >
> >     // R: pchisq(19.4, df = 8, lower.tail = FALSE)
> >     println!("{:.6}", dist.sf(19.4));
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > chi-square = 19.4, p = 0.0129
> > 0.012861
> > ```
>
> File: `c08_chi_square`. [Setup and helper code](11-code-setup.md)

|  | CC | CT | TT | Sum |
| --: | --- | --- | --- | --- |
| African American | 16 | 6 | 5 | 27 |
| Asian | 21 | 18 | 16 | 55 |
| Caucasian | 125 | 216 | 126 | 467 |
| Hispanic | 4 | 10 | 9 | 23 |
| Other | 7 | 11 | 5 | 23 |
| Sum | 173 | 261 | 161 | 595 |

**Figure 8.10:** Observed counts for race and genotype data from the FAMuSS study. ^fig-8-10

|  | CC | CT | TT | Sum |
| --: | --- | --- | --- | --- |
| African Am | 7.85 | 11.84 | 7.31 | 27.00 |
| Asian | 15.99 | 24.13 | 14.88 | 55.00 |
| Caucasian | 135.78 | 204.85 | 126.36 | 467.00 |
| Hispanic | 6.69 | 10.09 | 6.22 | 23.00 |
| Other | 6.69 | 10.09 | 6.22 | 23.00 |
| Sum | 173.00 | 261.00 | 161.00 | 595.00 |

**Figure 8.11:** Expected counts for race and genotype data from the FAMuSS study. ^fig-8-11

|  | CC | CT | TT | Sum |
| --: | --- | --- | --- | --- |
| African Am | **2.91** | **-1.70** | -0.85 | 0.00 |
| Asian | **1.25** | **-1.25** | 0.29 | 0.00 |
| Caucasian | -0.93 | 0.78 | -0.03 | 0.00 |
| Hispanic | -1.04 | -0.03 | 1.11 | 0.00 |
| Other | 0.12 | 0.29 | -0.49 | 0.00 |
| Sum | 0.00 | 0.00 | 0.00 | 0.00 |

**Figure 8.12:** Residuals for race and genotype data from the FAMuSS study. ^fig-8-12

> [!example] Example 8.24
> **Question.** In [Guided Practice 8.22](#^eq-8-22), the $p$-value was found to be smaller than 0.001, suggesting that treatment is not independent of outcome. Does the evidence suggest that infants should be given nevirapine or lopinarvir?
>
> **Answer.**
>
> In a $2 \times 2$ table, it is relatively easy to directly compare observed and expected counts. For nevirapine, more infants than expected experienced virologic failure (60 > 44.6), while fewer than expected reached a stable disease state (87 \< 102.4). For lopinarvir, fewer infants than expected experienced virologic failure (27 \< 42.4), and more infants than expected reached a stable disease state (113 > 97.6) ([Figure 8.13](#^fig-8-13)). The outcomes for infants on lopinarvir are better than for those on nevirapine; combined with the results of the significance test, the data suggest that lopinarvir is associated with better treatment outcomes.

^eq-8-24

|  | NVP | LPV | Total |
| --- | --- | --- | --- |
| Virologic Failure | 60 **44.6** | 27 **42.4** | 87 |
| Stable Disease | 87 **102.4** | 113 **97.6** | 200 |
| Total | 147 | 140 | 287 |

**Figure 8.13:** Observed and **(expected)** counts for the HIV study. ^fig-8-13

> [!question] Guided practice 8.25
> Confirm the conclusions reached in [Example 8.24](#^eq-8-24) by analyzing the residuals.
>
> > [!success]- Answer
> > $R_{1, 1} = \frac{(44.6-60)}{\sqrt{44.6}} = 2.31$; $R_{1, 2} = \frac{(42.4-27)}{\sqrt{27}} = -2.37$; $R_{2, 1} = \frac{(87-102.4)}{\sqrt{102.4}} = -1.53$; $R_{2, 2} = \frac{(113-97.6)}{\sqrt{97.6}} = 1.56$. The positive residuals for the upper left and lower right cells indicate that more infants than expected experienced virologic failure on NVP and stable disease on LPV; vice versa for the upper right and lower left cells. The larger magnitude of the residuals for the two NVP cells indicates that most of the discrepancy between observed and expected counts is for outcomes related to NVP.

> [!question] Guided practice 8.26
> [Chapter 1](01-introduction-to-data.md) started with the discussion of a study examining whether exposure to peanut products reduce the rate of a child developing peanut allergies. Children were randomized either to the peanut avoidance or the peanut consumption group; at 5 years of age, each child was tested for peanut allergy using an oral food challenge (OFC). The results of the OFC are reproduced in [Figure 8.14](#^fig-8-14); failing the food challenge indicates an allergic reaction. Assess whether there is evidence for exposure to peanut allergy reducing the chance of developing peanut allergies.
>
> > [!success]- Answer
> > The assumptions for conducting a $\chi^2$ test are satisfied. Calculate a $\chi^2$ test statistic: 24.29. The associated $p$-value is $8.3 \times 10^{-7}$. There is evidence to suggest that treatment group is not independent of outcome. Specifically, a residual analysis shows that in the peanut avoidance group, more children than expected failed the OFC; in the peanut consumption group, more children than expected passed the OFC.

|  | FAIL OFC | PASS OFC | Sum |
| --: | --: | --: | --: |
| Peanut Avoidance | 36 | 227 | 263 |
| Peanut Consumption | 5 | 262 | 267 |
| Sum | 41 | 489 | 530 |

**Figure 8.14:** LEAP Study Results. ^fig-8-14

### 8.3.5 Fisher’s exact test

If sample sizes are too small, the $\chi^2$ distribution does not yield accurate $p$-values for assessing independence of the row and column variables in a table. When expected counts in a table are less than 10, **Fisher’s exact test** is often used to calculate exact levels of significance. This test is usually applied to $2 \times 2$ tables. It can be applied to larger tables, but the logic behind the test is complex and the calculations involved are computationally intensive, so this section covers only $2 \times 2$ tables.

*Clostridium difficile* is a bacterium that causes inflammation of the colon. Antibiotic treatment is typically not effective, particularly for patients who experience multiple recurrences of infection. Infusion of feces from healthy donors has been reported as an effective treatment for recurrent infection. A randomized trial was conducted to compare the efficacy of donor-feces infusion versus vancomycin, the antibiotic typically prescribed to treat *C. difficile* infection. The results of the trial are shown in [Figure 8.15](#^fig-8-15).[^8] A brief calculation shows that all of the expected cell counts are less than 10, so the $\chi^2$ test should not be used as a test for association.

Under the null hypothesis, the probabilities of cure in the fecal infusion and vancomycin groups are equal; i.e., individuals in one group are just as likely to be cured as individuals in the other group. Suppose the probability that an individual is cured, given that he or she was assigned to the fecal infusion group, is $p_1$ and the probability an individual is cured in the vancomycin group is $p_2$. Researchers were interested in testing the null hypothesis $H_0$: $p_1 = p_2$.

|  | Cured | Uncured | Sum |
| --: | --: | --: | --: |
| Fecal Infusion | 13 | 3 | 16 |
| Vancomycin | 4 | 9 | 13 |
| Sum | 17 | 12 | 29 |

**Figure 8.15:** Fecal Infusion Study Results. ^fig-8-15

The $p$-value is the probability of observing results as or more extreme than those observed in the study under the assumption that the null hypothesis is true. Previously discussed methods for significance testing have relied on calculating a test statistic associated with a defined sampling distribution, then obtaining $p$-values from tail areas on the distribution. Fisher’s exact test uses a similar approach, but introduces a new sampling distribution.

The $p$-value for Fisher’s exact test is calculated by adding together the individual conditional probabilities of obtaining each table that is as or more extreme than the one observed, under the null hypothesis and given that the marginal totals are considered fixed.

- When the row and column totals are held constant, the value of any one cell in the table determines the rest of the entries. For example, if the marginal sums in [Figure 8.15](#^fig-8-15) are known, along with the value in one cell (e.g., the upper right equals 3), it is possible to calculate the values in the other three cells. Thus, when marginal totals are considered fixed, each table represents a unique set of results.
- Extreme tables are those which contradict the null hypothesis of $p_1 = p_2$. In the fecal infusion group, under the null hypothesis of no difference in the population proportion cured, one would expect $\frac{16 \times 17}{29} = 9.38$ cured individuals. The 13 observed cured individuals is extreme in the direction of more being cured than expected under the null hypothesis. An extreme result in the other direction would be, for instance, 1 cured patient in the fecal infusion group and 16 in the vancomycin group.

> [!example] Example 8.27
> **Question.** Of the 17 patients cured, 13 were in the fecal infusion group and 4 were in the vancomycin group. Assume that the marginal totals are fixed (i.e., 17 patients were cured, 12 were uncured, and 16 patients were in the fecal infusion group, while 13 were in the vancomycin group). Enumerate all possible sets of results that are more extreme than what was observed, in the same direction.
>
> **Answer.**
>
> The observed results show a case of $\hat{p}_1 > \hat{p}_2$; results that are more extreme consist of cases where more than 13 cured patients were in the fecal infusion group. Under the assumption that the total number of cured patients is constant at 17 and that only 16 patients were assigned to the fecal infusion group (out of 29 patients total), more extreme results are represented by cases where 14, 15, or 16 cured patients were in the fecal infusion group. The following tables illustrate the unique combinations of values for the 4 table cells corresponding to those extreme results.
>
> |  | Cured | Uncured | Sum |
> | --: | :-: | :-: | :-: |
> | Fecal Infusion | 14 | 2 | 16 |
> | Vancomycin | 3 | 10 | 13 |
> | Sum | 17 | 12 | 29 |
>
> |  | Cured | Uncured | Sum |
> | --: | :-: | :-: | :-: |
> | Fecal Infusion | 15 | 1 | 16 |
> | Vancomycin | 2 | 11 | 13 |
> | Sum | 17 | 12 | 29 |
>
> |  | Cured | Uncured | Sum |
> | --: | :-: | :-: | :-: |
> | Fecal Infusion | 16 | 0 | 16 |
> | Vancomycin | 1 | 12 | 13 |
> | Sum | 17 | 12 | 29 |

^eq-8-27

#### Calculating a one-sided ${p}$-value

Suppose that researchers were interested in testing the null hypothesis against the one-sided alternative, $H_A: p_1 > p_2$. To calculate the one-sided $p$-value, sum the probabilities of each table representing results as or more extreme than those observed; specifically, sum the probabilities of observing [Figure 8.15](#^fig-8-15) and the tables in [Example 8.27](#^eq-8-27).

|  | Cured | Uncured | Sum |
| --: | :-: | :-: | :-: |
| Fecal Infusion | $a$ | $b$ | $a+b$ |
| Vancomycin | $c$ | $d$ | $c+d$ |
| Sum | $a+c$ | $b+d$ | $n$ |

**Figure 8.16:** General Layout of Data in Fecal Infusion Study.

The probability of observing a table with cells $a, b, c, d$ given fixed marginal totals $a+b$, $c+d$, $a + c$, and $b +d$ follows the hypergeometric distribution. The hypergeometric distribution was introduced in [Section 3.5.3](03-distributions-of-random-variables.md#3.5.3%20Hypergeometric%20distribution).

$$
P(a,b,c,d) = \text{HGeom}(a+b, c+d, a+c) = \dfrac{ {a+b \choose a} {c+d \choose c}}{{n \choose a+c}} = \dfrac{(a+b)! \text{ } (c+d)! \text{ } (a+c)! \text{ } (b+d)!}{a! \text{ } b! \text{ } c! \text{ } d! \text{ } n!}.
$$

> [!example] Example 8.28
> **Question.** Calculate the probability of observing [Figure 8.15](#^fig-8-15), assuming the margin totals are fixed.
>
> **Answer.**
>
> $$
> P(13, 3, 4, 9) = \dfrac{ {16 \choose 13} {13 \choose 4}}{{29 \choose 17}} = \dfrac{16! \text{ } 13! \text{ } 17! \text{ } 12!}{13! \text{ } 3! \text{ } 4! \text{ } 9! \text{ } 29!} = 7.71 \times 10^{-3}.
> $$
>
> The value 0.0077 represents the probability of observing 13 cured patients out of 16 individuals in the fecal infusion group and 1 cured in the vancomycin group, given that there are a total of 29 patients and 17 were cured overall.

> [!example] Example 8.29
> **Question.** Evaluate the statistical significance of the observed data in [Figure 8.15](#^fig-8-15) using the one-sided alternative $H_A: p_1 > p_2$.
>
> **Answer.**
>
> Calculate the probability of the tables from [Example 8.27](#^eq-8-27). Generally, the formula for these tables is
>
> $$
> P(a, b, c, d) = \dfrac{ {a+b \choose a} {c+d \choose c}}{{n \choose a+c}} = \dfrac{ {16 \choose a} {13 \choose c}}{{29 \choose 17}},
> $$
>
> since the marginal totals from [Figure 8.15](#^fig-8-15) are fixed. The value $a$ ranges from 14, 15, 16, while $c$ ranges from 3, 2, 1.
>
> $$
> \begin{align*}
> P(14, 2, 3, 10) &= \dfrac{ {16 \choose 14} {13 \choose 3}}{{29 \choose 17}} = 6.61 \times 10^{-4} \\
> P(15, 1, 2, 11) &= \dfrac{ {16 \choose 15} {13 \choose 2}}{{29 \choose 17}} = 2.40 \times 10^{-5} \\
> P(16, 0, 1, 12) &= \dfrac{ {16 \choose 16} {13 \choose 1}}{{29 \choose 17}} = 2.51 \times 10^{-7}
> \end{align*}
> $$
>
> The probability of the observed table is $7.71 \times 10^{-3}$, as calculated in the previous example.
>
> The one-sided $p$-value is the sum of these table probabilities: $(7.71 \times 10^{-3}) + (6.61 \times 10^{-4}) + (2.40 \times 10^{-5}) + (2.51 \times 10^{-7}) = 0.0084.$
>
> The results are significant at the $\alpha = 0.05$ significance level. There is evidence to support the one-sided alternative that the proportion of cured patients in the fecal infusion group is higher than the proportion of cured patients in the vancomycin group. However, it is important to note that two-sided alternatives are the standard in medical literature. Conducting a two-sided test would be especially desirable when evaluating a treatment which lacks randomized trials supporting its efficacy, such as donor-feces infusion.

#### Calculating a two-sided ${p}$-value

There are various methods for calculating a two-sided $p$-value in the Fisher’s exact test setting. When the test is calculated by hand, the most common way to calculate a two-sided $p$-value is to double the smaller of the one-sided $p$-values. One other common method used by various statistical computing packages such as R is to classify "more extreme" tables as all tables with probabilities less than that of the observed table, in both directions. The two-sided $p$-value is the sum of probabilities for the qualifying tables. That approach is illustrated in the next example.

> [!example] Example 8.30
> **Question.** Evaluate the statistical significance of the observed data in [Figure 8.15](#^fig-8-15) using the two-sided alternative $H_A: p_1 \neq p_2$.
>
> **Answer.**
>
> Identify tables that are more extreme in the other direction of the observed result, i.e. where the proportion of cured patients in the vancomycin group are higher than in the fecal infusion group. Start with the most extreme cases and calculate probabilities until a table has a $p$-value higher than $7.71 \times 10^{-3}$, the probability of the observed table.
>
> The most extreme result in the $\hat{p}_1 < \hat{p}_2$ direction would be if all patients in the vancomycin group were cured; then 13 of the cured patients would be in the vancomycin group and 4 would be in the fecal transplant group. This table has probability $3.5 \times 10^{-5}$.
>
> |  | Cured | Uncured | Sum |
> | --: | :-: | :-: | :-: |
> | Fecal Infusion | 4 | 12 | 16 |
> | Vancomycin | 13 | 0 | 13 |
> | Sum | 17 | 12 | 29 |
>
> Continue enumerating tables by decreasing the number of cured patients in the vancomycin group. The table with 5 cured patients in the fecal infusion group has probability $1.09 \times 10^{-3}$.
>
> |  | Cured | Uncured | Sum |
> | --: | :-: | :-: | :-: |
> | Fecal Infusion | 5 | 11 | 16 |
> | Vancomycin | 12 | 1 | 13 |
> | Sum | 17 | 12 | 29 |
>
> The table with 6 cured patients in the fecal infusion group has probability 0.012. This value is greater than $7.71 \times 10^{-3}$, so it will not be part of the sum to calculate the two-sided $p$-value.
>
> |  | Cured | Uncured | Sum |
> | --: | :-: | :-: | :-: |
> | Fecal Infusion | 6 | 10 | 16 |
> | Vancomycin | 11 | 2 | 13 |
> | Sum | 17 | 12 | 29 |
>
> As calculated in the previous example, the one-sided $p$-value is $0.0084$. Thus, the two-sided $p$-value for these data equals $0.0084 + (3.5 \times 10^{-5}) + (1.09 \times 10^{-3}) = 0.0095$. The results are significant at the $\alpha = 0.01$ significance level, and there is evidence to support the efficacy of donor-feces infusion as a treatment for recurrent *C. difficile* infection.

> [!tip]- Code: Fisher's exact test
>
> > [!example]+ Python
> > ```python
> > from scipy.stats import fisher_exact
> >
> > #         cured, uncured
> > table = [[13, 3],   # fecal infusion
> >          [4, 9]]    # vancomycin
> >
> > print(f"one-sided p = {fisher_exact(table, alternative='greater').pvalue:.4f}")
> > print(f"two-sided p = {fisher_exact(table).pvalue:.4f}")
> > ```
> >
> > Output:
> >
> > ```text
> > one-sided p = 0.0084
> > two-sided p = 0.0095
> > ```
>
> > [!example]- TypeScript
> > ```typescript
> > import jStat from "jstat";
> >
> > // 29 patients, 17 cured, 16 given fecal infusion. How many of the 16 are cured?
> > const prob = (cured: number) => jStat.hypgeom.pdf(cured, 29, 17, 16);
> > const outcomes = Array.from({ length: 13 }, (_, i) => i + 4); // 4 to 16 are possible
> > const add = (xs: number[]) => xs.reduce((total, x) => total + prob(x), 0);
> >
> > console.log(`one-sided p = ${add(outcomes.filter((x) => x >= 13)).toFixed(4)}`);
> > // Two-sided: every table no more likely than the observed one (allowing for rounding)
> > const cutoff = prob(13) * (1 + 1e-7);
> > console.log(`two-sided p = ${add(outcomes.filter((x) => prob(x) <= cutoff)).toFixed(4)}`);
> > ```
> >
> > Output:
> >
> > ```text
> > one-sided p = 0.0084
> > two-sided p = 0.0095
> > ```
>
> > [!example]- Rust
> > ```rust
> > use statrs::distribution::{Discrete, Hypergeometric};
> >
> > fn main() {
> >     // 29 patients, 17 cured, 16 given fecal infusion. How many of the 16 are cured?
> >     let dist = Hypergeometric::new(29, 17, 16).unwrap();
> >
> >     let one_sided: f64 = (13..=16).map(|x| dist.pmf(x)).sum();
> >     // Two-sided: every table no more likely than the observed one (allowing for rounding)
> >     let cutoff = dist.pmf(13) * (1.0 + 1e-7);
> >     let two_sided: f64 = (4..=16).map(|x| dist.pmf(x)).filter(|p| *p <= cutoff).sum();
> >
> >     println!("one-sided p = {one_sided:.4}");
> >     println!("two-sided p = {two_sided:.4}");
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > one-sided p = 0.0084
> > two-sided p = 0.0095
> > ```
>
> File: `c08_fisher`. [Setup and helper code](11-code-setup.md)

## 8.4 Chi-square tests for the fit of a distribution

The $\chi^2$ test can also be used to examine the appropriateness of hypothesized distribution for a dataset, most commonly when a set of observations falls naturally into categories as in the examples discussed in this section. As with testing in the two-way table setting, expected counts are calculated based on the assumption that the hypothesized distribution is correct, and the statistic is based on the discrepancies between observed and expected counts. The $\chi^2$ sampling distribution for the test statistic is reasonably accurate when each expected count is at least 5 and follows a $\chi^2$ distribution with $k-1$ degrees of freedom, where $k$ is the number of categories. Some guidelines recommend that no more than 1/5 of the cells have expected counts less than 5, but the stricter requirement that all cells have expected counts greater than 5 is safer.

When used in this setting, the $\chi^2$ test is often called a **‘goodness-of-fit’ test**, a term that is often misunderstood. Small $p$-values of the test suggest evidence that a hypothesized distribution is not a good model, but non-significant $p$-values do not imply that the hypothesized distribution is the best model for the data, or even a good one. In the logic of hypothesis testing, failure to reject a null hypothesis cannot be viewed as evidence that the null hypothesis is true.

> [!example] Example 8.31
> **Question.** The participants in the FAMuSS study were volunteers at a university, and so did not come from a random sample of the US population. The participants may not be representative of the general United States population. The $\chi^2$ test can be used to test the null hypothesis that the participants are racially representative of the general population. [Figure 8.17](#^fig-8-17) shows the number observed by racial category in FAMuSS and the proportions of the US population in each of those categories.[^9]
>
> **Answer.**
>
> Under the null hypothesis, the sample proportions should equal the population proportions. For example, since African Americans are 0.128 of the general proportion, $(0.128)(595) = 76.16$ African Americans would be expected in the sample. The rest of the expected counts are shown in [Figure 8.18](#^fig-8-18).
>
> Since each expected count is greater than or equal to 5, the $\chi^2$ distribution can be used to calculate a $p$-value for the test.
>
> $$
> \begin{align*}
> \chi^2 &= \sum_{\text{all cells}} \frac{(\text{observed} - \text{expected})^2}{\text{expected}} \\
> &= \dfrac{(27-76.16)^2}{76.16} + \dfrac{(55-5.95)^2}{5.95} + \dfrac{(467-478.38)^2}{478.38} + \dfrac{(46-34.51)^2}{34.51} \\
> &=440.18.
> \end{align*}
> $$
>
> There are 3 degrees of freedom, since $k = 4$. The $\chi^2$ statistic is extremely large, and the associated tail area is smaller than 0.001. There is more than sufficient evidence to reject the null hypothesis that the sample is representative of the general population. A comparison of the observed and expected values (or the residuals) indicates that the largest discrepancy is with the over-representation of Asian participants.

> [!tip]- Code: Chi-square goodness-of-fit test
>
> > [!example]+ Python
> > ```python
> > import numpy as np
> > from scipy.stats import chisquare
> >
> > # African American, Asian, Caucasian, Other
> > observed = np.array([27, 55, 467, 46])
> > census = np.array([0.128, 0.01, 0.804, 0.058])
> >
> > result = chisquare(observed, f_exp=census * observed.sum())
> > print(f"chi-square = {result.statistic:.1f}, p = {result.pvalue:.2g}")
> > ```
> >
> > Output:
> >
> > ```text
> > chi-square = 440.2, p = 4.4e-95
> > ```
>
> > [!example]- TypeScript
> > ```typescript
> > import jStat from "jstat";
> > import { sum } from "./lib.ts";
> >
> > // African American, Asian, Caucasian, Other
> > const observed = [27, 55, 467, 46];
> > const census = [0.128, 0.01, 0.804, 0.058];
> >
> > const expected = census.map((p) => p * sum(observed));
> > const chiSq = sum(observed.map((o, i) => (o - expected[i]) ** 2 / expected[i]));
> > const p = 1 - jStat.chisquare.cdf(chiSq, observed.length - 1);
> > console.log(`chi-square = ${chiSq.toFixed(1)}, p ${p < 0.001 ? "< 0.001" : `= ${p.toFixed(3)}`}`);
> > ```
> >
> > Output:
> >
> > ```text
> > chi-square = 440.2, p < 0.001
> > ```
>
> > [!example]- Rust
> > ```rust
> > use statrs::distribution::{ChiSquared, ContinuousCDF};
> >
> > fn main() {
> >     // African American, Asian, Caucasian, Other
> >     let observed = [27.0, 55.0, 467.0, 46.0];
> >     let census = [0.128, 0.01, 0.804, 0.058];
> >
> >     let n: f64 = observed.iter().sum();
> >     let chi_sq: f64 = observed.iter().zip(&census)
> >         .map(|(o, p)| (o - n * p).powi(2) / (n * p))
> >         .sum();
> >     let p = ChiSquared::new(observed.len() as f64 - 1.0).unwrap().sf(chi_sq);
> >     println!("chi-square = {chi_sq:.1}, p = {p:.1e}");
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > chi-square = 440.2, p = 4.4e-95
> > ```
>
> The book’s 440.18 uses rounded expected counts.
>
> File: `c08_goodness_of_fit`. [Setup and helper code](11-code-setup.md)

| Race | African American | Asian | Caucasian | Other | Total |
| --- | :-: | :-: | :-: | :-: | --- |
| FAMuSS | 27 | 55 | 467 | 46 | 595 |
| US Census | 0.128 | 0.01 | 0.804 | 0.058 | 1.00 |

**Figure 8.17:** Representation by race in the FAMuSS study versus the general population. ^fig-8-17

| Race | African American | Asian | Caucasian | Other | Total |
| --- | :-: | :-: | :-: | :-: | --- |
| Observed | 27 | 55 | 467 | 46 | 595 |
| Expected | 76.16 | 5.95 | 478.38 | 34.51 | 595 |

**Figure 8.18:** Actual and expected counts in the FAMuSS data. ^fig-8-18

> [!example] Example 8.32
> **Question.** According to Mendelian genetics, alleles segregate independently; if an individual is heterozygous for a gene and has alleles $A$ and $B$, then the alleles have an equal chance of being passed to an offspring. Under this framework, if two individuals with genotype $AB$ mate, then their offspring are expected to exhibit a 1:2:1 genotypic ratio; 25% of the offspring will be $AA$, 50% will be $AB$, and 50% will be $BB$. The term "segregation distortion" refers to a deviation from expected Mendelian frequencies.
>
> At a specific gene locus in the plant *Arabidopsis thaliana*, researchers have observed 84 $AA$ individuals, 233 $AB$ individuals, and 134 $BB$ individuals. Is there evidence of segregation disorder at this locus? Conduct the test at $\alpha = 0.0001$ to account for multiple testing, since the original study examined approximately 250 locations across the genome.
>
> **Answer.**
>
> The Mendelian proportions are 25%, 50%, and 25%. Thus, the expected counts in a group of 451 individuals are: 112.75 $AA$, 225.50 $AB$, and 112.75 $BB$. No expected count is less than 5.
>
> $$
> \begin{align*}
> \chi^2 &= \sum_{\text{all cells}} \frac{(\text{observed} - \text{expected})^2}{\text{expected}} \\
> &= \dfrac{(84-112.75)^2}{112.75} + \dfrac{(233-225.50)^2}{225.50} + \dfrac{(134-112.75)^2}{112.75} \\
> &=11.59.
> \end{align*}
> $$
>
> There are 2 degrees of freedom, since $k = 3$. The $p$-value is between 0.005 and 0.001, which is greater than $\alpha = 0.0001$. There is insufficient evidence to reject the null hypothesis that the offspring ratios correspond to expected Mendelian frequencies; i.e., there is not evidence of segregation distortion at this locus.

## 8.5 Outcome-based sampling: case-control studies

### 8.5.1 Introduction

The techniques so far in this chapter have often relied on the assumption that the data were collected using random sampling from a population. When cases come from a random sample, the sample proportion of observations with a particular outcome should accurately estimate the population proportion, given that the sample size is large enough. When studying rare outcomes, however, moderate sized samples may contain few or none of the outcomes. Persistent pulmonary hypertension of the newborn (PPHN) is a dangerous condition in which the blood vessels in the lungs of a newborn do not relax immediately after birth, leading to inadequate oxygenation. The condition is rare, occurring in about 1.9 per 1,000 live births, so it is difficult to study using random sampling. In the early 2000s, anecdotal evidence began to accumulate that the risk of the condition might be increased if the mother of the newborn had been taking a particular medication for depression, a selective serotonin reuptake inhibitor (SSRI) during the third trimester of pregnancy or even as early as during week 20 of the pregnancy.

One design for studying the issue would enroll two cohorts of women, one in which women were taking SSRIs for depression and one in which they were not. However, if the chance of PPHN was 1.9/1,000 in newborns of a control cohort of 1,000 women, then the probability of observing no cases of PPHN is about 0.15. If the probability of PPHN is elevated among infants born to women taking SSRIs, such as to 3.0/1,000, the chance of observing no cases among 1,000 women is approximately 0.05. Precise measures of the probability of PPHN occurring would require very large cohorts.

An alternative design for studies like this reverses the sampling scheme so that the two cohorts are determined by outcome, rather than exposure; a cohort with the condition and a cohort without the condition are sampled, then exposure to a possible cause is recorded. To apply this design for studying PPHN, a registry of live births could be used to sort births by presence or absence of PPHN. The number in each group in which the mother had been taking SSRIs could then be recorded (based on medical records). Such a design would have the advantage of sufficient numbers of cases with and without PPHN, but it has other limitations which will be discussed later in this section. Traditionally, these studies have been called case-control studies because of the original sampling of individuals with and without a condition. More generally, it is an example of outcome-dependent sampling.

### 8.5.2 ${\chi^2}$ tests of association in case-control studies

In 2006, Chambers, et. al reported a case-control study examining the association of SSRI use and persistent pulmonary hypertension in newborns.[^10] The study team enrolled 337 women whose infants suffered from PPHN and 836 women with similar characteristics but whose infants did not have PPHN. Among the women whose infants had PPHN, 14 had taken an SSRI after week 20 of the pregnancy. In the cohort of women whose infants did not have PPHN, 6 had been taking the medication after week 20. In the subset of women who had been taking an SSRI, the infants are considered ‘exposed’ to the medication. The data from the study are summarized in [Figure 8.19](#^fig-8-19).

| PPHN present | Yes | No | Total |
| --- | --: | --: | --: |
| SSRI exposed | 14 | 6 | 20 |
| SSRI unexposed | 323 | 830 | 1153 |
| Total | 337 | 836 | 1173 |

**Figure 8.19:** SSRI exposure vs observed number of PPHN cases in newborns. ^fig-8-19

The sample of women participating in the study are clearly not a random sample drawn from women who had recently given birth; they were identified according to the disease status of their infants. In this sample, the proportion of newborns with PPHN (337/1173 = 28.7%) is much higher than the disease prevalence in the general population.

Even so, the concept of independence between rows and columns under a null hypothesis of no association still holds. If SSRI use had no effect on the occurrence of PPHN, then the proportions of mothers taking SSRIs among the PPHN and non-PPHN infants should be about the same. In other words, the null hypothesis of equal SSRI use among mothers with/without PPHN affected infants is the hypothesis of no association between SSRI use and PPHN. The test of independence can be conducted using the approach introduced earlier in the chapter.

The expected counts shown in [Figure 8.20](#^fig-8-20) suggest that the $p$-value from a $\chi^2$ test may not be accurate; under the null hypothesis, the expected number of PPHN cases in the SSRI exposed group is less than 10.

| PPHN present | Yes | No | Total |
| --- | --: | --: | --: |
| SSRI exposed | 5.80 | 14.20 | 20 |
| SSRI unexposed | 331.20 | 811.80 | 1153 |
| Total | 337 | 836 | 1173 |

**Figure 8.20:** SSRI exposure vs expected number of PPHN cases in newborn. ^fig-8-20

The $p$-value from Fisher’s exact test is $< 0.001$ ($0.00014$, to be precise), so the evidence is strong that SSRI exposure and PPHN are associated. Fisher’s exact test is often used in studies of rare conditions or exposures since one or more expected cell counts are typically less than 10.

### 8.5.3 Estimates of association in case-control studies

For data in a $2 \times 2$ table, correct point estimates of association depend on the mechanism used to gather the data. In the example of a clinical trial of nevirapine versus lopinarvir discussed in [Section 8.3.1](#8.3.1%20Expected%20counts), the population proportion of children who would experience virologic failure after treatment with one of the drugs can be estimated by the observed proportion of virologic failures while on that drug. For nevirapine, the proportion of children with virologic failure is 60/147 = 0.41, while for lopinarvir the proportion is 27/140 = 0.19. The difference in outcome between the two groups can be summarized by the difference in these proportions. The proportion experiencing virologic failure when treated with nevirapine was 0.12 larger in nevirapine (0.41 - 0.29), so if the two drugs were to be used in a large population, approximately 12% more children treated with nevirapine would experience virologic failure as compared to lopinarvir. The confidence intervals discussed in [Section 8.2.2](#8.2.2%20Confidence%20intervals%20for%20%24%7Bp_1%20-%20p_2%7D%24) can be used to express the uncertainty in this estimate.

Since the proportion of virologic failures can be estimated from the trial data, the relative risk of virologic failure can also be used to estimate the association between treatment and virologic failure. Relative risk is the ratio of two proportions, and was introduced in [Section 1.6.2](01-introduction-to-data.md#1.6.2%20Two%20categorical%20variables). The relative risk of virologic failure with nevirapine versus lopinarvir is $0.41/0.19 = 2.16$. Children treated with nevirapine are estimated to be more than twice as likely to experience virologic failure.

Statistically, the population parameter for the relative risk in the study of HIV$^+$ is a ratio of conditional probabilities:

$$
\begin{align*}
\frac{P(\text{virologic failure}| \text{treatment with nevirapine})}
  {P(\text{virologic failure}|\text{treatment with lopinarvir})}.
\end{align*}
$$

In a study like the PPHN case-control study, the natural population parameter of interest would be the relative risk of PPHN for infants exposed to an SSRI during after week 20 of gestation compared to those who were not exposed. However, in the design of this study, participating mothers were sampled and grouped according to whether their infants did or did not suffer from PPHN, rather than assigned to either SSRI exposure or non-exposure. Relative risk of PPHN from exposure to SSRI cannot be estimated from the data because it is not possible to estimate $P(\text{PPHN} | \text{SSRI exposure})$ and $P(\text{PPHN} | \text{no SSRI exposure})$. In case-control studies, association is estimated using **odds** and **odds ratios** rather than relative risk.

The **odds** of SSRI exposure among the cases are given by the fraction

$$
\text{odds}{_\text{cases}} = \frac{P(\text{SSRI exposure} | \text{PPHN})}
  {P(\text{no SSRI exposure} | \text{PPHN})} = \frac{14/337}{323/337} = \frac{14}{323}.
$$

The odds of SSRI exposure among the controls are given by the fraction

$$
\text{odds}{_\text{controls}} = \frac{P(\text{SSRI exposure} | \text{no PPHN})}
  {P(\text{no SSRI exposure} | \text{no PPHN})} = \frac{6/836}{830/836} = \frac{6}{830}.
$$

The ratio of the odds, the odds ratio, compares the odds of exposure among the cases to the odds of exposure among the controls:

$$
OR_{\text{exposure, cases vs. controls}} = \frac{\text{odds}{_\text{cases}}}{\text{odds}{_\text{controls}}} = \frac{14/323}{6/830} = \frac{(14)(830)}{(323)(6)} =  6.00.
$$

A population odds ratio of, for example, 1.5, implies that the odds of exposure in cases are 50% larger than the odds of exposure in controls. For this study, the odds ratio of 6.00 implies that the odds of SSRI exposure in infants with PPHN are 6 times as large as the odds of exposure in infants without PPHN. Epidemiologists describe this odds ratio as the odds of exposure given presence of PPHN compared to the odds of exposure given absence of PPHN. An OR greater than 1 suggests that the exposure may be a risk factor for the disease or condition under study. Epidemiologists also use the term **relative odds** as a synonym for odds ratio.

Surprisingly, the odds ratio of exposure comparing cases to controls is equivalent to the odds ratio of disease comparing exposed to unexposed.[^11] With a specific example, it is easy to see how the fraction for the odds ratios are numerically equivalent:

$$
OR_{\text{disease, exposed versus unexposed}} = \frac{\text{odds}{_\text{exposed}}}{\text{odds}{_\text{unexposed}}} = \frac{14/6}{323/830} = \frac{(14)(830)}{(6)(323)} = 6.00.
$$

Despite the apparently restrictive nature of the case-control sampling design, the odds ratio of interest, the odds ratio for disease given exposure, can be estimated from case-control data.

Epidemiologists rely on one additional result, called the rare disease assumption. When a disease is rare, the odds ratio for the disease given exposure is approximately equal to the relative risk of the disease given exposure. These identities are the reason case-control studies are widely used in settings in which a disease is rare: it allows for the relative risk of disease given exposure to be estimated, even if the study design is based on sampling cases and controls then measuring exposure.

In a general $2 \times 2$ table of exposure versus disease status ([Figure 8.21](#^fig-8-21)) the odds ratio for disease given exposure status is the $ad/bc$.

| Disease Status | Present | Absent | Total |
| --- | --: | --: | --: |
| Exposed | $a$ | $b$ | $a + b$ |
| Unexposed | $c$ | $d$ | $c + d$ |
| Total | $a + c$ | $b + d$ | $n$ |

**Figure 8.21:** Exposure vs Disease Status. ^fig-8-21

In the PPHN case-control data, the odds ratio for PPHN given SSRI exposure status is $(14)(830)/(6)(323) = 6.00$. Because PPHN is a rare condition, the risk of PPHN among infants exposed to an SSRI is estimated to be approximately 6 times that of the risk among unexposed infants. Infants exposed to an SSRI are 600% more likely to suffer from PPHN.

It can be shown that the $p$-value used in a test of no association (between exposure and disease) is also the $p$-value for a test of the null hypothesis that the odds ratio is 1.

## 8.6 Notes

Two-way tables are often used to summarize data from medical research studies, and entire texts have been written about methods of analysis for these tables. This chapter covers only the most basic of those methods.

Until recently, Fisher’s exact test could only be calculated for $2 \times 2$ tables with small cell counts. Research has produced faster algorithms for enumerating tables and calculating $p$-values, and the computational power of recent desktop and laptop computers now make it possible to calculate the Fisher test on nearly any $2 \times 2$ table. There are also versions of the test that can be calculated on tables with more than 2 rows and/or columns. The practical result for data analysts is that the sample size condition for the validity of the $\chi^2$ test can be made more restrictive. This chapter recommends using the $\chi^2$ test only when cell counts in a $2 \times 2$ table are greater than 10; some approaches recommend cell counts larger than 10.

For many years, introductory textbooks recommended using a modified version of the $\chi^2$ test, called the Fisher-Yates test, which adjusted the value of the statistic in small sample sizes to increase the accuracy of the $\chi^2$ sampling distribution in calculating $p$-values. The Fisher-Yates version of the test is no longer used as often because of the widespread availability of the Fisher test.

The Fisher test is not without controversy, at least in the theoretical literature. Conditioning on the row and column totals allows the calculation of a $p$-value from the hypergeometric distribution, but in principle restricts inference to the set of tables with the same row and column values. In practice, this is less serious than it may seem. For tables of moderate size, the $p$-values from the $\chi^2$ and Fisher tests are nearly identical and for tables with small counts, the Fisher test guarantees that the Type I error will be no larger than the specified value of $\alpha$. In small sample sizes, some statisticians argue that the Fisher-Yates correction is preferable to the Fisher test because of the discrete nature of the hypergeometric distribution. In small tables, for example, an observed $p$-value of 0.04 may be the largest value that is less than 0.05, such that the Type I error of the test in that situation is 0.04, not 0.05.

[Section 8.5.3](#8.5.3%20Estimates%20of%20association%20in%20case-control%20studies) does not show the derivation that the odds ratio estimated from a case-control is the same as that from a cohort study. It is long and algebraically more complex than other derivations shown in the text, but it is a direct application of Bayes’ rule, applied to each term in the fraction that defines population odds ratio.

The two labs for this chapter examine methods of inference for the success probability in binomial data then generalizes inference for binomial proportions to two-way contingency tables. Lab 2 also discusses measures of association in two-by-two tables. The datasets in the labs are similar to datasets that arise frequently in medical statistics. Lab 1 assesses the evidence for a treatment effect in a single uncontrolled trial of a new drug for melanoma and whether outcomes in stage 1 lung cancer are different among patients treated at Dana-Farber Cancer Institute compared to population based statistics. In Lab 2, students analyze a dataset from a published clinical trial examining the benefit of using a more expensive but potentially more effective drug to treat HIV-positive infants.

## 8.7 Exercises

### 8.7.1 Inference for a single proportion

#### 8.1 Vegetarian college students

Suppose that 8% of college students are vegetarians. Determine if the following statements are true or false, and explain your reasoning.

- (a) The distribution of the sample proportions of vegetarians in random samples of size 60 is approximately normal since $n \ge 30$.
- (b) The distribution of the sample proportions of vegetarian college students in random samples of size 50 is right skewed.
- (c) A random sample of 125 college students where 12% are vegetarians would be considered unusual.
- (d) A random sample of 250 college students where 12% are vegetarians would be considered unusual.
- (e) The standard error would be reduced by one-half if we increased the sample size from 125 to 250.

[Solution](09-exercise-solutions.md#Solution%208.1)

#### 8.2 Young Americans, Part I

About 77% of young adults think they can achieve the American dream. Determine if the following statements are true or false, and explain your reasoning. [^12]

- (a) The distribution of sample proportions of young Americans who think they can achieve the American dream in samples of size 20 is left skewed.
- (b) The distribution of sample proportions of young Americans who think they can achieve the American dream in random samples of size 40 is approximately normal since $n \ge 30$.
- (c) A random sample of 60 young Americans where 85% think they can achieve the American dream would be considered unusual.
- (d) A random sample of 120 young Americans where 85% think they can achieve the American dream would be considered unusual.

#### 8.3 Gender equality

The General Social Survey asked a random sample of 1,390 Americans the following question: “On the whole, do you think it should or should not be the government’s responsibility to promote equality between men and women?” 82% of the respondents said it “should be”. At a 95% confidence level, this sample has 2% margin of error. Based on this information, determine if the following statements are true or false, and explain your reasoning.[^13]

- (a) We are 95% confident that between 80% and 84% of Americans in this sample think it’s the government’s responsibility to promote equality between men and women.
- (b) We are 95% confident that between 80% and 84% of all Americans think it’s the government’s responsibility to promote equality between men and women.
- (c) If we considered many random samples of 1,390 Americans, and we calculated 95% confidence intervals for each, 95% of these intervals would include the true population proportion of Americans who think it’s the government’s responsibility to promote equality between men and women.
- (d) In order to decrease the margin of error to 1%, we would need to quadruple (multiply by 4) the sample size.
- (e) Based on this confidence interval, there is sufficient evidence to conclude that a majority of Americans think it’s the government’s responsibility to promote equality between men and women.

[Solution](09-exercise-solutions.md#Solution%208.3)

#### 8.4 Elderly drivers

The Marist Poll published a report stating that 66% of adults nationally think licensed drivers should be required to retake their road test once they reach 65 years of age. It was also reported that interviews were conducted on 1,018 American adults, and that the margin of error was 3% using a 95% confidence level. [^14]

- (a) Verify the margin of error reported by The Marist Poll.
- (b) Based on a 95% confidence interval, does the poll provide convincing evidence that *more than* 70% of the population think that licensed drivers should be required to retake their road test once they turn 65?

#### 8.5 Fireworks on July 4$^{\text{th}}$

A local news outlet reported that 56% of 600 randomly sampled Kansas residents planned to set off fireworks on July $4^{th}$. Determine the margin of error for the 56% point estimate using a 95% confidence level.[^15]

[Solution](09-exercise-solutions.md#Solution%208.5)

#### 8.6 Life rating in Greece

Greece has faced a severe economic crisis since the end of 2009. A Gallup poll surveyed 1,000 randomly sampled Greeks in 2011 and found that 25% of them said they would rate their lives poorly enough to be considered “suffering”.[^16]

- (a) Describe the population parameter of interest. What is the value of the point estimate of this parameter?
- (b) Check if the conditions required for constructing a confidence interval based on these data are met.
- (c) Construct a 95% confidence interval for the proportion of Greeks who are “suffering".
- (d) Without doing any calculations, describe what would happen to the confidence interval if we decided to use a higher confidence level.
- (e) Without doing any calculations, describe what would happen to the confidence interval if we used a larger sample.

#### 8.7 Study abroad

A survey on 1,509 high school seniors who took the SAT and who completed an optional web survey shows that 55% of high school seniors are fairly certain that they will participate in a study abroad program in college.[^17]

- (a) Is this sample a representative sample from the population of all high school seniors in the US? Explain your reasoning.
- (b) Let’s suppose the conditions for inference are met. Even if your answer to part (a) indicated that this approach would not be reliable, this analysis may still be interesting to carry out (though not report). Construct a 90% confidence interval for the proportion of high school seniors (of those who took the SAT) who are fairly certain they will participate in a study abroad program in college, and interpret this interval in context.
- (c) What does “90% confidence" mean?
- (d) Based on this interval, would it be appropriate to claim that the majority of high school seniors are fairly certain that they will participate in a study abroad program in college?

[Solution](09-exercise-solutions.md#Solution%208.7)

#### 8.8 Legalization of marijuana, Part I

The General Social Survey asked 1,578 US residents: “Do you think the use of marijuana should be made legal, or not?” 61% of the respondents said it should be made legal.[^18]

- (a) Is 61% a sample statistic or a population parameter? Explain.
- (b) Construct a 95% confidence interval for the proportion of US residents who think marijuana should be made legal, and interpret it in the context of the data.
- (c) A critic points out that this 95% confidence interval is only accurate if the statistic follows a normal distribution, or if the normal model is a good approximation. Is this true for these data? Explain.
- (d) A news piece on this survey’s findings states, “Majority of Americans think marijuana should be legalized.” Based on your confidence interval, is this news piece’s statement justified?

#### 8.9 National Health Plan, Part I

A *Kaiser Family Foundation* poll for US adults in 2019 found that 79% of Democrats, 55% of Independents, and 24% of Republicans supported a generic “National Health Plan”. There were 347 Democrats, 298 Republicans, and 617 Independents surveyed.[^19]

- (a) A political pundit on TV claims that a majority of Independents support a National Health Plan. Do these data provide strong evidence to support this type of statement?
- (b) Would you expect a confidence interval for the proportion of Independents who oppose the public option plan to include 0.5? Explain.

[Solution](09-exercise-solutions.md#Solution%208.9)

#### 8.10 Legalize Marijuana, Part II

As discussed in [Exercise 8.8](#8.8%20Legalization%20of%20marijuana,%20Part%20I), the General Social Survey reported a sample where about 61% of US residents thought marijuana should be made legal. If we wanted to limit the margin of error of a 95% confidence interval to 2%, about how many Americans would we need to survey?

#### 8.11 National Health Plan, Part II

[Exercise 8.9](#8.9%20National%20Health%20Plan,%20Part%20I) presents the results of a poll evaluating support for a generic “National Health Plan” in the US in 2019, reporting that 55% of Independents are supportive. If we wanted to estimate this number to within 1% with 90% confidence, what would be an appropriate sample size?

[Solution](09-exercise-solutions.md#Solution%208.11)

#### 8.12 Acetaminophen and liver damage

It is believed that large doses of acetaminophen (the active ingredient in over the counter pain relievers like Tylenol) may cause damage to the liver. A researcher wants to conduct a study to estimate the proportion of acetaminophen users who have liver damage. For participating in this study, he will pay each subject \$20 and provide a free medical consultation if the patient has liver damage.

- (a) If he wants to limit the margin of error of his 98% confidence interval to 2%, what is the minimum amount of money he needs to set aside to pay his subjects?
- (b) The amount you calculated in part (a) is substantially over his budget so he decides to use fewer subjects. How will this affect the width of his confidence interval?

#### 8.13 College smokers

We are interested in estimating the proportion of students at a university who smoke. Out of a random sample of 200 students from this university, 40 students smoke.

- (a) Calculate a 95% confidence interval for the proportion of students at this university who smoke, and interpret this interval in context. (Reminder: Check conditions.)
- (b) If we wanted the margin of error to be no larger than 2% at a 95% confidence level for the proportion of students who smoke, how big of a sample would we need?

[Solution](09-exercise-solutions.md#Solution%208.13)

#### 8.14 2010 Healthcare Law

On June 28, 2012 the U.S. Supreme Court upheld the much debated 2010 healthcare law, declaring it constitutional. A Gallup poll released the day after this decision indicates that 46% of 1,012 Americans agree with this decision. At a 95% confidence level, this sample has a 3% margin of error. Based on this information, determine if the following statements are true or false, and explain your reasoning.[^20]

- (a) We are 95% confident that between 43% and 49% of Americans in this sample support the decision of the U.S. Supreme Court on the 2010 healthcare law.
- (b) We are 95% confident that between 43% and 49% of Americans support the decision of the U.S. Supreme Court on the 2010 healthcare law.
- (c) If we considered many random samples of 1,012 Americans, and we calculated the sample proportions of those who support the decision of the U.S. Supreme Court, 95% of those sample proportions will be between 43% and 49%.
- (d) The margin of error at a 90% confidence level would be higher than 3%.

#### 8.15 Oral contraceptive use, Part I

In a study of 100 randomly sampled 18 year-old women in an inner city neighborhood, 15 reported that they were taking birth control pills.

- (a) Can the normal approximation to the binomial distribution be used to calculate a confidence interval for proportion of women using birth control pills in this neighborhood? Explain your answer.
- (b) Compute an approximate 95% confidence interval for the population proportion of women age 18 in this neighborhood taking birth control pills.
- (c) Does the interval from part (b) support the claim that, for the young women in this neighborhood, the percentage who use birth control is not significantly different from the national average of 5%? Justify your answer.

[Solution](09-exercise-solutions.md#Solution%208.15)

#### 8.16 Oral contraceptive use, Part II

Suppose that the study were repeated in a different inner city neighborhood and that out of 50 randomly sampled 18-year-old women, 6 reported that they were taking birth control pills. The researchers would like to assess the evidence that the proportion of 18-year-old women using birth control pills in this neighborhood is greater than the national average of 5%.

- (a) Can the normal approximation to the binomial distribution be used to conduct a hypothesis test of the null hypothesis that the proportion of women using birth control pills in this neighborhood is equal to 0.05? Explain your answer.
- (b) State the hypotheses for the analysis of interest and compute the $p$-value.
- (c) Interpret the results from part (b) in the context of the data.

### 8.7.2 Inference for the difference of two proportions

#### 8.17 Social experiment, Part I

A “social experiment" conducted by a TV program questioned what people do when they see a very obviously bruised woman getting picked on by her boyfriend. On two different occasions at the same restaurant, the same couple was depicted. In one scenario the woman was dressed “provocatively” and in the other scenario the woman was dressed “conservatively”. The table below shows how many restaurant diners were present under each scenario, and whether or not they intervened.

|  |  | *Scenario* |  |  |
| --- | --- | :-: | :-: | :-: |
|  |  | Provocative | Conservative | Total |
| *Intervene* | Yes | 5 | 15 | 20 |
|  | No | 15 | 10 | 25 |
|  | Total | 20 | 25 | 45 |

Explain why the sampling distribution of the difference between the proportions of interventions under provocative and conservative scenarios does not follow an approximately normal distribution.

[Solution](09-exercise-solutions.md#Solution%208.17)

#### 8.18 Heart transplant success

The Stanford University Heart Transplant Study was conducted to determine whether an experimental heart transplant program increased lifespan. Each patient entering the program was officially designated a heart transplant candidate, meaning that he was gravely ill and might benefit from a new heart. Patients were randomly assigned into treatment and control groups. Patients in the treatment group received a transplant, and those in the control group did not. The table below displays how many patients survived and died in each group. [^21]

|  | control | treatment |
| --: | :-: | :-: |
| alive | 4 | 24 |
| dead | 30 | 45 |

Suppose we are interested in estimating the difference in survival rate between the control and treatment groups using a confidence interval. Explain why we cannot construct such an interval using the normal approximation. What might go wrong if we constructed the confidence interval despite this problem?

#### 8.19 National Health Plan, Part III

[Exercise 8.9](#8.9%20National%20Health%20Plan,%20Part%20I) presents the results of a poll evaluating support for a generically branded “National Health Plan” in the United States. 79% of 347 Democrats and 55% of 617 Independents support a National Health Plan.

- (a) Calculate a 95% confidence interval for the difference between the proportion of Democrats and Independents who support a National Health Plan $(p_{D} - p_{I})$, and interpret it in this context. We have already checked conditions for you.
- (b) True or false: If we had picked a random Democrat and a random Independent at the time of this poll, it is more likely that the Democrat would support the National Health Plan than the Independent.

[Solution](09-exercise-solutions.md#Solution%208.19)

#### 8.20 Sleep deprivation, CA vs. OR, Part I

According to a report on sleep deprivation by the Centers for Disease Control and Prevention, the proportion of California residents who reported insufficient rest or sleep during each of the preceding 30 days is 8.0%, while this proportion is 8.8% for Oregon residents. These data are based on simple random samples of 11,545 California and 4,691 Oregon residents. Calculate a 95% confidence interval for the difference between the proportions of Californians and Oregonians who are sleep deprived and interpret it in context of the data.[^22]

#### 8.21 Remdesivir in COVID-19

Remdesivir is an antiviral drug previously tested in animal models infected with coronaviruses like SARS and MERS. As of May 2020, remdesivir has temporary approval from the FDA for use in severely ill COVID-10 patients. A randomized controlled trial conducted in China enrolled 236 patients with severe COVID-19; 158 were assigned to receive remdesivir and 78 to receive a placebo. In the remdesivir group, 103 patients showed clinical improvement; in the placebo group, 45 patients showed clinical improvement.

- (a) Conduct a formal comparison of the clinical improvement rates and summarize your findings.
- (b) Report and interpret an appropriate confidence interval.

[Solution](09-exercise-solutions.md#Solution%208.21)

#### 8.22 Sleep deprivation, CA vs. OR, Part II

[Exercise 8.20](#8.20%20Sleep%20deprivation,%20CA%20vs.%20OR,%20Part%20I) provides data on sleep deprivation rates of Californians and Oregonians. The proportion of California residents who reported insufficient rest or sleep during each of the preceding 30 days is 8.0%, while this proportion is 8.8% for Oregon residents. These data are based on simple random samples of 11,545 California and 4,691 Oregon residents.

- (a) Conduct a hypothesis test to determine if these data provide strong evidence the rate of sleep deprivation is different for the two states. (Reminder: Check conditions)
- (b) It is possible the conclusion of the test in part (a) is incorrect. If this is the case, what type of error was made?

#### 8.23 Gender and color preference

A study asked 1,924 male and 3,666 female undergraduate college students their favorite color. A 95% confidence interval for the difference between the proportions of males and females whose favorite color is black $(p_{male} - p_{female})$ was calculated to be (0.02, 0.06). Based on this information, determine if the following statements are true or false, and explain your reasoning for each statement you identify as false. [^23]

- (a) We are 95% confident that the true proportion of males whose favorite color is black is 2% lower to 6% higher than the true proportion of females whose favorite color is black.
- (b) We are 95% confident that the true proportion of males whose favorite color is black is 2% to 6% higher than the true proportion of females whose favorite color is black.
- (c) 95% of random samples will produce 95% confidence intervals that include the true difference between the population proportions of males and females whose favorite color is black.
- (d) We can conclude that there is a significant difference between the proportions of males and females whose favorite color is black and that the difference between the two sample proportions is too large to plausibly be due to chance.
- (e) The 95% confidence interval for $(p_{female} - p_{male})$ cannot be calculated with only the information given in this exercise.

[Solution](09-exercise-solutions.md#Solution%208.23)

#### 8.24 Prenatal vitamins and Autism

Researchers studying the link between prenatal vitamin use and autism surveyed the mothers of a random sample of children aged 24 - 60 months with autism and conducted another separate random sample for children with typical development. The table below shows the number of mothers in each group who did and did not use prenatal vitamins during the three months before pregnancy (periconceptional period).[^24]

|  |  | *Autism* |  |  |
| --- | --- | :-: | :-: | :-: |
|  |  | Autism | Typical development | Total |
| *Periconceptional* | No vitamin | 111 | 70 | 181 |
| *prenatal vitamin* | Vitamin | 143 | 159 | 302 |
|  | Total | 254 | 229 | 483 |

- (a) State appropriate hypotheses to test for independence of use of prenatal vitamins during the three months before pregnancy and autism.
- (b) Complete the hypothesis test and state an appropriate conclusion. (Reminder: Verify any necessary conditions for the test.)
- (c) A New York Times article reporting on this study was titled “Prenatal Vitamins May Ward Off Autism". Do you find the title of this article to be appropriate? Explain your answer. Additionally, propose an alternative title. [^25]

#### 8.25 Sleep deprived transportation workers

The National Sleep Foundation conducted a survey on the sleep habits of randomly sampled transportation workers and a control sample of non-transportation workers. The results of the survey are shown below. [^26]

|  |  | *Transportation Professionals* |  |  |  |
| --- | :-: | :-: | :-: | :-: | :-: |
|  |  |  | Truck | Train | Bus/Taxi/Limo |
|  | *Control* | Pilots | Drivers | Operators | Drivers |
| Less than 6 hours of sleep | 35 | 19 | 35 | 29 | 21 |
| 6 to 8 hours of sleep | 193 | 132 | 117 | 119 | 131 |
| More than 8 hours | 64 | 51 | 51 | 32 | 58 |
| Total | 292 | 202 | 203 | 180 | 210 |

Conduct a hypothesis test to evaluate if these data provide evidence of a difference between the proportions of truck drivers and non-transportation workers (the control group) who get less than 6 hours of sleep per day, i.e. are considered sleep deprived.

[Solution](09-exercise-solutions.md#Solution%208.25)

#### 8.26 An apple a day keeps the doctor away

A physical education teacher at a high school wanting to increase awareness on issues of nutrition and health asked her students at the beginning of the semester whether they believed the expression “an apple a day keeps the doctor away”, and 40% of the students responded yes. Throughout the semester she started each class with a brief discussion of a study highlighting positive effects of eating more fruits and vegetables. She conducted the same apple-a-day survey at the end of the semester, and this time 60% of the students responded yes. Can she used a two-proportion method from this section for this analysis? Explain your reasoning.

### 8.7.3 Inference for two or more groups

#### 8.27 True or false, Part I

Determine if the statements below are true or false. For each false statement, suggest an alternative wording to make it a true statement.

- (a) The chi-square distribution, just like the normal distribution, has two parameters, mean and standard deviation.
- (b) The chi-square distribution is always right skewed, regardless of the value of the degrees of freedom parameter.
- (c) The chi-square statistic is always positive.
- (d) As the degrees of freedom increases, the shape of the chi-square distribution becomes more skewed.

[Solution](09-exercise-solutions.md#Solution%208.27)

#### 8.28 True or false, Part II

Determine if the statements below are true or false. For each false statement, suggest an alternative wording to make it a true statement.

- (a) As the degrees of freedom increases, the mean of the chi-square distribution increases.
- (b) If you found $\chi^2 = 10$ with $df = 5$ you would fail to reject $H_0$ at the 5% significance level.
- (c) When finding the p-value of a chi-square test, we always shade the tail areas in both tails.
- (d) As the degrees of freedom increases, the variability of the chi-square distribution decreases.

#### 8.29 Quitters

Does being part of a support group affect the ability of people to quit smoking? A county health department enrolled 300 smokers in a randomized experiment. 150 participants were assigned to a group that used a nicotine patch and met weekly with a support group; the other 150 received the patch and did not meet with a support group. At the end of the study, 40 of the participants in the patch plus support group had quit smoking while only 30 smokers had quit in the other group.

- (a) Create a two-way table presenting the results of this study.
- (b) Answer each of the following questions under the null hypothesis that being part of a support group does not affect the ability of people to quit smoking, and indicate whether the expected values are higher or lower than the observed values.

  - i. How many subjects in the “patch + support" group would you expect to quit?
  - ii. How many subjects in the “patch only" group would you expect to not quit?

[Solution](09-exercise-solutions.md#Solution%208.29)

#### 8.30 Parasitic worm

Lymphatic filariasis is a disease caused by a parasitic worm. Complications of the disease can lead to extreme swelling and other complications. Here we consider results from a randomized experiment that compared three different drug treatment options to clear people of the this parasite, which people are working to eliminate entirely. The results for the second year of the study are given below:[^27]

|  | Clear at Year 2 | Not Clear at Year 2 |
| --- | :-: | :-: |
| Three drugs | 52 | 2 |
| Two drugs | 31 | 24 |
| Two drugs annually | 42 | 14 |

- (a) Set up hypotheses for evaluating whether there is any difference in the performance of the treatments, and also check conditions.
- (b) Statistical software was used to run a chi-square test, which output:

  $$
  \begin{align*}
  &X^2 = 23.7
          &&df = 2
          &&\text{p-value} = \text{7.2e-6}
  \end{align*}
  $$

  Use these results to evaluate the hypotheses from part ([8.30](#8.30%20Parasitic%20worm)), and provide a conclusion in the context of the problem.

#### 8.31 PREVEND, Part IV

In the PREVEND data, researchers measured various features of study participants, including data on statin use and highest level of education attained. A two-way table of education level and statin use is shown below.

|  | Primary | LowerSec | UpperSec | Univ | Sum |
| --: | --: | --: | --: | --: | --: |
| NonUser | 31 | 111 | 107 | 136 | 385 |
| User | 20 | 46 | 27 | 22 | 115 |
| Sum | 51 | 157 | 134 | 158 | 500 |

- (a) Set up hypotheses for evaluating whether there is an association between statin use and educational level.
- (b) Check assumptions required for an analysis of these data.
- (c) Statistical software was used to conduct a $\chi^2$ test: the test statistic is 19.054, with $p$-value 0.0027. Summarize the conclusions in context of the data, and be sure to comment on the direction of association.

[Solution](09-exercise-solutions.md#Solution%208.31)

#### 8.32 Diabetes and unemployment

A Gallup poll surveyed Americans about their employment status and whether or not they have diabetes. The survey results indicate that 1.5% of the 47,774 employed (full or part time) and 2.5% of the 5,855 unemployed 18-29 year olds have diabetes.[^28]

- (a) Create a two-way table presenting the results of this study.
- (b) State appropriate hypotheses to test for difference in proportions of diabetes between employed and unemployed Americans.
- (c) The sample difference is about 1%. If we completed the hypothesis test, we would find that the p-value is very small (about 0), meaning the difference is statistically significant. Use this result to explain the difference between statistically significant and practically significant findings.

#### 8.33 TB Treatment

Tuberculosis (TB) is an infectious disease caused by the *Mycobacterium tuberculosis* bacteria. Active TB can be cured by adhering to a treatment regimen of several drugs for 6-9 months. A major barrier to eliminating TB worldwide is failure to adhere to treatment; this is known as defaulting from treatment. A study was conducted in Thailand to identify factors associated with default from treatment. The study results indicate that out of 54 diabetic participants, 0 defaulted from treatment; out of 1,180 non-diabetic participants, 54 defaulted from treatment. Participants were recruited at health centers upon diagnosis of TB.

- (a) Create a two-way table presenting the results of this study.
- (b) State appropriate hypotheses to test for difference in proportions of treatment default between diabetics and non-diabetics.
- (c) Check assumptions. You may use a less stringent version of the success-failure condition: the expected number of successes per group should be greater than or equal to 5 (rather than 10).
- (d) Formally test whether the proportion of patients who default from treatment differs between diabetics and non-diabetics. Summarize your findings.

[Solution](09-exercise-solutions.md#Solution%208.33)

#### 8.34 Coffee and Depression

Researchers conducted a study investigating the relationship between caffeinated coffee consumption and risk of depression in women. They collected data on 50,739 women free of depression symptoms at the start of the study in the year 1996, and these women were followed through 2006. The researchers used questionnaires to collect data on caffeinated coffee consumption, asked each individual about physician- diagnosed depression, and also asked about the use of antidepressants. The table below shows the distribution of incidences of depression by amount of caffeinated coffee consumption.[^29]

|  |  | *Caffeinated coffee consumption* |  |  |  |  |  |
| --- | --- | --: | --: | --: | --: | --: | --: |
|  |  | $\le$ 1 | 2-6 | 1 | 2-3 | $\ge$ 4 |  |
|  |  | cup/week | cups/week | cup/day | cups/day | cups/day | Total |
| *Clinical* | Yes | 670 | 373 | 905 | 564 | 95 | 2,607 |
| *depression* | No | 11,545 | 6,244 | 16,329 | 11,726 | 2,288 | 48,132 |
|  | Total | 12,215 | 6,617 | 17,234 | 12,290 | 2,383 | 50,739 |

- (a) What type of test is appropriate for evaluating if there is an association between coffee intake and depression?
- (b) Write the hypotheses for the test you identified in part (a).
- (c) Calculate the overall proportion of women who do and do not suffer from depression.
- (d) Identify the expected count for the highlighted cell, and calculate the contribution of this cell to the test statistic.
- (e) The test statistic is $\chi^2=20.93$. What is the p-value?
- (f) What is the conclusion of the hypothesis test?
- (g) One of the authors of this study was quoted on the NYTimes as saying it was “too early to recommend that women load up on extra coffee" based on just this study.[^30] Do you agree with this statement? Explain your reasoning.

#### 8.35 Mosquito nets and malaria

This problem examines a hypothetical prospective study about an important problem in the developing world: the use of mosquito nets to prevent malaria in children. The nets are typically used to protect children from mosquitoes while sleeping.

Suppose that in a large region of an African country, 100 households with one child are randomized to receive free mosquito nets for the child in the household and 100 households with one child are randomized to a control group where families do not receive the nets.

You are given the following information:

- In the 100 households receiving the nets, 22 children became infected with malaria.
- In the 100 households without the nets, 30 children became infected with malaria.
- The 200 families selected to participate in the study may be regarded as a random sample from the families in the region, so the 100 families in each group may be regarded as random samples from the population.
- Malaria among children is common in this region, with a prevalence of approximately 25%.

- (a) Write down the $2 \times 2$ contingency table that corresponds to the data from the trial, labeling the table clearly and including the row and column totals.
- (b) Under the hypothesis of no association between use of a mosquito net and malaria infection, calculate the expected number of infected children among 100 families who did receive a net.
- (c) The $\chi^2$ statistic for this $2 \times 2$ table is 1.66. Use this information to conduct a test of the null hypothesis of no effect of the use of a mosquito net on malaria infection in children.
- (d) Compute and interpret the estimated relative risk of malaria infection, comparing the households without a net to those with a net.

[Solution](09-exercise-solutions.md#Solution%208.35)

#### 8.36 Health care fraud

Most errors in billing insurance providers for health care services involve honest mistakes by patients, physicians, or others involved in the health care system. However, fraud is a serious problem. The National Health Care Anti-Fraud Association estimates that approximately \$68 billion is lost to health care fraud each year. Often when fraud is suspected, an audit of randomly selected billings is conducted. The selected claims are reviewed by experts and each claim is classified as allowed or not allowed. The claims not allowed are considered to be potentially fraudulent.

In general, the distribution of claims is highly skewed such that the majority of claims filed are small claims and only a few are large claims. Since simple random sampling would likely be overwhelmed by small claims, claims chosen for auditing are sampled in a stratified way: a set number of claims are sampled from each category of claim size: small, medium, and large. Here are data from an audit that used stratified sampling from three strata based on the claim size (i.e., monetary amount of the claim).

| **Stratum** | **Sampled Claims** | **Not Allowed** |
| :-: | :-: | :-: |
| Small | 100 | 10 |
| Medium | 50 | 17 |
| Large | 20 | 4 |

- (a) Can these data be used to estimate the proportion of large claims for which fraud might be expected?
- (b) Can these data be used to estimate the proportion of possibly fraudulent claims that are large claims?
- (c) Construct a $2 \times 3$ contingency table of counts for these data and include the marginal totals, with the rows being the classification of claims and the columns being the size of the claim.
- (d) Calculate the expected number of claims that would not be allowed among the large claims, under the hypothesis of no association of between size of claim and the claim not being allowed.
- (e) Is the use of the chi-square statistic justified for these data?
- (f) A chi-square test of no association between size of claim and whether it was allowed has value 12.93. How many degrees of freedom does the chi-square statistic have and what is the $p$-value for a test of no association?
- (g) Compute the $\chi^2$ residuals. Based on the residuals, interpret the findings in the context of the data.

#### 8.37 Anxiety

Psychologists conducted an experiment to investigate the effect of anxiety on a person’s desire to be alone or in the company of others (Schacter 1959; Lehmann 1975). A group of 30 individuals were randomly assigned into two groups; one group was designated the "high anxiety" group and the other the "low anxiety" group. Those in the high-anxiety group were told that in the "upcoming experiment", they would be subjected to painful electric shocks, while those in the low-anxiety group were told that the shocks would be mild and painless[^31]. All individuals were informed that there would be a 10 minute wait before the experiment began, and that they could choose whether to wait alone or with other participants.

The following table summarizes the results:

|  | Wait Together | Wait Alone | Sum |
| --: | --: | --: | --: |
| High-Anxiety | 12 | 5 | 17 |
| Low-Anxiety | 4 | 9 | 13 |
| Sum | 16 | 14 | 30 |

- (a) Under the null hypothesis of no association, what are the expected cell counts?
- (b) Under the assumption that the marginal totals are fixed and the null hypothesis is true, what is the probability of the observed set of results?
- (c) Enumerate the tables that are more extreme than what was observed, in the same direction.
- (d) Conduct a formal test of association for the results and summarize your findings. Let $\alpha = 0.05$.

[Solution](09-exercise-solutions.md#Solution%208.37)

#### 8.38 Salt intake and CVD

Suppose we are interested in investigating the relationship between high salt intake and death from cardiovascular disease (CVD). One possible study design is to identify a group of high- and low-salt users then follow them over time to compare the relative frequency of CVD death in the two groups. In contrast, a less expensive study design is to look at death records, identify CVD deaths from non-CVD deaths, collect information about the dietary habits of the deceased, then compare salt intake between individuals who died of CVD versus those who died of other causes. This design is called a retrospective design.

Suppose a retrospective study is done in a specific county of Massachusetts; data are collected on men ages 50-54 who died over a 1-month period. Of 35 men who died from CVD, 5 had a diet with high salt intake before they died, while of the 25 men who died from other causes, 2 had a diet with high salt intake. These data are summarized in the following table.

|  | **CVD Death** | **Non-CVD Death** | **Total** |
| --- | :-: | :-: | :-: |
| **High Salt Diet** | 5 | 2 | 7 |
| **Low Salt Diet** | 30 | 23 | 53 |
| **Total** | 35 | 25 | 60 |

- (a) Under the null hypothesis of no association, what are the expected cell counts?
- (b) Of the 35 CVD deaths, 5 were in the high salt diet group and 30 were in the low salt diet group. Under the assumption that the marginal totals are fixed, enumerate all possible sets of results (i.e., the table counts) that are more extreme than what was observed, in the same direction.
- (c) Calculate the probability of observing each set of results from part (b).
- (d) Evaluate the statistical significance of the observed data with a two-sided alternative. Let $\alpha = 0.05$. Summarize your results.

### 8.7.4 Chi-square tests for the fit of a distribution

#### 8.39 Open source textbook

A professor using an open source introductory statistics book predicts that 60% of the students will purchase a hard copy of the book, 25% will print it out from the web, and 15% will read it online. At the end of the semester he asks his students to complete a survey where they indicate what format of the book they used. Of the 126 students, 71 said they bought a hard copy of the book, 30 said they printed it out from the web, and 25 said they read it online.

- (a) State the hypotheses for testing if the professor’s predictions were inaccurate.
- (b) How many students did the professor expect to buy the book, print the book, and read the book exclusively online?
- (c) This is an appropriate setting for a chi-square test. List the conditions required for a test and verify they are satisfied.
- (d) Calculate the chi-squared statistic, the degrees of freedom associated with it, and the p-value.
- (e) Based on the p-value calculated in part (d), what is the conclusion of the hypothesis test? Interpret your conclusion in this context.

[Solution](09-exercise-solutions.md#Solution%208.39)

#### 8.40 Barking Deer

Microhabitat factors associated with foraging sites of barking deer in Hainan Island, China were examined. In this region, woods make up 4.8% of the land, cultivated grass plots make up 14.7%, and deciduous forests make up 39.6%. Of the 426 sites where the deer forage, 4 were categorized as woods, 16 as cultivated grass plots, and 61 as deciduous forests. The table below summarizes these data.[^32]

| woods | cultivated grassplot | deciduous forests | other | total |
| :-: | :-: | :-: | :-: | :-: |
| 4 | 16 | 61 | 345 | 426 |

- (a) Write the hypotheses for testing if barking deer prefer to forage in certain habitats over others.
- (b) Check if the assumptions and conditions required for testing these hypotheses are reasonably met.
- (c) Do these data provide convincing evidence that barking deer prefer to forage in certain habitats over others? Conduct an analysis and summarize your findings.

### 8.7.5 Outcome-based sampling: case-control studies

#### 8.41 CVD and Diabetes

An investigator asked for the records of patients diagnosed with diabetes in his practice, then sampled 20 patients with cardiovascular disease (CVD) and 80 patients without CVD. For the sampled patients, he then recorded whether or not the age of onset of diabetes was at age 50 or younger. Of the 40 patients whose age of onset of diabetes was 50 years of age or earlier, 15 had cardiovascular disease. In the remaining 60 patients, 5 had cardiovascular disease.

- (a) Write the contingency table that summarizes the result of this study.
- (b) What is the relative odds of cardiovascular disease, comparing the older patients to those less than 50 years old at onset of diabetes?
- (c) Interpret the relative odds of cardiovascular disease and comment on whether the relative odds cohere with what you might expect.
- (d) In statistical terms, state the null hypothesis of no association between the presence of cardiovascular disease and age of onset of diabetes.
- (e) What test can be used to test the null hypothesis? Are the assumptions for the test reasonably satisfied?
- (f) The value of the chi-square test statistic for this table is 11. Identify the logical flaw in the following statement: "In this retrospective study of cardiovascular disease and diabetes, our study has demonstrated statistically significant evidence that diabetes increases the risk of cardiovascular disease."

[Solution](09-exercise-solutions.md#Solution%208.41)

#### 8.42 Blood thinners

Cardiopulmonary resuscitation (CPR) is a procedure commonly used on individuals suffering a heart attack when other emergency resources are not available. This procedure is helpful in maintaining some blood circulation, but the chest compressions involved can also cause internal injuries. Internal bleeding and other injuries complicate additional treatment efforts following arrival at a hospital. For instance, while blood thinners may be used to help release a clot that is causing a heart attack, the blood thinner would have negative repercussions on any internal injuries.

This problem uses data from a study in which patients who underwent CPR for a heart attack and were subsequently admitted to a hospital. These patients were randomly divided into a treatment group where they received a blood thinner or the control group where they did not receive the blood thinner. The outcome variable of interest was whether the patients survived for at least 24 hours.

The study results are shown in the table below:

|  | Treatment | Control | Total |
| --- | :-: | :-: | :-: |
| Survived | 14 | 11 | 25 |
| Died | 26 | 39 | 65 |
| Total | 40 | 50 | 90 |

- (a) For this table, calculate the odds ratio for survival, comparing treatment to control, and the relative risk of survival, comparing treatment to control.
- (b) What is the interpretation of each of these two statistics?
- (c) In this study, which of the two summary statistics in part (a) is the better description of the treatment effect? Why?

#### 8.43 CNS disorder

Suppose an investigator has studied the possible association between the use of a weight loss drug and a rare central nervous system (CNS) disorder. He samples from a group of volunteers with and without the disorder, and records whether they have used the weight loss drug. The data are summarized in the following table:

|  | **Drug Use** |  |
| --: | :-: | :-: |
| **CNS disorder** | **Yes** | **No** |
| **Yes** | 10 | 2000 |
| **No** | 7 | 4000 |

- (a) Can these data be used to estimate the probability of a CNS disorder for someone taking the weight loss drug?
- (b) For this study, what is an appropriate measure of association between the weight-loss drug and the presence of CNS disorder?
- (c) Calculate the measure of association specified in part (b).
- (d) Interpret the calculation from part (c).
- (e) What test of significance is the best choice for analyzing the hypothesis of no association for these data?

[Solution](09-exercise-solutions.md#Solution%208.43)

#### 8.44 Asthma risk

Asthma is a chronic lung disease characterized as hypersensitivity to a variety of stimuli, such as tobacco smoke, mold, and pollen. The prevalence of asthma has been increasing in recent decades, especially in children. Some studies suggest that children who either live in a farm environment or have pets become less likely to develop asthma later in life, due to early exposure to elevated amounts of microorganisms. A large study was conducted in Norway to investigate the association between early exposure to animals and subsequent risk for asthma.

Using data from national registers, researchers identified 11,585 children known to have asthma at age 6 years out of the 276,281 children born in Norway between January 1, 2006 and December 31, 2009. Children whose parents were registered as "animal producers and related workers" during the child’s first year of life were defined as being exposed to farm animals. Of the 958 children exposed to farm animals, 19 had an asthma diagnosis at age 6.

- (a) Do these data support previous findings that living in a farm environment is associated with lower risk of childhood asthma? Conduct a formal analysis and summarize your findings. Be sure to check any necessary assumptions.
- (b) Is the relative risk an appropriate measure of association for these data? Briefly explain your answer.
- (c) In language accessible to someone who has not taken a statistics course, explain whether these results represent evidence that exposure to farm animals reduces the risk of developing asthma. Limit your answer to no more than seven sentences.

#### 8.45 Tea consumption and carcinoma

In a study examining the association between green tea consumption and esophageal carcinoma, researchers recruited 300 patients with carcinoma and 571 without carcinoma and administered a questionnaire about tea drinking habits. Out of the 47 individuals who reported that they regularly drink green tea, 17 had carcinoma. Out of the 824 individuals who reported they never drink green tea, 283 had carcinoma.

- (a) Analyze the data to assess evidence for an association between green tea consumption and esophageal carcinoma from these data. Summarize your results.
- (b) Report and interpret an appropriate measure of association.

[Solution](09-exercise-solutions.md#Solution%208.45)

[^1]: The -mab suffix in these therapies stands for monoclonal antibody, a therapeutic agent made by identical immune cells that are all clones of a unique parent cell from a patient.
[^2]: N Engl J Med 2013;369:122-33. DOI: 10.1056/NEJMoa1302369
[^3]: The normal approximation to the binomial distribution was discussed in [Section 3.2](03-distributions-of-random-variables.md#3.2%20Binomial%20distribution) of [Chapter 3](03-distributions-of-random-variables.md).
[^4]: `2*pbinom(q = 23, size = 85, p = 0.05, lower.tail = FALSE)`
[^5]: [www.people-press.org/2012/03/26/public-remains-split-on-health-care-bill-opposed-to-mandate](http://www.openintro.org/redirect.php?go=textbook-health_care_bill_2012). Sample sizes for each polling group are approximate.
[^6]: [Miller AB. 2014. *Twenty five year follow-up for breast cancer incidence and mortality of the Canadian National Breast Screening Study: randomised screening trial*. BMJ 2014;348:g366 doi: 10.1136/bmj.g366](http://www.openintro.org/redirect.php?go=textbook-90k_mammogram_study_2014)
[^7]: Violari A, et al. N Engl J Med 2012; 366:2380-2389 DOI: 10.1056/NEJMoa1113249
[^8]: These results correspond to the number of patients cured after the first infusion of donor feces and the number of patients cured in the vancomycin-alone group.
[^9]: The US Census Bureau considers Hispanic as a classification separate from race, on the basis that Hispanic individuals can be any race. In order to facilitate the comparison with the FAMuSS data, participants identified as "Hispanic" have been merged with the "Other" category.
[^10]: N Engl J Med 2006;354:579-87.
[^11]: This result can be shown through Bayes’ rule.
[^12]: A. Vaughn. “Poll finds young adults optimistic, but not about money”. *Los Angeles Times* (2011). [(link)](http://www.openintro.org/redirect.php?go=textbook-young_americans_2011)
[^13]: National Opinion Research Center, General Social Survey, 2018. [(link)](http://www.openintro.org/redirect.php?go=textbook-gss-data)
[^14]: Marist Poll, Road Rules: Re-Testing Drivers at Age 65?, March 4, 2011 [(link)](http://www.openintro.org/redirect.php?go=textbook-drivers_at_65_2011)
[^15]: Survey USA, News Poll #19333, data collected on June 27, 2012. [(link)](http://www.openintro.org/redirect.php?go=textbook-SurveyUSA_19333)
[^16]: Gallup World, More Than One in 10 “Suffering" Worldwide, data collected throughout 2011. [(link)](http://www.openintro.org/redirect.php?go=textbook-1_in_10_suffering_2011)
[^17]: studentPOLL, College-Bound Students’ Interests in Study Abroad and Other International Learning Activities, January 2008 [(link)](http://www.openintro.org/redirect.php?go=textbook-Interests_in_Study_Abroad_2008)
[^18]: National Opinion Research Center, General Social Survey, 2018. [(link)](http://www.openintro.org/redirect.php?go=textbook-gss-data)
[^19]: Kaiser Family Foundation, The Public On Next Steps For The ACA And Proposals To Expand Coverage, data collected between Jan 9-14, 2019. [(link)](http://www.openintro.org/redirect.php?go=textbook-kff_nat_health_plan_2019)
[^20]: Gallup, Americans Issue Split Decision on Healthcare Ruling, data collected June 28, 2012. [(link)](http://www.openintro.org/redirect.php?go=textbook-healthcare_split_2012)
[^21]: B. Turnbull et al. “Survivorship of Heart Transplant Data”. *Journal of the American Statistical Association* 69 (1974), pp. 74-80. [(link)](http://www.openintro.org/redirect.php?go=textbook-heart_transplant_1974)
[^22]: CDC, Perceived Insufficient Rest or Sleep Among Adults — United States, 2008 [(link)](http://www.openintro.org/redirect.php?go=textbook-Perceived_Insufficient_Rest_or_Sleep_Among_Adults)
[^23]: L Ellis and C Ficek. “Color preferences according to gender and sexual orientation”. *Personality and Individual Differences* 31.8 (2001), pp. 1375-1379. [(link)](http://www.openintro.org/redirect.php?go=textbook-color_pref_2001)
[^24]: R. J. Schmidt et al. “Prenatal vitamins, one-carbon metabolism gene variants, and risk for autism”. *Epidemiology* 22.4 (2011), pp. 476. [(link)](http://www.openintro.org/redirect.php?go=textbook-prenatal_vitamins_autism_2011)
[^25]: R. C. Rabin. “Patterns: Prenatal Vitamins May Ward Off Autism”. *New York Times* (2011). [(link)](http://www.openintro.org/redirect.php?go=textbook-nytimes_prenatal_vitamins_autism_2011)
[^26]: National Sleep Foundation, 2012 Sleep in America Poll: Transportation Workers’ Sleep, 2012 [(link)](http://www.openintro.org/redirect.php?go=textbook-trans_workers_sleep_2012)
[^27]: Christopher King et al. “A Trial of a Triple-Drug Treatment for Lymphatic Filariasis”. *New England Journal of Medicine* 379 (2018), pp. 1801-1810. [(link)](http://www.openintro.org/redirect.php?go=textbook-King_Suamani_2018)
[^28]: Gallup Wellbeing, Employed Americans in Better Health Than the Unemployed, data collected Jan. 2, 2011 - May 21, 2012. [(link)](http://www.openintro.org/redirect.php?go=textbook-employed_americans_in_better_health_2012)
[^29]: M. Lucas et al. “Coffee, caffeine, and risk of depression among women”. *Archives of internal medicine* 171.17 (2011), pp. 1571. [(link)](http://www.openintro.org/redirect.php?go=textbook-coffee_caffeine_depression_2011)
[^30]: A. O’Connor. “Coffee Drinking Linked to Less Depression in Women”. *New York Times* (2011). [(link)](http://www.openintro.org/redirect.php?go=textbook-coffee_depression_2011)
[^31]: Individuals were not actually subjected to electric shocks of any kind
[^32]: Liwei Teng et al. “Forage and bed sites characteristics of Indian muntjac (Muntiacus muntjak) in Hainan Island, China”. *Ecological Research* 19.6 (2004), pp. 675-681.

---

[← Chapter 7: Multiple linear regression](07-multiple-linear-regression.md) · [Contents](00-contents.md) · [Exercise solutions →](09-exercise-solutions.md)
