# Exploratory Data Analysis: DDS Case Study

[← Lab 1: Introduction to Data](1-1_intro_to_data.md) · [All labs](labs.md) · [Lab 3: Exploratory Data Analysis: Golub Case Study →](1-3_golub.md)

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

This lab presents the details of how to conduct the analysis discussed in Section 1.7.1 of *OpenIntro Biostatistics*. A reader interested in applied data analysis may benefit from working through this lab and reviewing the solutions instead of reading the section in the text.

### Background information 

In the United States, individuals with developmental disabilities typically receive services and support from state governments. The State of California allocates funds to developmentally-disabled residents through the California Department of Developmental Services (DDS); individuals receiving DDS funds are referred to as 'consumers'. The dataset `dds_discr` represents a sample of 1,000 DDS consumers (out of a total population of approximately 250,000), and includes information about age, gender, ethnicity, and the amount of financial support per consumer provided by the DDS.

A team of researchers examined the mean annual expenditure on consumers by ethnicity, and found that the mean annual expenditures on Hispanic consumers was approximately one-third of the mean expenditures on White non-Hispanic consumers. As a result, an allegation of ethnic discrimination was brought against the California DDS.

Does this finding represent sufficient evidence of ethnic discrimination, or might there be more to the story? This lab provides a walkthrough to conducting an exploratory analysis that not only investigates the relationship between two variables of interest, but also considers whether other variables might be influencing that relationship.

### Distributions of single variables

To begin understanding a dataset and developing a sense of context, start by examining the distributions of single variables.

**1.** Load the `dds_discr` dataset. Its variables are `id`, `age_cohort`, `age`, `gender`, `expenditures`, and `ethnicity`. Produce a table of the first five rows in the data matrix.

```python
# load the dataset
dds_discr = load_data("dds.discr")

# produce a table of the first five rows
```

> [!success]- Code
> ```python
> dds_discr = load_data("dds.discr")
> dds_discr.head()
> ```
>
> Output:
>
> ```text
>       id age_cohort  age  gender  expenditures           ethnicity
> 0  10210      13-17   17  Female          2113  White not Hispanic
> 1  10409      22-50   37    Male         41924  White not Hispanic
> 2  10486        0-5    3    Male          1454            Hispanic
> 3  10538      18-21   19  Female          6400            Hispanic
> 4  10568      13-17   13    Male          4412  White not Hispanic
> ```

**2.** Using appropriate numerical and graphical summaries, examine the distributions of each of the variables in the dataset and answer the following questions.

**a)** Describe the distribution of annual expenditures. For most consumers, is the amount of financial support provided by the DDS relatively high or low?

> [!success]- Answer
> The distribution of annual expenditures exhibits right skew, indicating that for a majority of consumers, expenditures are relatively low; most are within the \$0 - \$5,000 range. There are some consumers for which expenditures are much higher, such as within the \$60,000 - \$80,000 range. The quartiles for `expenditures` are \$2,899, \$7,026, and \$37,710.
>
> ```python
> fig, axes = plt.subplots(1, 2, figsize=(8, 3.5))
> axes[0].hist(dds_discr["expenditures"], bins=16)
> axes[1].boxplot(dds_discr["expenditures"])
> plt.show()
>
> dds_discr["expenditures"].describe()
> ```
>
> ![output of the code above](images/lab-1-2-20.webp)
>
> Output:
>
> ```text
> count     1000.000000
> mean     18065.786000
> std      19542.830884
> min        222.000000
> 25%       2898.750000
> 50%       7026.000000
> 75%      37712.750000
> max      75098.000000
> Name: expenditures, dtype: float64
> ```

**b)** The variable `age` directly records a consumer's age; in the `age_cohort` variable, consumers are assigned to one of six age cohorts. Describe the distribution of age in this sample of consumers. Do consumers tend to be older or younger?
    
The cohorts are indicative of particular life phases. In the first three cohorts, consumers are still living with their parents as they move through preschool age, elementary/middle school age, and high school age. In the 18-21 cohort, consumers are transitioning from their parents' homes to living on their own or in supportive group homes. From ages 22-50, individuals are mostly no longer living with their parents but may still receive some support from family. In the 51+ cohort, consumers often have no living parents and typically require the most amount of support.

