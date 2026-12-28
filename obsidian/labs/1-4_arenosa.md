# Exploratory Data Analysis: Arenosa Case Study

[← Lab 3: Exploratory Data Analysis: Golub Case Study](1-3_golub.md) · [All labs](labs.md) · [Lab notes →](2-0_lab_notes.md)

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

This lab presents the details of conducting the analysis discussed in Section 1.7.3 of *OpenIntro Biostatistics*. A reader interested in applied data analysis may benefit from working through this lab and reviewing the solutions instead of reading the section in the text. Refer to the section in the text for a brief description of RNA sequencing technology.

### Background information

*Arabidopsis arenosa* populations exist in different habitats, and exhibit a range of differences in flowering time, cold sensitivity, and perenniality. Sensitivity to cold is an important trait for perennials, plants that live longer than one year. It is common for perennials to require a period of prolonged cold in order to flower. This mechanism, known as vernalization, allows perennials to synchronize their life cycle with the seasons such that they flower only once winter is over. Plant response to low temperatures is under genetic control, and mediated by a specific set of cold-responsive genes.

In a recent study, researchers used RNA sequencing (RNA-Seq) to investigate how cold responsiveness differs in two populations of *A. arenosa*: TBG (collected from Triberg, Germany) and KA (collected from Kasparstein, Austria). (Baduel P, et al. Habitat-Associated Life History and Stress-Tolerance Variation in *Arabidopsis arenosa*. *Plant Physiology* 2016: **171**: 437-451.) TBG grows in and around railway tracks, while KA is found on shaded limestone outcrops in wooded forests. As an annual, TBG has lost the vernalization response and does not require extended cold in order to flower; in the wild, TBG plants usually die before the onset of winter. In contrast, KA is a perennial plant, in which vernalization is known to greatly accelerate the onset of flowering.

Winter conditions can be simulated by incubating plants at 4 °C for several weeks; a plant that has undergone cold treatment is considered vernalized, while plants that have not been exposed to cold treatment are non-vernalized. Expression data were collected for 1,088 genes known to be cold-responsive in TBG and KA plants that were either vernalized or non-vernalized; the expression data were obtained from three specimens from each population that were exposed to cold treatment, and three that were not. (The data have been normalized between samples to allow for comparisons between gene counts.) The data are in the `arenosa` dataset.

Each row corresponds to a gene; the first column indicates gene name, while the rest correspond to expression measured in a particular plant sample. Three individuals of each population were not exposed to cold (non-vernalized, denoted by `nv`) and three were exposed to cold (vernalized, denoted by `v`). Expression was measured in gene counts; as a result of normalization between samples, the counts are not integers. A high number of transcripts indicates a high level of gene expression. 

### Exploring the data

The first part of this lab focuses on using numerical and graphical methods to explore the overall picture of how expression levels differ by population (TBG and KA) and vernalization conditions (V and NV). For simplicity, we will work with a sample from the complete dataset.

**1.** Take a sample of 100 genes (without replacement) from the 1,088 genes in the dataset, using `book_rng(5011)`. Name the sample `arenosa_sample`.

```python
# load the data

# create arenosa_sample
rng = book_rng(5011)
arenosa_sample_rows = rng.choice(...)
arenosa_sample = ...
```

> [!success]- Code
> ```python
> # load the data
> arenosa = load_data("arenosa")
>
> # sample 100 rows
> rng = book_rng(5011)
> arenosa_sample_rows = rng.choice(len(arenosa), size=100, replace=False)
> arenosa_sample = arenosa.iloc[arenosa_sample_rows]
> ```

**2.** Print out the first five rows and first seven columns of `arenosa_sample`; briefly describe the data matrix shown. Does expression of these genes seem higher in vernalized or non-vernalized plants?

> [!success]- Answer
> The data matrix shows expression data for the first five genes in `arenosa_sample` in the six KA specimens. For these genes, expression seems higher in vernalized plants (the last three columns).
>
> ```python
> arenosa_sample.iloc[:5, :7]
> ```
>
> Output:
>
> ```text
>      gene_name   ka_nv_1   ka_nv_2   ka_nv_3    ka_v_1    ka_v_2    ka_v_3
> 578     933190  247.2635  265.8379  243.5056  532.4550  457.6512  529.3013
> 703      WRKY3  243.0867  225.6669  249.3033  414.1317  422.3503  424.2812
> 223    ATSEC1B   36.7554   38.9896   31.8876  143.8704  190.3728  204.4391
> 1069    485571  267.3119  209.1258  304.3820   36.3037   20.1720   26.6051
> 424     921070   26.7312   17.7225   37.6854  260.8492  501.7774  333.2638
> ```

