# Exploratory Data Analysis: Golub Case Study

[← Lab 2: Exploratory Data Analysis: DDS Case Study](1-2_dds.md) · [All labs](labs.md) · [Lab 4: Exploratory Data Analysis: Arenosa Case Study →](1-4_arenosa.md)

*Chapter 1: Introduction to data*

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

This lab presents the details of how to conduct the analysis discussed in Section 1.7.2 of *OpenIntro Biostatistics*. We recommend that a reader carefully review the material in the text prior to working through the lab, as the lab will focus on demonstrating techniques in Python rather than reviewing the conceptual strategy behind the analysis. 

### Background information 

The 1999 Golub leukemia study represents one of the earliest applications of microarray technology for diagnostic purposes. At the time of the Golub study, no single diagnostic test was sufficient for distinguishing between acute myeloid leukemia (AML) and acute lymphoblastic leukemia (ALL). To investigate whether gene expression profiling could be a tool for classifying acute leukemia type, Golub and co-authors used Affymetrix DNA microarrays to measure the expression level of 7,129 genes from children known to have either AML or ALL.

The goal of the study was to develop a procedure for distinguishing between AML and ALL based only on the gene expression levels of a patient. There are two major issues to be addressed:

**1.** *Which genes are the most informative for making a prediction?* If a gene is differentially expressed between individuals with AML versus ALL, then measuring the expression level of that gene may be informative for diagnosing leukemia type. For example, if a gene tends to be highly expressed in AML individuals, but only expressed at low levels in ALL individuals, it is more likely to be a reliable predictor of leukemia type than a gene that is expressed at similar levels in both AML and ALL patients.

**2.** *How can leukemia type be predicted from expression data?* Suppose that a patient's expression profile is measured for a group of genes. In an ideal scenario, all the genes measured would express AML-like expression, or ALL-like expression, making a prediction obvious. In reality, however, a patient's expression profile will not follow an idealized pattern. Some of the genes may have expression levels more typical of AML, while others may suggest ALL. It is necessary to clearly define a strategy for translating raw expression data into a prediction of leukemia type.

The datasets in this lab are loaded with `load_data()`. Phenotypic and expression data have been collected for 72 patients. The expression data from the 62 patients in `golub_train` will be used to identify informative genes for making a prediction. The prediction strategy will then be tested on the remaining 10 patients in `golub_test`. 

### Identifying informative genes

The discussion in the text begins by illustrating concepts using a simplified version of the dataset (`golub_small`) that contains only data from the 10 patients and 10 genes. Here, instead of starting with `golub_small`, we will examine a random sample of 100 genes for all patients in `golub_train`. The methods from the initial analysis can then be applied to the data from all 7,129 genes.

**1.** Run the following code to load `golub_train` and create `gene_matrix`, which contains only the expression data and not the phenotype information in the first 6 columns.

```python
# load the data
golub_train = load_data("golub.train")

# keep only the gene expression columns (drop the first six)
gene_matrix = golub_train.iloc[:, 6:]
```

The notation `6:` means "from position 6 to the end". Python counts from 0, so this leaves out the first six columns, which are positions 0 through 5. The same matrix could be created with `.iloc[:, 6:7135]`.

**2.** Draw a random sample of 100 genes from the dataset.

```python
# positions of the gene columns, counting from 0
gene_columns = np.arange(gene_matrix.shape[1])

# sample 100 of the positions
rng = book_rng(2401)
gene_index_set = rng.choice(gene_columns, size=100, replace=False)

# create a new matrix with only the sampled genes
gene_matrix_sample = gene_matrix.iloc[:, gene_index_set]
```

**a)** What are the first five values of `gene_index_set`? How were the numbers in `gene_index_set` chosen?

> [!success]- Answer
> The first five values of `gene_index_set` are 4840, 6730, 6534, 6742, 4803. The numbers in `gene_index_set` were randomly sampled from the integers between 0 and 7,128, which are the positions of the 7,129 genes.
>
> ```python
> gene_index_set[:5]
> ```
>
> Output:
>
> ```text
> array([4840, 6730, 6534, 6742, 4803])
> ```