> [!success]- Answer
> As indicated in the histogram, there is right-skewing; most consumers are younger than 30 years old. The median age is 18 years. There are approximately 200 individuals in each of the middle four cohorts, and about 100 individuals in the other two cohorts.
>
> ```python
> fig, axes = plt.subplots(1, 2, figsize=(9, 3.5))
> axes[0].hist(dds_discr["age"], bins=20)
> dds_discr["age_cohort"].value_counts(sort=False).plot.bar(ax=axes[1], rot=0)
> plt.show()
>
> print(dds_discr["age"].describe())
> print(dds_discr["age_cohort"].value_counts(sort=False))
> ```
>
> ![output of the code above](images/lab-1-2-21.webp)
>
> Output:
>
> ```text
> count    1000.000000
> mean       22.800000
> std        18.462038
> min         0.000000
> 25%        12.000000
> 50%        18.000000
> 75%        26.000000
> max        95.000000
> Name: age, dtype: float64
> age_cohort
> 0-5       82
> 6-12     175
> 13-17    212
> 18-21    199
> 22-50    226
> 51+      106
> Name: count, dtype: int64
> ```

**c)** Is there an equal representation of ethnic groups in this sample of consumers?

> [!success]- Answer
> There are eight ethnic groups represented in the data, however there is not equal representation. The two largest groups, Hispanics and White non-Hispanics, together represent about 80% of the consumers.
>
> ```python
> counts = dds_discr["ethnicity"].value_counts(sort=False)
> counts.plot.barh()
> plt.show()
>
> print(counts)
> print(dds_discr["ethnicity"].value_counts(sort=False, normalize=True))
> ```
>
> ![output of the code above](images/lab-1-2-22.webp)
>
> Output:
>
> ```text
> ethnicity
> American Indian         4
> Asian                 129
> Black                  59
> Hispanic              376
> Multi Race             26
> Native Hawaiian         3
> Other                   2
> White not Hispanic    401
> Name: count, dtype: int64
> ethnicity
> American Indian       0.004
> Asian                 0.129
> Black                 0.059
> Hispanic              0.376
> Multi Race            0.026
> Native Hawaiian       0.003
> Other                 0.002
> White not Hispanic    0.401
> Name: proportion, dtype: float64
> ```

**d)** Does gender appear to be balanced in this sample of consumers?

> [!success]- Answer
> Yes, approximately half the individuals are female and half are male.
>
> ```python
> dds_discr["gender"].value_counts().plot.bar(rot=0)
> plt.show()
>
> dds_discr["gender"].value_counts()
> ```
>
> ![output of the code above](images/lab-1-2-23.webp)
>
> Output:
>
> ```text
> gender
> Female    503
> Male      497
> Name: count, dtype: int64
> ```

### Relationships between two variables

After examining variables individually, explore how variables are related to each other. It is often useful to start by investigating the relationships between two variables, particularly between the primary response variable of interest and the exploratory variables. For this case study, the response variable is `expenditures`, the amount of funds the California DDS allocates annually to each consumer.

**3.** How do annual expenditures vary by age? Is there a large amount of variation in expenditures between age cohorts? Use the `age_cohort` variable.

```python
# graphical summaries

# numerical summaries
print(dds_discr.loc[dds_discr["age_cohort"] == "0-5", "expenditures"].describe())
```