**3.** The three measured individuals in a particular group represent biological replicates: individuals of the same type grown under identical conditions. Collecting data from multiple replicates captures the inherent biological variability between organisms. Thus, averaging expression levels across replicates provides an estimate of the typical expression level in the larger population. 

Using `.mean(axis=1)`, which averages across the columns of each row, calculate mean expression level across the three replicates for each type of sample: non-vernalized KA, vernalized KA, non-vernalized TBG, and vernalized TBG.

```python
ka_nv_mean_sample = arenosa_sample.iloc[:, 1:4].mean(axis=1)
ka_v_mean_sample = ...
tbg_nv_mean_sample = ...
tbg_v_mean_sample = ...
```

> [!success]- Code
> ```python
> ka_nv_mean_sample = arenosa_sample.iloc[:, 1:4].mean(axis=1)
> ka_v_mean_sample = arenosa_sample.iloc[:, 4:7].mean(axis=1)
> tbg_nv_mean_sample = arenosa_sample.iloc[:, 7:10].mean(axis=1)
> tbg_v_mean_sample = arenosa_sample.iloc[:, 10:13].mean(axis=1)
> ```

**4.** Using graphical methods, compare expression levels of cold-responsive genes between non-vernalized and vernalized KA, and between non-vernalized and vernalized TBG. How does gene expression differ between non-vernalized and vernalized plants?

> [!success]- Answer
> For both KA and TBG plants, expression of cold-responsive genes tends to be higher in vernalized plants than non-vernalized plants; vernalized plants have a higher median expression level relative to non-vernalized plants.
>
> ```python
> fig, axes = plt.subplots(1, 2, figsize=(7, 4.5))
> axes[0].boxplot([ka_nv_mean_sample, ka_v_mean_sample], tick_labels=["KA NV", "KA V"])
> axes[1].boxplot([tbg_nv_mean_sample, tbg_v_mean_sample], tick_labels=["TBG NV", "TBG V"])
> plt.show()
> ```
>
> ![output of the code above](images/lab-1-4-31.webp)

**5.** Using graphical and numerical methods, compare expression levels of cold-responsive genes between non-vernalized KA and non-vernalized TBG, and between vernalized KA and vernalized TBG. How does gene expression differ between non-vernalized KA and TBG plants? How does gene expression differ between vernalized KA and TBG plants?

> [!success]- Answer
> Expression level of cold-responsive genes in non-vernalized TBG is slightly higher than in non-vernalized KA; median expression in NV TBG is 251 versus 231 in NV KA. In contrast, vernalized KA plants show higher expression of cold-responsive genes; median expression in vernalized KA is at 404 versus 344 in vernalized TBG.
>
> ```python
> print(pd.DataFrame({
>     "KA NV": ka_nv_mean_sample.describe(),
>     "TBG NV": tbg_nv_mean_sample.describe(),
>     "KA V": ka_v_mean_sample.describe(),
>     "TBG V": tbg_v_mean_sample.describe(),
> }).round(1))
>
> fig, axes = plt.subplots(1, 2, figsize=(7, 4.5))
> axes[0].boxplot([ka_nv_mean_sample, tbg_nv_mean_sample], tick_labels=["KA NV", "TBG NV"])
> axes[1].boxplot([ka_v_mean_sample, tbg_v_mean_sample], tick_labels=["KA V", "TBG V"])
> plt.show()
> ```
>
> Output:
>
> ```text
>         KA NV  TBG NV    KA V   TBG V
> count   100.0   100.0   100.0   100.0
> mean    325.4   400.2   651.0   522.0
> std     316.0   415.1   689.2   540.9
> min       0.3     0.5     1.4     4.1
> 25%     117.7   128.2   138.0   119.6
> 50%     230.6   251.1   404.1   344.5
> 75%     414.5   523.9   988.6   708.3
> max    1642.2  2208.9  3058.0  2676.3
> ```
>
> ![output of the code above](images/lab-1-4-32.webp)

**6.** Based on the observations made in Questions 4 and 5, does vernalization appear to trigger a stronger change in gene expression in KA plants or TBG plants?

> [!success]- Answer
> Vernalization appears to trigger a stronger change in gene expression in KA plants. Non-vernalized KA plants start out at overall lower levels of expression in comparison to TBG plants, but vernalized KA plants have higher overall levels of expression than vernalized TBG plants. The difference in median expression level for KA between vernalized and non-vernalized means is $404 - 231 = 173$; for TBG, the difference is $344 - 251 = 93$.
>
> Note that the observed discrepancy in change in median expression levels (i.e., 173 for KA versus 93 for TBG) do not necessarily suggest that, on average, such a difference would be observed based on *all* KA and TBG plants. These calculations were based on data from six KA and six TBG specimens. Chapter 4 will introduce the concepts necessary for evaluating whether the observed difference is extreme enough to suggest that at a population level, there exists a difference in expression response between KA and TBG.