**b)** Why is it important to sample without replacement?

> [!success]- Answer
> Sampling without replacement is necessary to ensure that a number does not get chosen more than once. Since the numbers are used to identify the column numbers of particular genes, sampling without replacement allows for 100 distinct genes to be drawn from the pool of 7,129 genes.

**c)** View `gene_matrix_sample`; what does it contain? How is `gene_matrix_sample` related to `gene_index_set`?

> [!success]- Answer
> The matrix contains gene expression data for the 100 genes corresponding to the columns specified by the numbers in `gene_index_set`, for each of the 62 patients.

**d)** What are the first five gene names of the 100 genes sampled?

> [!success]- Answer
> Each column contains expression information for a gene; the first five gene names are given at the top of the first five columns:
>
> ```python
> gene_matrix_sample.columns[:5]
> ```
>
> Output:
>
> ```text
> Index(['X95406_at', 'S82297_at', 'X82850_s_at', 'HG2239-HT2324_at', 'X92475_at'], dtype='str')
> ```

**e)** Plot a histogram showing the distribution of the expression levels of the second gene across patients. Describe the distribution.

> [!success]- Answer
> The histogram is approximately symmetric, although there is some slight skewing to the right. The values are all positive, and centered around 25,000.
>
> ```python
> plt.hist(gene_matrix_sample.iloc[:, 1])
> plt.show()
> ```
>
> ![output of the code above](images/lab-1-3-29.webp)

**3.** Create a logical variable, `leuk_type`, that has value `True` for AML and value `False` for anything that is not AML (i.e., `allT` and `allB`). In a logical variable, Python interprets `True` as `1` and `False` as `0`.

```python
# create a logical variable
leuk_type = golub_train["cancer"] == "aml"

# count the AML (True) and ALL (False) patients
print(leuk_type.value_counts())
print(leuk_type.sum())
```

Output:

```text
cancer
False    42
True     20
Name: count, dtype: int64
20
```

**a)** When creating the logical variable, why not write `"allT"` or `"allB"` instead of `"aml"`?

> [!success]- Answer
> The purpose of creating the logical variable is to separate patients based on whether they have AML or ALL. For this analysis, both types of ALL patients need to be combined in a single group. To do this, the logical variable queries whether or not a patient is in the AML category; if so, `True` is assigned. All other patients (i.e., both ALL-T and ALL-B patients) are assigned a `False`. Basing the logical variable on `allT` or `allB` would result in AML and ALL-B/ALL-T patients being grouped together.

**b)** How many patients have AML? How many have ALL?

> [!success]- Answer
> There are 42 patients with ALL and 20 patients with AML.

**4.** Summarize the data separately for AML patients and for ALL patients.

**a)** The following code calculates the mean expression level for each sampled gene across AML patients, storing it in the variable `aml_mean_expression`. Square brackets with a logical variable keep only the rows where it is `True`, and `.mean()` calculates the mean of each column. To calculate the mean across each row instead, use `.mean(axis=1)`.

```python
# calculate mean expression level for each sampled gene across AML patients
aml_mean_expression = gene_matrix_sample[leuk_type].mean()
```

> [!success]- Code
> ```python
> aml_mean_expression = gene_matrix_sample[leuk_type].mean()
> all_mean_expression = gene_matrix_sample[~leuk_type].mean()
> ```

Run the code to create `aml_mean_expression`, then create `all_mean_expression`, an array containing the mean expression levels for each gene in ALL patients.

**b)** Explain the logic behind the code to generate `aml_mean_expression` and `all_mean_expression`. In other words, what do the separate components instruct Python to do?

> [!success]- Answer
> The command for calculating `aml_mean_expression` instructs Python to calculate the mean down each column of `gene_matrix_sample`, selectively including only values from rows for which `leuk_type` is `True`; that is, only including expression values from patients with AML. To calculate the mean expression levels for ALL patients, the command skips the rows with data from AML patients.

**c)** View the contents of `aml_mean_expression`. What is the average expression level of the first sampled gene across AML patients?

```python
# shows each value with the name of its gene
aml_mean_expression
```