> [!success]- Answer
> There is a clear upward trend in expenditures as age increases; older individuals tend to receive more DDS funds. For the first three age cohorts, average expenditures ranges between \$1,400 to \$10,000. Average expenditures in the oldest two cohorts, respectively, are about \$40,000 and \$53,500. Some of the observed variation in `expenditures` can be attributed to the fact that the dataset includes a wide range of ages. If the data included only individuals from one age cohort, such as the 18-21 year cohort, the distribution would be less variable, and range between \$3,000 and \$20,000 rather than \$0 and \$75,000.
>
> The upward trend reflects the underlying context of the data. The purpose of providing funds to developmentally disabled individuals is to help them maintain a quality of life similar to those without disabilities; as individuals age, it is expected that their financial needs will increase.
>
> ```python
> dds_discr.boxplot(column="expenditures", by="age_cohort", figsize=(8, 4), grid=False)
> plt.suptitle("")
> plt.show()
>
> dds_discr.groupby("age_cohort", observed=True)["expenditures"].describe().round(0)
> ```
>
> ![output of the code above](images/lab-1-2-24.webp)
>
> Output:
>
> ```text
>             count     mean     std      min      25%      50%      75%      max
> age_cohort
> 0-5          82.0   1415.0   613.0    222.0   1034.0   1380.0   1739.0   2750.0
> 6-12        175.0   2227.0   831.0    620.0   1602.0   2191.0   2846.0   4163.0
> 13-17       212.0   3923.0  1013.0    386.0   3306.0   3952.0   4666.0   6798.0
> 18-21       199.0   9889.0  2941.0   3153.0   7588.0   9979.0  11806.0  18435.0
> 22-50       226.0  40209.0  6287.0  25348.0  36447.0  40456.0  44721.0  56716.0
> 51+         106.0  53522.0  6284.0  33110.0  49515.0  53509.0  57746.0  75098.0
> ```

**4.** Do annual expenditures seem to vary by gender?

> [!success]- Answer
> No, the distribution of expenditures within males and females is very similar; both are right skewed, with approximately equal median and interquartile range.
>
> ```python
> dds_discr.boxplot(column="expenditures", by="gender", grid=False)
> plt.suptitle("")
> plt.show()
>
> dds_discr.groupby("gender", observed=True)["expenditures"].describe().round(0)
> ```
>
> ![output of the code above](images/lab-1-2-25.webp)
>
> Output:
>
> ```text
>         count     mean      std    min     25%     50%      75%      max
> gender
> Female  503.0  18130.0  20020.0  222.0  2872.0  6400.0  39488.0  75098.0
> Male    497.0  18001.0  19068.0  386.0  2954.0  7219.0  37201.0  68890.0
> ```

**5.** How does the distribution of expenditures vary by ethnic group? Does there seem to be a difference in the amount of funding that a person receives, on average, between different ethnicities?

> [!success]- Answer
> The distribution of `expenditures` is quite different between ethnic groups. For example, there is very little variation in `expenditures` within the Multi Race, Native Hawaiian, and Other groups; in other groups, such as the White not Hispanic group, there is a greater range in `expenditures`. Additionally, there seems to be a difference in the amount of funding that a person receives, on average, between different ethnicities. The median amount of annual support received for individuals in the American Indian and Native Hawaiian groups is about \$40,000, versus medians of approximately \$10,000 for Asian and Black consumers.
>
> Rather than using `.describe()` separately for each ethnicity, `.groupby()` allows for a convenient shortcut. It is explained in the lab notes.
>
> ```python
> dds_discr.boxplot(column="expenditures", by="ethnicity", figsize=(8, 4), grid=False, rot=30)
> plt.suptitle("")
> plt.show()
>
> dds_discr.groupby("ethnicity", observed=True)["expenditures"].describe().round(0)
> ```
>
> ![output of the code above](images/lab-1-2-26.webp)
>
> Output:
>
> ```text
>                     count     mean      std      min      25%      50%      75%      max
> ethnicity
> American Indian       4.0  36438.0  25694.0   3726.0  22085.0  41818.0  56170.0  58392.0
> Asian               129.0  18392.0  19209.0    374.0   3382.0   9369.0  34274.0  75098.0
> Black                59.0  20885.0  20549.0    240.0   3870.0   8687.0  41857.0  60808.0
> Hispanic            376.0  11066.0  15630.0    222.0   2331.0   3952.0  10292.0  65581.0
> Multi Race           26.0   4457.0   7332.0    669.0   1690.0   2622.0   3750.0  38619.0
> Native Hawaiian       3.0  42782.0   6576.0  37479.0  39103.0  40727.0  45434.0  50141.0
> Other                 2.0   3316.0   1836.0   2018.0   2667.0   3316.0   3966.0   4615.0
> White not Hispanic  401.0  24698.0  20604.0    340.0   3977.0  15718.0  43134.0  68890.0
> ```