### Identifying outliers for responsiveness

**7.** A more quantitative way to explore the data is to use a gene-level approach. Let the ratio of expression under vernalized conditions to expression under non-vernalized conditions represent the 'responsiveness' of a gene to vernalization. 

Using the expression means defined in Question 3, calculate the responsiveness of the genes in `arenosa_sample` for TBG and for KA. Examine the responsiveness for the first three genes in the sample. Interpret the meaning of responsiveness values of 1, less than 1, and greater than 1.

```python
# calculate responsiveness
ka_resp_sample = ...
tbg_resp_sample = ...

# view responsiveness for the first three genes
```

> [!success]- Answer
> A responsiveness value of 1 occurs when the mean expression level under vernalized conditions is equal to the mean expression level under non-vernalized conditions. A value less than 1 indicates higher expression under non-vernalized conditions, such as with gene 2, in TBG plants. A value greater than 1 indicates higher expression under vernalized conditions. For example, mean expression of gene 3 is about 5 times higher in vernalized KA than non-vernalized KA.
>
> ```python
> ka_resp_sample = ka_v_mean_sample / ka_nv_mean_sample
> tbg_resp_sample = tbg_v_mean_sample / tbg_nv_mean_sample
>
> print(ka_resp_sample.head(3))
> print(tbg_resp_sample.head(3))
> ```
>
> Output:
>
> ```text
> 578    2.008186
> 703    1.755798
> 223    5.004825
> dtype: float64
> 578    1.564551
> 703    0.969445
> 223    3.021796
> dtype: float64
> ```

**8.** Create a plot to compare the responsiveness of genes in KA versus TBG for the genes in `arenosa_sample`; a transformation may be helpful. Describe what you see.

> [!success]- Answer
> A log transformation is especially helpful for clarifying features of the boxplot. On a log scale, values close to 0 are indicative of low responsiveness, while large values in either direction correspond to high responsiveness. In general, the magnitude of response to vernalization in TBG is smaller than in KA, as indicated by the higher median in KA. The spread of responsiveness in KA is larger than for TBG, as indicated by the larger IQR and range of values; this indicates that more genes in KA are differentially expressed between vernalized and non-vernalized samples. Additionally, median responsiveness in KA is higher than in TBG.
>
> ```python
> fig, axes = plt.subplots(1, 2, figsize=(9, 4.5))
> axes[0].boxplot([tbg_resp_sample.dropna(), ka_resp_sample.dropna()], tick_labels=["TBG resp", "KA resp"])
> axes[1].boxplot([np.log(tbg_resp_sample).dropna(), np.log(ka_resp_sample).dropna()],
>                 tick_labels=["log(TBG resp)", "log(KA resp)"])
> plt.show()
> ```
>
> ![output of the code above](images/lab-1-4-33.webp)

**9.** Among the 1,088 genes in the complete dataset, which seem to have unusually high or low response to cold treatment; in other words, which genes have a response that is an outlier? Conduct separate analyses for TBG and KA plants, on log-transformed responsiveness.

**a)** Report the genes that are high outliers for both KA and TBG, and the genes that are low outliers for both KA and TBG.