> [!success]- Answer
> The average expression level of the first sampled gene is -483.96.
>
> ```python
> aml_mean_expression.head(1)
> ```
>
> Output:
>
> ```text
> X95406_at   -483.961661
> dtype: float64
> ```

**5.** For each gene, compare the mean expression value among AML patients to the mean among ALL patients; calculate the differences in mean expression levels between AML and ALL patients.

```python
# calculate the differences
diff_mean_expression = aml_mean_expression - all_mean_expression
diff_mean_expression
```

> [!success]- Code
> ```python
> diff_mean_expression = aml_mean_expression - all_mean_expression
> diff_mean_expression.head(1)
> ```
>
> Output:
>
> ```text
> X95406_at    129.511665
> dtype: float64
> ```

**a)** What is the difference in mean expression level between AML and ALL for the first gene on the list; on average, is this gene more highly expressed in AML patients or ALL patients? Does it seem like this gene could be a good predictor of leukemia type? Why or why not?

> [!success]- Answer
> The difference in mean expression level between AML and ALL for the first gene on the list is 129.51; on average, the gene is more highly expressed in AML patients. It is not possible to tell whether this gene could be a good predictor, without knowing the distribution of differences. A difference of 129.51 could very well be a typical mean expression difference between the AML and ALL, or it might be extreme.

**b)** Using numerical and graphical summaries, describe the distribution of differences in mean expression levels.

> [!success]- Answer
> From the histogram, a vast majority of the observations are between -2500 and 2500; more precisely, the middle 50% of the data are between -90.44 and 129.34. However, the boxplot indicates the presence of both small and large outliers; these genes may be ones useful for differentiating between AML and ALL.
>
> ```python
> print(diff_mean_expression.describe())
>
> fig, axes = plt.subplots(1, 2, figsize=(9, 3.5))
> axes[0].hist(diff_mean_expression, bins=15)
> axes[1].boxplot(diff_mean_expression)
> plt.show()
> ```
>
> Output:
>
> ```text
> count      100.000000
> mean       183.587299
> std       1697.339700
> min      -1344.334712
> 25%        -90.440706
> 50%        -14.903357
> 75%        129.340862
> max      16235.834562
> dtype: float64
> ```
>
> ![output of the code above](images/lab-1-3-30.webp)

**6.** Identify the outliers. Run the following code to set up the definition of outliers as specified in Chapter 1 of *OpenIntro Biostatistics*:

```python
quart_3 = diff_mean_expression.quantile(0.75)
quart_1 = diff_mean_expression.quantile(0.25)
iqr = quart_3 - quart_1

lb_outlier = quart_1 - 1.5 * iqr
ub_outlier = quart_3 + 1.5 * iqr
lb_outlier, ub_outlier
```

Output:

```text
(np.float64(-420.1130583957465), np.float64(459.01321373290773))
```

The following code creates a list of the large outliers, genes with expression differences larger than `ub_outlier`:

```python
# identify the large outliers
which_large_out = diff_mean_expression > ub_outlier
large_out = diff_mean_expression[which_large_out]
print(large_out)

# order the large outliers
order_large_out = np.argsort(-large_out.to_numpy())
ordered_large_out = large_out.iloc[order_large_out]
print(ordered_large_out)
```

Output:

```text
M11147_at           16235.834562
J02923_at             558.375128
U47931_at             683.061078
HG2279-HT2375_at     2600.953141
M72885_rna1_s_at     2323.177096
D78134_at             683.145406
X55079_rna1_at        471.468306
X13839_at             479.999399
X62055_at             910.333173
U37690_at             701.064387
dtype: float64
M11147_at           16235.834562
HG2279-HT2375_at     2600.953141
M72885_rna1_s_at     2323.177096
X62055_at             910.333173
U37690_at             701.064387
D78134_at             683.145406
U47931_at             683.061078
J02923_at             558.375128
X13839_at             479.999399
X55079_rna1_at        471.468306
dtype: float64
```

**a)** What are the upper and lower outlier bounds?

> [!success]- Answer
> The upper bound is 459.01 and the lower bound is -420.11.

**b)** How many large outliers are present in the sample?