### A closer look 

As shown in Question 2c), two of the ethnic groups, Hispanic and White non-Hispanic, comprise the majority of the data; some ethnic groups represent less than 10% of the observations. For ethnic groups with relatively small sample sizes, it is possible that the observed samples are not representative of the larger populations. The rest of this analysis will focus on comparing how `expenditures` varies between the two largest ethnic groups.

**6.** Compare the distribution of `expenditures` between Hispanic and White non-Hispanic consumers, graphically and numerically. Do Hispanic consumers, on average, seem to receive less financial support from the California DDS than a White non-Hispanic consumer?

```python
# graphical summaries
hispanic = dds_discr.loc[dds_discr["ethnicity"] == "Hispanic", "expenditures"]
white_not_hispanic = dds_discr.loc[dds_discr["ethnicity"] == "White not Hispanic", "expenditures"]
plt.boxplot([hispanic, white_not_hispanic], tick_labels=["Hispanic", "White not Hispanic"])
plt.show()

# numerical summaries
```

> [!success]- Answer
> Based on the boxplot, most Hispanic consumers receive between approximately \$0 to \$20,000 from the California DDS; individuals receiving amounts higher than this are upper outliers. However, for White non-Hispanic consumers, median `expenditures` is at \$15,718, and the middle 50% of consumers receive between about \$4,000 and \$43,000. The mean expenditures for Hispanic consumers is \$11,066, while the mean expenditures for White non-Hispanic consumers is over twice as high at \$24,698. On average, a Hispanic consumer receives less financial support from the California DDS than a White non-Hispanic consumer.
>
> ```python
> hispanic = dds_discr.loc[dds_discr["ethnicity"] == "Hispanic", "expenditures"]
> white_not_hispanic = dds_discr.loc[dds_discr["ethnicity"] == "White not Hispanic", "expenditures"]
>
> plt.boxplot([hispanic, white_not_hispanic], tick_labels=["Hispanic", "White not Hispanic"])
> plt.show()
>
> print(hispanic.describe())
> print(white_not_hispanic.describe())
> print("IQR, Hispanic:", hispanic.quantile(0.75) - hispanic.quantile(0.25))
> print("IQR, White not Hispanic:", white_not_hispanic.quantile(0.75) - white_not_hispanic.quantile(0.25))
> ```
>
> ![output of the code above](images/lab-1-2-27.webp)
>
> Output:
>
> ```text
> count      376.000000
> mean     11065.569149
> std      15629.847050
> min        222.000000
> 25%       2331.250000
> 50%       3952.000000
> 75%      10292.500000
> max      65581.000000
> Name: expenditures, dtype: float64
> count      401.000000
> mean     24697.548628
> std      20604.376323
> min        340.000000
> 25%       3977.000000
> 50%      15718.000000
> 75%      43134.000000
> max      68890.000000
> Name: expenditures, dtype: float64
> IQR, Hispanic: 7961.25
> IQR, White not Hispanic: 39157.0
> ```

**7.** Recall that expenditures is strongly associated with age—older individuals tend to receive more financial support. Is there also an association between age and ethnicity, for these two ethnic groups? Examine the distribution of age within each group and describe your findings.

When using data to investigate a question, it is important to explore not only how explanatory variables are related to the response variable(s), but also how explanatory variables influence each other.

