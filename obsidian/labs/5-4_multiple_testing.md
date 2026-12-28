# Multiple Testing

[← Lab 3: Analysis of Variance (ANOVA)](5-3_anova.md) · [All labs](labs.md) · [Lab 5: A Closer Look at the P-Value →](5-5_p_values.md)

*Chapter 5: Inference for numerical data*

**Topics:** Experiment-wise error; Controlling experiment-wise error for correlated data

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

The previous lab in this chapter introduced the Bonferroni correction as a method for controlling Type I error when conducting pairwise $t$-tests following an ANOVA. This lab more formally introduces the multiple testing problem and discusses one specific approach for controlling Type I error: controlling the **experiment-wise error rate**, the probability of making at least one Type I error in a set of hypothesis tests. 

The material in this lab is an extension to Section 5.5 of *OpenIntro Biostatistics*.

### Introduction

Recall that making a Type I error, rejecting the null hypothesis when the null hypothesis is true, occurs with probability $\alpha$. The Type I error rate is controlled by rejecting the null hypothesis only when the $p$-value of a test is smaller than $\alpha$. For a single hypothesis test conducted at significance level $\alpha = 0.05$, there is a 5% chance of incorrectly rejecting the null hypothesis.

**1.** With each iteration of the following code, 100 values are randomly sampled from a standard normal distribution and a one-sample $t$-test of $H_0: \mu = 0$ is conducted, with the $p$-value stored. The array `reject` records whether the $p$-value for a test is smaller than $\alpha$. 
    
Run the simulation to obtain an empirical estimate of the Type I error rate when one hypothesis test is conducted. Confirm that the Type I error rate is approximately 5%.

> [!success]- Answer
> Out of 1,000 tests, the $p$-value was less than $\alpha$ 56 times, which represents a Type I error rate of 5.6%. This is reasonably close to 5%. The number of rejections represents Type I error because the sampled values are drawn from a distribution with $\mu = 0$; rejecting $H_0: \mu = 0$ represents a decision error.

```python
# set parameters
num_iterations = 1000
num_obs = 100
alpha = 0.05

# set the seed
rng = book_rng(2018)

# create an empty array to store p-values
p_values_A = np.empty(num_iterations)

# simulate the data and conduct the tests
for k in range(num_iterations):
    A = rng.normal(size=num_obs)
    p_values_A[k] = stats.ttest_1samp(A, popmean=0).pvalue

# view the results
reject = p_values_A <= alpha
pd.Series(reject).value_counts()
```

Output:

```text
False    944
True      56
Name: count, dtype: int64
```

When conducting more than one $t$-test, the significance level $\alpha$ used in each test controls the error rate for that test. The **experiment-wise error rate** is the chance that at least one test will incorrectly reject $H_0$ when all tested null hypotheses are true.

**2.** When two hypothesis tests are conducted at $\alpha = 0.05$, is the probability of making at least one Type I error equal to 0.05?

**a)** Modify the simulation code to estimate the experiment-wise error rate (i.e., the 'overall' Type I error rate) when two hypothesis tests are conducted; let the array `B` contain a set of 100 values randomly drawn from a standard normal distribution.

> [!success]- Answer
> The probability of making at least one Type I error is the probability that, for a specific iteration, either the $p$-value of the test conducted on `A` is less than $\alpha$ or the $p$-value of the test conducted on `B` is less than $\alpha$. The estimated experiment-wise error rate is 11%.
>
> For a more flexible version that allows any number of tests, draw a whole table of values in each iteration with `size=(num_obs, num_tests)`. `stats.ttest_1samp()` then tests every column at once.
>
> ```python
> # set parameters
> num_iterations = 1000
> num_obs = 100
> alpha = 0.05
>
> # set the seed
> rng = book_rng(2018)
>
> # create empty arrays to store p-values
> p_values_A = np.empty(num_iterations)
> p_values_B = np.empty(num_iterations)
>
> # simulate the data and conduct the tests
> for k in range(num_iterations):
>     A = rng.normal(size=num_obs)
>     B = rng.normal(size=num_obs)
>     p_values_A[k] = stats.ttest_1samp(A, popmean=0).pvalue
>     p_values_B[k] = stats.ttest_1samp(B, popmean=0).pvalue
>
> # view the results
> reject = (p_values_A <= alpha) | (p_values_B <= alpha)
> pd.Series(reject).value_counts()
> ```
>
> Output:
>
> ```text
> False    890
> True     110
> Name: count, dtype: int64
> ```

**b)** Using an algebraic approach, calculate the probability of making at least one Type I error when conducting two hypothesis tests, if the null hypotheses in both cases are true. Assume independence between the tests.