> [!success]- Answer
> There are ten large outliers present in the sample.
>
> ```python
> print(which_large_out.value_counts())
> print(len(large_out))
> ```
>
> Output:
>
> ```text
> False    90
> True     10
> Name: count, dtype: int64
> 10
> ```

**c)** How many rows and columns does `large_out` have? Explain why.

> [!success]- Answer
> `large_out` contains ten values. It is constructed from `diff_mean_expression`, keeping only the values greater than `ub_outlier`. The gene names are stored as its index, the labels shown on the left.

**d)** View `order_large_out`. What do these numbers represent?

> [!success]- Answer
> These numbers represent the row ordering if the rows were to be sorted in decreasing order, from largest to smallest. For example, the `0` that is the first number in the array indicates that the first row (position 0) contains the largest value, and should be first in an ordered list.
>
> ```python
> order_large_out
> ```
>
> Output:
>
> ```text
> array([0, 3, 4, 8, 9, 5, 2, 1, 7, 6])
> ```

**e)** Modify the code to find small outliers. How many small outliers are present in the sample?

> [!success]- Answer
> ```python
> # identify the small outliers
> which_small_out = diff_mean_expression < lb_outlier
> small_out = diff_mean_expression[which_small_out]
>
> # order the small outliers
> ordered_small_out = small_out.sort_values()
> ordered_small_out
> ```
>
> Output:
>
> ```text
> D86970_at          -1344.334712
> D14530_at          -1169.671149
> J04611_at           -972.719155
> U62531_at           -915.509894
> D10326_s_at         -778.531706
> X66945_at           -692.653151
> V00572_at           -691.016907
> HG2274-HT2370_at    -670.167858
> HG3565-HT3768_at    -556.306113
> U70735_at           -512.988538
> D63476_at           -452.881505
> HG2846-HT2983_at    -426.331049
> dtype: float64
> ```
>
> There are twelve small outliers present in the sample.
>
> ```python
> which_small_out.value_counts()
> ```
>
> Output:
>
> ```text
> False    88
> True     12
> Name: count, dtype: int64
> ```

**f)** Which gene has the largest positive difference in mean expression between AML and ALL samples? Which gene has the largest negative difference in mean expression between AML and ALL samples?

> [!success]- Answer
> These genes are indicated by the largest large outlier and the smallest small outlier:
>
> ```python
> print(ordered_large_out.head(1))
> print(ordered_small_out.head(1))
> ```
>
> Output:
>
> ```text
> M11147_at    16235.834562
> dtype: float64
> D86970_at   -1344.334712
> dtype: float64
> ```

**g)** In a research setting, it can also be useful to inspect the entire list and examine genes that are close to the outlier cutoff. Run the following code to order the entire list of expression differences in decreasing order:

```python
ordered_outliers = diff_mean_expression.sort_values(ascending=False)
ordered_outliers
```

Output:

```text
M11147_at           16235.834562
HG2279-HT2375_at     2600.953141
M72885_rna1_s_at     2323.177096
X62055_at             910.333173
U37690_at             701.064387
                        ...     
D10326_s_at          -778.531706
U62531_at            -915.509894
J04611_at            -972.719155
D14530_at           -1169.671149
D86970_at           -1344.334712
Length: 100, dtype: float64
```

Which gene just missed the cutoff to qualify as a large outlier? Which gene is closest to the cutoff for qualifying as a small outlier?

> [!success]- Answer
> The gene from the probe `U38980_at` with a difference of 457.43 just missed the cutoff to qualify as a large outlier, while `U47414_at` with a difference of -333.81 is closest to the cutoff for qualifying as a small outlier. This can be read off the ordered list of all outliers; alternatively, the commands below extract the relevant rows:
>
> ```python
> # the first gene that missed the cutoff at each end
> print(ordered_outliers.iloc[[len(large_out)]])
> print(diff_mean_expression.sort_values().iloc[[len(small_out)]])
> ```
>
> Output:
>
> ```text
> U38980_at    457.434341
> dtype: float64
> U47414_at   -333.812345
> dtype: float64
> ```