> [!success]- Answer
> Hispanics tend to be younger, with most Hispanic consumers falling into the 6-12, 13-17, and 18-21 age cohorts. In contrast, White non-Hispanics tend to be older; most consumers in this ethnic group are in the 22-50 age cohort, and relatively more White non-Hispanic consumers are in the 51+ age cohort as compared to Hispanics.
>
> ```python
> two_groups = dds_discr[dds_discr["ethnicity"].isin(["Hispanic", "White not Hispanic"])].copy()
> two_groups["ethnicity"] = two_groups["ethnicity"].cat.remove_unused_categories()
>
> # counts, then proportions within each ethnicity
> cohort_counts = pd.crosstab(two_groups["age_cohort"], two_groups["ethnicity"])
> cohort_props = pd.crosstab(two_groups["age_cohort"], two_groups["ethnicity"], normalize="columns")
>
> cohort_counts.plot.bar(subplots=True, layout=(1, 2), figsize=(9, 3.5), legend=False, rot=0)
> plt.show()
>
> print(cohort_counts)
> print(cohort_props)
> ```
>
> ![output of the code above](images/lab-1-2-28.webp)
>
> Output:
>
> ```text
> ethnicity   Hispanic  White not Hispanic
> age_cohort
> 0-5               44                  20
> 6-12              91                  46
> 13-17            103                  67
> 18-21             78                  69
> 22-50             43                 133
> 51+               17                  66
> ethnicity   Hispanic  White not Hispanic
> age_cohort
> 0-5         0.117021            0.049875
> 6-12        0.242021            0.114713
> 13-17       0.273936            0.167082
> 18-21       0.207447            0.172070
> 22-50       0.114362            0.331671
> 51+         0.045213            0.164589
> ```

Recall that a confounding variable is a variable that is associated with the response variable and the exploratory variable under consideration; confounding was initially introduced in the context of sunscreen use and the incidence of skin cancer, where sun exposure is a confounder. In this setting, age is a confounder for the relationship between `expenditures` and `ethnicity`. Just as it would be incorrect to claim that sunscreen causes skin cancer, it is essential here to recognize that there is more to the story than the apparent association between `expenditures` and `ethnicity`.

![](images/ddsConfounding.png)

**8.** For a closer look at the relationship between age, ethnicity, and expenditures, compare how average `expenditures` differs by ethnicity within each age cohort. If age is indeed the primary source of the observed variation in expenditures, then there should be little difference in average `expenditures` between individuals in different ethnic groups but the same age cohort. Is this the case? Describe your findings.

> [!success]- Answer
> When `expenditures` is compared within age cohorts, there are not large differences between mean `expenditures` for White non-Hispanics versu Hispanics. Comparing individuals of similar ages reveals that the association between ethnicity and expenditures is not nearly as strong as it seemed from the initial comparison of overall averages.
>
> ```python
> # create two subsets of the data, one for each ethnicity
> dds_hispanics = dds_discr[dds_discr["ethnicity"] == "Hispanic"]
> dds_white_non_hisp = dds_discr[dds_discr["ethnicity"] == "White not Hispanic"]
>
> # method 1: loop over the age cohorts
> for cohort in dds_discr["age_cohort"].cat.categories:
>     hisp = dds_hispanics.loc[dds_hispanics["age_cohort"] == cohort, "expenditures"].mean()
>     nonhisp = dds_white_non_hisp.loc[dds_white_non_hisp["age_cohort"] == cohort, "expenditures"].mean()
>     print(f"{cohort:>6}  {hisp:9.2f}  {nonhisp:9.2f}  {nonhisp - hisp:9.2f}")
>
> # method 2: groupby() does the same thing without a loop
> hisp_means = dds_hispanics.groupby("age_cohort", observed=True)["expenditures"].mean()
> nonhisp_means = dds_white_non_hisp.groupby("age_cohort", observed=True)["expenditures"].mean()
> nonhisp_means - hisp_means
> ```
>
> Output:
>
> ```text
>    0-5    1393.20    1366.90     -26.30
>   6-12    2312.19    2052.26    -259.93
>  13-17    3955.28    3904.36     -50.92
>  18-21    9959.85   10133.06     173.21
>  22-50   40924.12   40187.62    -736.49
>    51+   55585.00   52670.42   -2914.58
> age_cohort
> 0-5       -26.304545
> 6-12     -259.925944
> 13-17     -50.923344
> 18-21     173.211817
> 22-50    -736.492219
> 51+     -2914.575758
> Name: expenditures, dtype: float64
> ```