> [!success]- Answer
> Let $A$ represent the event of making a Type I error on one test, and $B$ represent the event of making a Type I error on the other test, where $P(A) = P(B) = \alpha = 0.05$. The probability of making at least one error is equal to the complement of the event that a Type I error is not made with either test. Mathematically, this is $1 - [P(A^{C}) \times P(B^{C})] = 1 - (1 - 0.05)^2 = 0.0975$.
>
> ```python
> alpha = 0.05
> num_tests = 2
> experiment_wise_error = 1 - (1 - alpha) ** num_tests
> experiment_wise_error
> ```
>
> Output:
>
> ```text
> 0.09750000000000003
> ```

**3.** Suppose that 100 independent two-sample $t$-tests are conducted. What is the probability of at least one incorrect rejection of $H_0$ at $\alpha = 0.05$, given that in all cases there is no difference between the population group means?

> [!success]- Answer
> When 100 independent $t$-tests are conducted, given that in all cases the null hypothesis of no difference is true, the experiment-wise error rate is 99.4%! Note that the calculation of experiment-wise error rate is identical between two-sample and one-sample tests: the key details are that the calculation is made under the null hypothesis for a specific value of $\alpha$, with a set number of tests.
>
> ```python
> alpha = 0.05
> num_tests = 100
> experiment_wise_error = 1 - (1 - alpha) ** num_tests
> experiment_wise_error
> ```
>
> Output:
>
> ```text
> 0.994079470779666
> ```

### Multiple testing in the Golub leukemia dataset

The Golub leukemia dataset was introduced in Chapter 1 (Lab 3). To investigate whether gene expression profiling could be a tool for classifying acute leukemia type, Golub and co-authors used DNA microarrays to measure the expression level of 7,129 genes from children known to have either acute myeloblastic leukemia (AML) or acute lymphoblastic leukemia (ALL). The goal of the experiment was to identify genes that are differentially expressed between individuals with AML versus ALL.

The analysis from Chapter 1 used a "data-driven" approach, searching for genes that appeared substantially differentially expressed relative to the distribution of differences in mean expression levels between AML and ALL patients. No claims were made regarding whether observed differences were more extreme than expected by chance alone.

In this lab, a hypothesis testing approach will be used to assess whether, for a particular gene *i*, there is significant evidence that the mean expression level among ALL patients is different from the mean expression level among AML patients. For simplicity, the analysis will be conducted on a subset of 100 genes rather than the full set of 7,129 genes.

**4.** Run the following code to load the Golub data and prepare it for analysis; the code was introduced in Chapter 1, Lab 3.

```python
# load the data
golub = load_data("golub")

# create gene_matrix, with only the gene expression columns
gene_matrix = golub.iloc[:, 6:]

# sample 100 genes
num_genes = gene_matrix.shape[1]
num_genes_subset = 100
rng = book_rng(2401)
gene_index_set = rng.choice(num_genes, size=num_genes_subset, replace=False)
gene_matrix_sample = gene_matrix.iloc[:, gene_index_set]

# create a logical variable for leukemia type
leuk_type = golub["cancer"] == "aml"
```

**a)** Produce a plot to show the association between cancer type and expression levels for the gene in the first column of `gene_matrix_sample`. Describe what you see. What do the values `True` and `False` mean?

> [!success]- Answer
> The value `True` correspondes to AML patients, while `False` corresponds to ALL patients. The boxplot shows that the gene in the first column has lower median expression in ALL patients relative to AML patients.
>
> ```python
> first_gene = gene_matrix_sample.iloc[:, 0]
> plt.boxplot([first_gene[~leuk_type], first_gene[leuk_type]], tick_labels=["ALL", "AML"])
> plt.show()
> ```
>
> ![output of the code above](images/lab-5-4-51.webp)

**b)** Conduct a $t$-test comparing expression levels between AML and ALL patients for the gene in the first column of `gene_matrix_sample`. Summarize the results.

> [!success]- Answer
> The null hypothesis is that expression level for this gene does not differ between AML and ALL patients, $H_0: \mu_{AML} = \mu_{ALL}$. The alternative is $H_A: \mu_{AML} \neq \mu_{ALL}$. Let $\alpha = 0.05$. The $p$-value is greater than $\alpha$; there is insufficient evidence to reject the null hypothesis of no difference. The observed difference between the mean expression levels are consistent with the gene being equally expressed, on average, in AML patients and ALL patients.
>
> ```python
> stats.ttest_ind(first_gene[~leuk_type], first_gene[leuk_type], equal_var=False)
> ```
>
> Output:
>
> ```text
> TtestResult(statistic=np.float64(-0.5961662600726719), pvalue=np.float64(0.5546951202790604), df=np.float64(36.9901275640667))
> ```