**7.** The genes previously identified as outliers are only outliers of the specific 100 genes chosen in the sample. From the complete set of data in `golub_train`, identify the five largest outliers and five smallest outliers out of all 7,129 genes. (*Hint*: this can be done with only a few modifications to the code run for the initial analysis.)

> [!success]- Answer
> ```python
> # calculate mean expression levels
> aml_mean_expression = gene_matrix[leuk_type].mean()
> all_mean_expression = gene_matrix[~leuk_type].mean()
> diff_mean_expression = aml_mean_expression - all_mean_expression
>
> # define the outlier boundaries
> quart_3 = diff_mean_expression.quantile(0.75)
> quart_1 = diff_mean_expression.quantile(0.25)
> iqr = quart_3 - quart_1
> lb_outlier = quart_1 - 1.5 * iqr
> ub_outlier = quart_3 + 1.5 * iqr
>
> # identify and order the large outliers
> large_out = diff_mean_expression[diff_mean_expression > ub_outlier]
> ordered_large_out = large_out.sort_values(ascending=False)
> print(ordered_large_out.head())
>
> # identify and order the small outliers
> small_out = diff_mean_expression[diff_mean_expression < lb_outlier]
> ordered_small_out = small_out.sort_values()
> print(ordered_small_out.head())
> ```
>
> Output:
>
> ```text
> M19507_at         19820.856187
> M27891_at         17657.046942
> M11147_at         16235.834562
> M96326_rna1_at    15914.756171
> Y00787_s_at       15845.766557
> dtype: float64
> M14483_rna1_s_at   -11293.653423
> X82240_rna1_at     -10415.905662
> X58529_at           -9629.463577
> M33680_at           -9296.219211
> U05259_rna1_at      -8383.484366
> dtype: float64
> ```
>
> The only necessary changes are to specify `gene_matrix` instead of `gene_matrix_sample` when calculating the arrays containing mean expression, and to print out the 5 largest/smallest outliers rather than single largest/smallest outlier.

### Predicting leukemia type

The figure below illustrates the main ideas behind the strategy developed by the Golub team to predict leukemia type from expression data. The vertical orange bars represent the gene expression levels of a patient for each gene, relative to the mean expression for AML patients and ALL patients from the training dataset (vertical blue bars). A gene will "vote" for either AML or ALL, depending on whether the patient's expression level is closer to $\mu_{AML}$ or $\mu_{ALL}$. In the example shown, three of the genes are considered to have ALL-like expression, versus the other two that are more AML-like. The votes are also weighted to account for how far an observation is from the midpoint between the two means (horizontal dotted blue line); i.e., the length of the dotted line shows the deviation from the midpoint. For example, the observed expression value for gene 2 is not as strong an indicator of ALL as the expression value for gene 1. The magnitude of the deviations $(v_1, v_2, \dots)$ are summed to obtain $V_{AML}$ and $V_{ALL}$, and a higher value indicates a prediction of either AML or ALL, respectively.

![](images/golubPrediction.png)

*Schematic of the prediction strategy used by the Golub team, reproduced with modifications from Fig. 1B of the original paper.*

The published analysis chose to use 50 informative genes. For simplicity, a smaller number of genes will be used in our version of the analysis. As identified in the previous section, 10 genes will be used as predictors—the 5 largest outliers and 5 smallest outliers for the difference in mean expression between AML and ALL. The expression levels for these 10 genes will be used to make predictions of leukemia type for the patients in `golub_test`.

Steps in the analysis:

- Calculate $\mu_{AML}$ and $\mu_{ALL}$ for each of the predictor genes.
- Determine the vote direction for each gene; is its expression more AML-like or ALL-like?
- Calculate $v_1, \dots, v_{10}$, the magnitude of the deviations from the midpoint between the two means.
- Calculate $V_{AML}$ and $V_{ALL}$ for each patient, and determine which leukemia type is predicted.
- Assess prediction accuracy, comparing the prediction to the actual leukemia status of each patient; recall that leukemia status is known for all study patients.

**8.** Run the following code to store the names of the 10 predictor genes identified in Question 7. Because `golub_test` and `golub_train` use the same column names, the names can be used to select these genes from either dataset.