> [!success]- Answer
> There are 17 high outliers for both KA and TBG (see below for the list), and 3 small outliers for both KA and TBG (485694, 921327, HR3).
>
> ```python
> # mean expression for every gene, then the log responsiveness
> response = pd.DataFrame({
>     "gene_name": arenosa["gene_name"],
>     "log_tbg_resp": np.log(arenosa.iloc[:, 10:13].mean(axis=1) / arenosa.iloc[:, 7:10].mean(axis=1)),
>     "log_ka_resp": np.log(arenosa.iloc[:, 4:7].mean(axis=1) / arenosa.iloc[:, 1:4].mean(axis=1)),
> })
>
>
> def outlier_bounds(x):
>     """Return the lower and upper outlier boundaries."""
>     quart_1, quart_3 = x.quantile(0.25), x.quantile(0.75)
>     iqr = quart_3 - quart_1
>     return quart_1 - 1.5 * iqr, quart_3 + 1.5 * iqr
>
>
> tbg_lb_outlier, tbg_ub_outlier = outlier_bounds(response["log_tbg_resp"])
> ka_lb_outlier, ka_ub_outlier = outlier_bounds(response["log_ka_resp"])
>
> # large outliers: the ten most responsive genes in each species
> print(response.sort_values("log_tbg_resp", ascending=False).head(10))
> print(response.sort_values("log_ka_resp", ascending=False).head(10))
>
> # large outliers in both species
> both_large = (response["log_tbg_resp"] > tbg_ub_outlier) & (response["log_ka_resp"] > ka_ub_outlier)
> print(response[both_large])
>
> # small outliers
> print(response.sort_values("log_tbg_resp").head(10))
> print(response.sort_values("log_ka_resp").head(10))
>
> # small outliers in both species
> both_small = (response["log_tbg_resp"] < tbg_lb_outlier) & (response["log_ka_resp"] < ka_lb_outlier)
> print(response[both_small])
> ```
>
> Output:
>
> ```text
>     gene_name  log_tbg_resp  log_ka_resp
> 476    918965      2.992055     4.489346
> 849    493317      2.964572     5.209545
> 164    887585      2.805206     4.143959
> 328    949566      2.769357          inf
> 633     DEAR5      2.388951     2.655918
> 11     AtPDC1      2.367914     6.021506
> 92      ELIP2      2.359683     2.841439
> 452       LHY      2.257777     4.111147
> 19     919141      2.203274     4.919112
> 7     CYP75B1      2.195287     5.400519
>      gene_name  log_tbg_resp  log_ka_resp
> 328     949566      2.769357          inf
> 11      AtPDC1      2.367914     6.021506
> 17     AtGolS3      2.080006     5.425214
> 7      CYP75B1      2.195287     5.400519
> 21      316086      1.011233     5.380535
> 849     493317      2.964572     5.209545
> 36      RAP2.1      1.775294     5.104645
> 19      919141      2.203274     4.919112
> 1054   ATSPS4F     -0.109118     4.643274
> 476     918965      2.992055     4.489346
>     gene_name  log_tbg_resp  log_ka_resp
> 5        VIN3      2.175460     4.063880
> 7     CYP75B1      2.195287     5.400519
> 11     AtPDC1      2.367914     6.021506
> 14     485985      2.128377     3.949113
> 17    AtGolS3      2.080006     5.425214
> 19     919141      2.203274     4.919112
> 33     ATGRP9      1.791859     4.210084
> 36     RAP2.1      1.775294     5.104645
> 76       ELIP      2.045299     4.333618
> 104       ADH      1.789649     4.015278
> 164    887585      2.805206     4.143959
> 328    949566      2.769357          inf
> 452       LHY      2.257777     4.111147
> 476    918965      2.992055     4.489346
> 517    476817      1.675762     3.802519
> 637  BETA-VPE      1.888220     4.177205
> 849    493317      2.964572     5.209545
>       gene_name  log_tbg_resp  log_ka_resp
> 1017        HR3     -2.355093    -4.509520
> 769       KCS12     -2.325655    -2.625034
> 1011     921327     -2.259239    -4.263756
> 507       PME35     -2.171382    -2.081818
> 987      488795     -2.021822    -2.208951
> 960      494886     -1.953941    -2.260306
> 1051     921527     -1.796035    -1.890908
> 1062  GAMMA-TIP     -1.639803    -1.536212
> 118      AtBRN1     -1.608861    -1.665488
> 645      479015     -1.586086    -2.174357
>      gene_name  log_tbg_resp  log_ka_resp
> 1017       HR3     -2.355093    -4.509520
> 1011    921327     -2.259239    -4.263756
> 1068    318143     -0.172750    -3.882467
> 752     485694     -1.356991    -3.796224
> 763   AtGH9B13     -1.124686    -3.499033
> 757     481373     -0.729807    -3.117791
> 1059    898023     -0.107204    -2.880241
> 842       GIG1     -0.409853    -2.876511
> 887     474144     -0.957173    -2.812121
> 874       SKS1     -0.610544    -2.777947
>      gene_name  log_tbg_resp  log_ka_resp
> 752     485694     -1.356991    -3.796224
> 1011    921327     -2.259239    -4.263756
> 1017       HR3     -2.355093    -4.509520
> ```

**b)** Why might it be interesting to further investigate cold-responsive genes that are either high outliers or low outliers for both KA and TBG?

> [!success]- Answer
> These highly cold-responsive genes likely play a role in how plants cope with colder temperatures; they could be involved in regulating freezing tolerance, or controlling how plants detect cold temperatures.

---

[← Lab 3: Exploratory Data Analysis: Golub Case Study](1-3_golub.md) · [All labs](labs.md) · [Lab notes →](2-0_lab_notes.md)