**5.** Run the following code to conduct 100 $t$-tests, comparing expression levels between AML and ALL patients for each of the 100 genes. The $p$-values are stored in the array `p_vals`.

```python
# set parameters
alpha = 0.05

# create an empty array to store results
p_vals = np.empty(num_genes_subset)

# conduct a t-test for each gene
for k in range(num_genes_subset):
    gene = gene_matrix_sample.iloc[:, k]
    p_vals[k] = stats.ttest_ind(gene[~leuk_type], gene[leuk_type], equal_var=False).pvalue

# create a table of results
results = pd.DataFrame({"gene": gene_matrix_sample.columns, "p_value": p_vals})

# is the p-value smaller than alpha?
reject = p_vals <= alpha

# view the results
```

> [!success]- Code
> ```python
> # set parameters
> alpha = 0.05
>
> # create an empty array to store results
> p_vals = np.empty(num_genes_subset)
>
> # conduct a t-test for each gene
> for k in range(num_genes_subset):
>     gene = gene_matrix_sample.iloc[:, k]
>     p_vals[k] = stats.ttest_ind(gene[~leuk_type], gene[leuk_type], equal_var=False).pvalue
>
> # create a table of results
> results = pd.DataFrame({"gene": gene_matrix_sample.columns, "p_value": p_vals})
>
> # is the p-value smaller than alpha?
> reject = p_vals <= alpha
>
> # view the results
> print(results.sort_values("p_value").head())
> print(pd.Series(reject).value_counts())
> ```
>
> Output:
>
> ```text
>                 gene       p_value
> 90  HG2846-HT2983_at  6.739833e-07
> 10         M11147_at  9.249158e-07
> 22         D86970_at  2.786230e-05
> 32         U47414_at  3.087315e-05
> 52         L42572_at  3.914518e-05
> False    76
> True     24
> Name: count, dtype: int64
> ```

**a)** Plot a histogram of the $p$-values. Describe what you see.

> [!success]- Answer
> Out of the 100 genes, there are over 30 with a $p$-value lower than 0.05. The rest of the $p$-values are scattered somewhat evenly between 0.05 and 1.
>
> ```python
> plt.hist(p_vals, bins=20)
> plt.show()
> ```
>
> ![output of the code above](images/lab-5-4-52.webp)

**b)** The logical array `reject` has value `True` if the $p$-value of a test is smaller than $\alpha = 0.05$. 
    
**i.** Of the 100 $t$-tests conducted, how many result in rejecting the null hypothesis at $\alpha = 0.05$? In other words, how many of the 100 genes are identified as being significantly differently expressed between AML and ALL patients?

> [!success]- Answer
> Of the 100 $t$-tests conducted, 32 resulted in rejecting the null hypothesis at $\alpha = 0.05$; 32 genes are identified as having mean expression levels that are significantly different between AML and ALL patients.

**ii.** Do you think it is reasonable to expect that for all the genes identified as significantly differently expressed between AML and ALL patients, there is actually an association between expression level and leukemia type? In other words, is it reasonable to expect that for each rejection, the null hypothesis was correctly rejected?

> [!success]- Answer
> No, it seems likely that at least some of these observed differences occurred by chance, and that the null hypothesis was incorrectly rejected for some of the tests.

**6.** One approach to controlling the experiment-wise error rate is the Bonferroni correction. Using the Bonferroni correction, how many genes out of the 100 are identified as being significantly differently expressed between AML and ALL patients?

> [!success]- Answer
> In the Bonferroni correction, each test is conducted at the $\alpha^\star = \alpha / K$ level, where $K$ is the number of comparisons. With this stricter significance level, only 7 of the 100 genes are identified as being significantly differentially expressed between AML and ALL patients.
>
> ```python
> alpha_star = alpha / num_tests
> reject_bonf = p_vals <= alpha_star
> pd.Series(reject_bonf).value_counts()
> ```
>
> Output:
>
> ```text
> False    93
> True      7
> Name: count, dtype: int64
> ```

From theory, it can be shown that the Bonferroni correction is too strict when comparisons are not independent, inflating the rate of false negatives (i.e., failing to reject when there is a difference between groups). In this setting, independence is not a realistic assumption; from a biological perspective, the expression level of each gene is unlikely to be completely independent of the expression level of another gene.

**7.** The following simulation estimates the experiment-wise error rate for 100 tests conducted on the Golub gene expression data under the null hypothesis that there is no difference between the population mean expression of AML versus ALL patients. 
    
The simulation is based on randomly sampling values from a distribution related to the normal distribution (specifically, the multivariate normal) in which the variance is described not by a single value, but a matrix of values known as a covariance matrix. This matrix can be thought of as measuring the pairwise correlation between expression levels of each of the 100 genes being tested. Further details of the multivariate normal distribution are beyond the scope of this course.