```python
# names of the 5 largest and the 5 smallest outliers
predictors = list(ordered_large_out.index[:5]) + list(ordered_small_out.index[:5])
predictors
```

Output:

```text
['M19507_at',
 'M27891_at',
 'M11147_at',
 'M96326_rna1_at',
 'Y00787_s_at',
 'M14483_rna1_s_at',
 'X82240_rna1_at',
 'X58529_at',
 'M33680_at',
 'U05259_rna1_at']
```

**9.** Calculate $\mu_{AML}$ and $\mu_{ALL}$ for each of the predictor genes. Store the results in `predictor_means_aml` and `predictor_means_all`. What are $\mu_{AML}$ and $\mu_{ALL}$ for the first predictor gene?

```python
# create a logical variable for AML patients
leuk_type = golub_train["cancer"] == "aml"

# calculate predictor_means_aml

# calculate predictor_means_all
```

> [!success]- Answer
> For the first predictor gene, $\mu_{AML} = 20,142.84$ and $\mu_{ALL} = 321.99$.
>
> ```python
> predictor_means_aml = golub_train.loc[leuk_type, predictors].mean()
> predictor_means_all = golub_train.loc[~leuk_type, predictors].mean()
>
> print(predictor_means_aml.iloc[0], predictor_means_all.iloc[0])
> ```
>
> Output:
>
> ```text
> 20142.843260006386 321.98707330251824
> ```

**10.** Determine the vote direction for each gene. Let `0` represent a vote for AML and `1` represent a vote for ALL.

```python
# load the test data
golub_test = load_data("golub.test")
test_gene_matrix = golub_test[predictors]

# set the dimensions
num_patients, num_genes = test_gene_matrix.shape

# create an empty matrix to store the votes
votes = np.empty((num_patients, num_genes), dtype=int)

# calculate the votes: 0 for AML, 1 for ALL
for i in range(num_patients):
    for j in range(num_genes):
        dist_from_aml = abs(test_gene_matrix.iloc[i, j] - predictor_means_aml.iloc[j])
        dist_from_all = abs(test_gene_matrix.iloc[i, j] - predictor_means_all.iloc[j])

        if dist_from_aml <= dist_from_all:
            votes[i, j] = 0
        else:
            votes[i, j] = 1
```

The above code uses `for` loops and a conditional `if` statement to assign vote directions for each of the 10 predictor genes, for each patient. A more formal introduction to loops and conditional statements will be provided in the next chapter; for now, focus on understanding the logic of the code, rather than the precise syntax.

**a)** The loop stores the results in a matrix called `votes`. What are the dimensions of the matrix? Does a single row contain the votes for a single patient, or the votes for a single gene? (*Hint*: refer to the syntax used to create the empty `votes` matrix.)

> [!success]- Answer
> The syntax used to create the `votes` matrix specifies that the number of rows equals the number of patients, and the number of columns equals the number of genes. The line beforehand specifies that `num_genes` and `num_patients` are defined by the number of columns and rows in the matrix `test_gene_matrix`. Thus, the matrix has 10 rows and 10 columns. Since the number of rows corresponds to the number of patients, each row contains the information for a single patient; a single row will contain the votes for a single patient.

**b)** Inside the loop, the two variables `dist_from_aml` and `dist_from_all` store the distance between an expression value and the AML or ALL mean, respectively; the distance is calculated as the absolute value of the expression value in a specific cell minus a predictor mean (either AML or ALL). The loop extends in two directions, where `i` and `j` each range from 0 to 9, since the dimensions of the `votes` matrix are 10 (rows) by 10 (columns).

**i.** In the first step of the loop, `i = 0` and `j = 0`. Based on what you know about bracket notation, describe what is being calculated and stored in `dist_from_aml` and `dist_from_all` for these values of `i` and `j`

> [!success]- Answer
> When `i = 0` and `j = 0`, the distance between $\mu_{AML}$ and $\mu_{ALL}$ is being calculated in patient 1, for the first predictor gene. The element `test_gene_matrix.iloc[0, 0]` contains the expression level of gene 1 in patient 1; `predictor_means_aml.iloc[0]` and `predictor_means_all.iloc[0]` contain $\mu_{AML}$ and $\mu_{ALL}$ for gene 1. The two numbers calculated are stored in `dist_from_aml` and `dist_from_all`, then compared to decide the vote.