**9.** Based on this exploratory analysis, does there seem to be evidence of ethnic discrimination in the amount of financial support provided by the California DDS? Summarize your findings in language accessible to a non-statistician.

> [!success]- Answer
> There does not seem to be evidence of ethnic discrimination. Although the average annual expenditures is lower for Hispanics than for White non-Hispanics, this is due to the difference in age distributions between the two ethnic groups. The population of Hispanic consumers is relatively young compared to the population of White non-Hispanic consumers, and the amount of expenditures for younger consumers tends to be lower than for older consumers. When individuals of similar ages are compared, there are not large differences in the average amount of financial support provided to a Hispanic consumer versus a White non-Hispanic consumer.

### Simpson's paradox

Identifying confounding variables is essential for understanding data. Confounders are often context-specific; for example, age is not necessarily a confounder for the relationship between ethnicity and expenditures in a different population. Additionally, it is rarely immediately obvious which variables in a dataset are confounders; looking for confounding variables is an integral part of exploring a dataset.

These data represent an extreme example of confounding known as **Simpson's paradox**, in which an association observed in several groups may disappear or reverse direction once the groups are combined. In other words, an association between two variables *X* and *Y* may disappear or reverse direction once data are partitioned into subpopulations based on a third variable *Z*, the confounding variable.

Mean `expenditures` is higher for Hispanics than White non-Hispanics in all age cohorts except one. Yet, once all the data are aggregated, the average expenditures for White non-Hispanics is over twice as large as the average for Hispanics. This paradox can be explored from a mathematical perspective by using weighted averages, where the average expenditure for each cohort is weighted by the proportion of the population in that cohort.

**10.** Calculate the overall weighted average expenditures for Hispanics and for White non-Hispanics, using the proportions of individuals in each age cohort (Question 7) and the average expenditures for each Cohort (Question 8). How does the weighting lead to overall average expenditures for White non-Hispanics to be higher than for Hispanics?

> [!success]- Answer
> The weights for the youngest four cohorts, which have lower expenditures, are higher for the Hispanic population than the White non-Hispanic population; additionally, the weights for the oldest two cohorts, which have higher expenditures, are higher for the White non-Hispanic population. This leads to overall average expenditures for the White non-Hispanics to be higher than for Hispanics.
>
> ```python
> # weighted average for Hispanics
> hisp_weights = dds_hispanics["age_cohort"].value_counts(sort=False, normalize=True)
> print(hisp_weights)
> print(hisp_weights * hisp_means)
> print((hisp_weights * hisp_means).sum())
>
> # weighted average for White non-Hispanics
> nonhisp_weights = dds_white_non_hisp["age_cohort"].value_counts(sort=False, normalize=True)
> print(nonhisp_weights)
> print(nonhisp_weights * nonhisp_means)
> print((nonhisp_weights * nonhisp_means).sum())
> ```
>
> Output:
>
> ```text
> age_cohort
> 0-5      0.117021
> 6-12     0.242021
> 13-17    0.273936
> 18-21    0.207447
> 22-50    0.114362
> 51+      0.045213
> Name: proportion, dtype: float64
> age_cohort
> 0-5       163.034574
> 6-12      559.598404
> 13-17    1083.494681
> 18-21    2066.138298
> 22-50    4680.151596
> 51+      2513.151596
> dtype: float64
> 11065.56914893617
> age_cohort
> 0-5      0.049875
> 6-12     0.114713
> 13-17    0.167082
> 18-21    0.172070
> 22-50    0.331671
> 51+      0.164589
> Name: proportion, dtype: float64
> age_cohort
> 0-5         68.174564
> 6-12       235.421446
> 13-17      652.349127
> 18-21     1743.593516
> 22-50    13329.062344
> 51+       8668.947631
> dtype: float64
> 24697.548628428925
> ```

---

[← Lab 1: Introduction to Data](1-1_intro_to_data.md) · [All labs](labs.md) · [Lab 3: Exploratory Data Analysis: Golub Case Study →](1-3_golub.md)