```python
# set parameters
num_patients = len(golub)
num_replicates = 1000
alpha = 0.05
theoretical_means = np.zeros(num_genes_subset)
estimated_correlation = gene_matrix_sample.cov()

# set the seed
rng = np.random.default_rng(2401)

# create an empty array to store results
min_p_vals = np.empty(num_replicates)

# simulate the data and conduct the tests
for k in range(num_replicates):
    gene_expression_matrix = rng.multivariate_normal(theoretical_means, estimated_correlation,
                                                     size=num_patients)

    # ttest_ind tests all 100 columns at once, so no inner loop is needed
    gene_p_vals = stats.ttest_ind(gene_expression_matrix[~leuk_type],
                                  gene_expression_matrix[leuk_type], equal_var=False).pvalue
    min_p_vals[k] = gene_p_vals.min()

# view the results
reject = min_p_vals <= alpha
pd.Series(reject).value_counts()
```

Output:

```text
True     910
False     90
Name: count, dtype: int64
```

**a)** Run the simulation. What does the array `gene_p_vals` contain, versus `min_p_vals`?

> [!success]- Answer
> The array `gene_p_vals` contains the $p$-values for each set of 100 tests conducted on the simulated expression data. The array `min_p_vals` contains the minimum $p$-value of the 100 $p$-values for each iteration.

**b)** Create a histogram of `min_p_vals`. Describe the section of the histogram that denotes the estimated experiment-wise error.

> [!success]- Answer
> If the smallest $p$-value out of a set of 100 tests is less than $\alpha$, this represents an instance of experiment-wise error, since experiment-wise error refers to at least one incorrect rejection of the null. The section of the histogram with values below 0.05 represent the estimated experiment-wise error.
>
> ```python
> plt.hist(min_p_vals, bins=25)
> plt.show()
> ```
>
> ![output of the code above](images/lab-5-4-53.webp)

**c)** From the simulation, what is the estimated experiment-wise error rate? Does this differ from the answer to Question 3?

> [!success]- Answer
> From the simulation, the estimated experiment-wise error rate is 91.0%. This is lower than the experiment-wise error rate calculated under independence in Question 3, which is 99.4%.

**d)** How does the estimated experiment-wise error change as $\alpha$ decreases from 0.05? Test values of 0.005 and 0.001 for $\alpha$.

> [!success]- Answer
> As $\alpha$ decreases from 0.05, the estimated experiment-wise error rate decreases. When $\alpha$ is 0.005, the experiment-wise error rate is 29.8%. When $\alpha$ is 0.001, the experiment-wise error rate is 6.2%.
>
> ```python
> alpha = 0.005
> reject = min_p_vals <= alpha
> pd.Series(reject).value_counts()
> ```
>
> Output:
>
> ```text
> False    702
> True     298
> Name: count, dtype: int64
> ```
>
> ```python
> alpha = 0.001
> reject = min_p_vals <= alpha
> pd.Series(reject).value_counts()
> ```
>
> Output:
>
> ```text
> False    938
> True      62
> Name: count, dtype: int64
> ```

**e)** Run the following code to find the value for $\alpha$ that will yield an experiment-wise error of approximately $0.05$. Compare this value to the $\alpha^\star$ value recommended by the Bonferroni correction.

> [!success]- Answer
> The value for $\alpha$ that yields an experiment-wise error of approximately 0.05 is 0.0007. This value is larger than the $\alpha^\star$ value from the Bonferroni correction.

```python
sim_based_correction = np.quantile(min_p_vals, 0.05)
sim_based_correction
```

Output:

```text
np.float64(0.0007095246357457609)
```

**f)** Why is it not advisable to use an overly strict correction for $\alpha$?

> [!success]- Answer
> Using an overly strict correction for $\alpha$ necessarily increases the Type II error rate, the rate of incorrectly failing to reject the null hypothesis.

**g)** Using the simulation-based adjustment to $\alpha$, how many genes out of the 100 are identified as being significantly differentially expressed between AML and ALL patients?

> [!success]- Answer
> Using the simulation-based adjustment, 9 genes out of the 100 are identified as being significantly differentially expressed between AML and ALL patients.
>
> ```python
> reject_sim = p_vals <= sim_based_correction
> pd.Series(reject_sim).value_counts()
> ```
>
> Output:
>
> ```text
> False    91
> True      9
> Name: count, dtype: int64
> ```

---

[← Lab 3: Analysis of Variance (ANOVA)](5-3_anova.md) · [All labs](labs.md) · [Lab 5: A Closer Look at the P-Value →](5-5_p_values.md)