**ii.** What is being calculated and stored when `i = 1` and `j = 0`?

> [!success]- Answer
> When `i = 1` and `j = 0`, the distance between $\mu_{AML}$ and $\mu_{ALL}$ is being calculated in patient 2, for the first predictor gene. The element `test_gene_matrix.iloc[1, 0]` contains the expression level of gene 1 in patient 2. The values in `predictor_means_aml.iloc[0]` and `predictor_means_all.iloc[0]` remain the same, containing $\mu_{AML}$ and $\mu_{ALL}$ for gene 1.

**iii.** What is being calculated and stored when `i = 0` and `j = 1`?

> [!success]- Answer
> When `i = 0` and `j = 1`, the distance between $\mu_{AML}$ and $\mu_{ALL}$ is being calculated in patient 1, for the second predictor gene. The element `test_gene_matrix.iloc[0, 1]` contains the expression level of gene 2 in patient 1. The values in `predictor_means_aml.iloc[1]` and `predictor_means_all.iloc[1]` contain $\mu_{AML}$ and $\mu_{ALL}$ for gene 2.
>
> Note: One intuitive way to think through how the loop works is that it goes through all 10 genes for one patient (`j` from 0 to 9), then moves on to the next patient (the next value of `i`). The values in `dist_from_aml` and `dist_from_all` are re-calculated at every step.

**iv.** Based on the previous answers, why does it make sense for the loop to calculate distance based on `predictor_means_aml.iloc[j]` and `predictor_means_all.iloc[j]` instead of `predictor_means_aml.iloc[i]` and `predictor_means_all.iloc[i]`?

> [!success]- Answer
> In the distance calculation, the value of the predictor mean does not change with values of `i`; it remains constant for different values of `i` and only changes with values of `j`. This makes sense conceptually because there is a single $\mu_{AML}$ value (and a single $\mu_{ALL}$ value) for each gene, and the loop should subtract that single $\mu$ value from the expression level at that gene for each patient in order to calculate distance.

**c)** View the first row of the matrix `votes`. For which predictor genes does this patient have AML-like expression, and for which does this patient have ALL-like expression?

> [!success]- Answer
> The patient has AML-like expression for predictor genes 2, 3, 6, 7, 9, and 10; AML votes are denoted with a `0`. The patient has ALL-like expression for predictor genes 1, 4, 5, and 8; ALL votes are denoted with a `1`. The names of the genes can be determined by looking at the column names of  `test_gene_matrix`.
>
> ```python
> patient_1_votes = votes[0]
> print(patient_1_votes)
>
> print("AML votes:", list(test_gene_matrix.columns[patient_1_votes == 0]))
> print("ALL votes:", list(test_gene_matrix.columns[patient_1_votes == 1]))
> ```
>
> Output:
>
> ```text
> [1 0 0 1 1 0 0 1 0 0]
> AML votes: ['M27891_at', 'M11147_at', 'M14483_rna1_s_at', 'X82240_rna1_at', 'M33680_at', 'U05259_rna1_at']
> ALL votes: ['M19507_at', 'M96326_rna1_at', 'Y00787_s_at', 'X58529_at']
> ```

**11.** Calculate $v_1, \dots, v_{10}$, the magnitude of the deviations from the midpoint between the two means. The following code stores the magnitudes of the deviations in a matrix named `deviation_magnitude`.

```python
# create an empty matrix to store the magnitudes
deviation_magnitude = np.empty((num_patients, num_genes))

# calculate the magnitudes
for i in range(num_patients):
    for j in range(num_genes):
        midpoint = (predictor_means_aml.iloc[j] - predictor_means_all.iloc[j]) / 2
        deviation_magnitude[i, j] = abs(test_gene_matrix.iloc[i, j] - midpoint)

deviation_magnitude = pd.DataFrame(deviation_magnitude, columns=test_gene_matrix.columns)
```

**a)** View `deviation_magnitude`. What is the deviation from the midpoint at the M19507_at probe for patient 1? For which patient is the deviation at this gene probe the largest?

> [!success]- Answer
> The deviation from the midpoint at the M19507_at probe for patient 1 is 5,429.31. The largest deviation at this gene occurs with patient number 3, with deviation 11,383.1.
>
> ```python
> deviations = deviation_magnitude["M19507_at"]
> print(deviations.iloc[0])
> print("patient number:", deviations.idxmax() + 1)  # positions start at 0
> print(deviations.max())
> ```
>
> Output:
>
> ```text
> 5429.313487086836
> patient number: 3
> 11383.104630349018
> ```

**b)** For patient 1, which values should be summed to calculate $V_{AML}$? (*Hint*: Refer to Question 10, part c.)

> [!success]- Answer
> The values to calculate $V_{AML}$ are the magnitudes corresponding to genes that voted for AML. For patient 1, these values correspond to the predictor genes 2, 3, 6, 7, 9, and 10.

**12.** Calculate $V_{AML}$ and $V_{ALL}$ for each patient, and determine which leukemia type is predicted.

```python
# create empty arrays to store the results
V_aml = np.empty(num_patients)
V_all = np.empty(num_patients)

# add up the magnitudes for each type of vote
for i in range(num_patients):
    magnitudes = deviation_magnitude.iloc[i].to_numpy()
    V_aml[i] = magnitudes[votes[i] == 0].sum()
    V_all[i] = magnitudes[votes[i] == 1].sum()

# make the predictions
predicted_leuk_type = []
for i in range(num_patients):
    if V_aml[i] > V_all[i]:
        predicted_leuk_type.append("aml")
    elif V_aml[i] < V_all[i]:
        predicted_leuk_type.append("all")
    else:
        predicted_leuk_type.append("tie")

predicted_leuk_type
```

Output:

```text
['aml', 'aml', 'aml', 'all', 'aml', 'all', 'all', 'all', 'all', 'all']
```

**a)** Briefly describe how the `for` loop to create `V_aml` and `V_all` works.

> [!success]- Answer
> The loop to create `V_aml` and `V_all` sums the deviation magnitudes, including magnitudes based on the values in the `votes` matrix, to return a value of $V_{AML}$ and $V_{ALL}$ for each patient. For example, when `i = 0`, $V_{AML}$ for patient 1 is calculated by summing the numbers in the first row of the deviation magnitude for specific columns—only the columns for which there is a `0` in the first row of the `votes` matrix.

**b)** Briefly describe how the `for` loop and `if` statements to create `predicted_leuk_type` work.

> [!success]- Answer
> The loop and conditional statements to create `predicted_leuk_type` compares $V_{AML}$ and $V_{ALL}$ for each patient, and returns a specific result based on the comparison. If $V_{AML}$ is greater than $V_{ALL}$, the prediction is AML. If $V_{AML}$ is less than $V_{ALL}$, the prediction is ALL. If the two values $V_{AML}$ and $V_{ALL}$ are equal, then the result is a tie.

**c)** What are the predicted leukemia types for the 10 patients in `golub_test`?

> [!success]- Answer
> The first three patients and the fifth patient are predicted to have AML; other patients are predicted to have ALL.

**13.** Assess the prediction accuracy, comparing the prediction to the actual leukemia status of each patient in `golub_test`. How well do the predictions match patient leukemia status?

> [!success]- Answer
> The prediction matches actual patient leukemia status for nine out of ten patients.

```python
comparison = pd.DataFrame({"actual": golub_test["cancer"], "predicted": predicted_leuk_type})
print(comparison)

comparison_results = comparison["actual"].astype(str) == comparison["predicted"]
comparison_results.value_counts()
```

Output:

```text
   actual predicted
62    aml       aml
38    aml       aml
57    aml       aml
32    aml       all
30    aml       aml
8    allB       all
18   allB       all
71   allB       all
19   allB       all
20   allB       all
False    6
True     4
Name: count, dtype: int64
```

---

[← Lab 2: Exploratory Data Analysis: DDS Case Study](1-2_dds.md) · [All labs](labs.md) · [Lab 4: Exploratory Data Analysis: Arenosa Case Study →](1-4_arenosa.md)
