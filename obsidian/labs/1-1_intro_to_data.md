# Introduction to Data

[← Lab notes](1-0_lab_notes.md) · [All labs](labs.md) · [Lab 2: Exploratory Data Analysis: DDS Case Study →](1-2_dds.md)

*Chapter 1: Introduction to data*

**Topics:** Dataset manipulation in R; Numerical summaries: mean, SD, median, IQR; Graphical summaries: boxplots, histograms, scatterplots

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

The first two sections of this lab introduce basic tools for working with data matrices, as well as the commands for producing numerical and graphical summaries. The last section focuses on data interpretation and reinforces the statistical concepts presented in the text. The material in this lab corresponds to Sections 1.1 - 1.2 and 1.4 - 1.6 of *OpenIntro Biostatistics*.

### Section 1: BRFSS. 

The Behavioral Risk Factor Surveillance System (BRFSS) is an annual telephone survey of 350,000 people in the United States. The BRFSS is designed to identify risk factors in the adult population and report emerging health trends. For example, respondents are asked about their diet, weekly exercise, possible tobacco use, and healthcare coverage. 

**1.** Use the following command to download the dataset `cdc`. This dataset is a sample of 20,000 people from the survey conducted in 2000, and contains responses from a subset of the questions asked on the survey.

```python
cdc = load_data("cdc")
```

**2.** The data are now stored in `cdc`, a pandas DataFrame with 20,000 rows and 9 variables. For a summary of the variables, run `cdc.info()`. To view the dataset itself, enter its name:

```python
cdc
```

Output:

```text
         genhlth  exerany  hlthplan  smoke100  height  weight  wtdesire  age gender
1           good      0.0       1.0       0.0    70.0     175       175   77      m
2           good      0.0       1.0       1.0    64.0     125       115   33      f
3           good      1.0       1.0       1.0    60.0     105       105   49      f
4           good      1.0       1.0       0.0    66.0     132       124   42      f
5      very good      0.0       1.0       0.0    61.0     150       130   55      f
...          ...      ...       ...       ...     ...     ...       ...  ...    ...
19996       good      1.0       1.0       0.0    66.0     215       140   23      f
19997  excellent      0.0       1.0       0.0    73.0     200       185   35      m
19998       poor      0.0       1.0       0.0    65.0     216       150   57      f
19999       good      1.0       1.0       0.0    67.0     165       165   81      f
20000       good      1.0       1.0       1.0    69.0     170       165   83      m

[20000 rows x 9 columns]
```

Each row of the data matrix represents a case and each column represents a variable. Each variable corresponds to a question that was asked in the survey. For `genhlth`, respondents were asked to evaluate their general health as either "excellent", "very good", "good", "fair", or "poor". The variables `exerany`, `hlthplan`, and `smoke100` are binary variables, with responses recorded as either 0 for "no" and 1 for "yes": whether the respondent exercised in the past month, has health coverage, or has smoked at least 100 cigarettes in their lifetime. The other variables record the respondents' height in inches, weight in pounds, their desired weight (`wtdesire`), age in years, and gender.

**3.** Square brackets are used to access variables within a dataset; for example, `cdc["height"]` tells Python to look in the `cdc` DataFrame for the `height` variable. Make a scatterplot of `height` and `weight` using the `plt.scatter()` command:

```python
plt.scatter(cdc["height"], cdc["weight"], s=5)
plt.xlabel("height")
plt.ylabel("weight")
plt.show()
```

![height](images/lab-1-1-7.webp)

Do `height` and `weight` appear to be associated?

> [!success]- Answer
> The visible upward trend in the cloud of points shows that `height` and `weight` are positively associated; weight tends to increase as height increases.

**4.** The conversion from inches to meters is 1 in = .0254 m. Create a new variable `height_m` that records height in meters. Similarly, the conversion from pounds to kilograms is 1 lb = .454 kg. Create a new variable `weight_kg` that records weight in kilograms.

> [!success]- Code
> ```python
> height_m = cdc["height"] * 0.0254
> weight_kg = cdc["weight"] * 0.454
> ```

**5.** BMI is calculated as weight in kilograms divided by height squared. Create a new variable `bmi` and make a scatterplot of `height` and `BMI`. Do `height` and `BMI` seem to be associated?

> [!success]- Answer
> ```python
> bmi = weight_kg / height_m**2
>
> plt.scatter(cdc["height"], bmi, s=5)
> plt.xlabel("height")
> plt.ylabel("bmi")
> plt.show()
> ```
>
> ![height](images/lab-1-1-8.webp)
>
> Height and BMI do not appear to be associated.

A BMI of 30 or above is considered obese. Why might health agencies choose to use BMI as a measure of obesity, rather than weight?

> [!success]- Answer
> Since `height` and `BMI` have a much weaker association, it is more useful to use BMI as a measure of obesity. Using BMI is one way to account for the fact that taller people tend to have more tissue and thus, weigh more than shorter people.

**6.** Row-and-column notation with `.iloc` can be used to access a subset of the data. Python counts from 0, so the sixth variable is column 5 and the 567th respondent is row 566. To access the sixth variable (`weight`) of the 567th respondent, use the command:

```python
cdc.iloc[566, 5]
```

Output:

```text
np.int32(160)
```

To see the weight for the first ten respondents, use a range. The end of the range is not included, so `0:10` covers rows 0 through 9:

```python
cdc.iloc[0:10, 5]
```

Output:

```text
1     175
2     125
3     105
4     132
5     150
6     114
7     194
8     170
9     150
10    180
Name: weight, dtype: int32
```

A colon on its own means "everything". This returns all the columns for the first ten respondents:

```python
cdc.iloc[0:10, :]
```

Output:

```text
      genhlth  exerany  hlthplan  smoke100  height  weight  wtdesire  age gender
1        good      0.0       1.0       0.0    70.0     175       175   77      m
2        good      0.0       1.0       1.0    64.0     125       115   33      f
3        good      1.0       1.0       1.0    60.0     105       105   49      f
4        good      1.0       1.0       0.0    66.0     132       124   42      f
5   very good      0.0       1.0       0.0    61.0     150       130   55      f
6   very good      1.0       1.0       0.0    64.0     114       114   55      f
7   very good      1.0       1.0       0.0    71.0     194       185   31      m
8   very good      0.0       1.0       0.0    67.0     170       160   45      m
9        good      0.0       1.0       1.0    65.0     150       130   27      f
10       good      1.0       1.0       0.0    70.0     180       170   44      m
```

Likewise, use a colon for the rows to access all observations of the sixth variable. The following will return the weight for all 20,000 respondents:

```python
cdc.iloc[:, 5]
```

Output:

```text
1        175
2        125
3        105
4        132
5        150
        ... 
19996    215
19997    200
19998    216
19999    165
20000    170
Name: weight, Length: 20000, dtype: int32
```

**7.** Use bracket notation to make a scatterplot of `height` and `weight` for the first 100 respondents. There are multiple ways to do this—find one that works!

> [!success]- Code
> ```python
> # method 1: subset the rows, then name the columns
> cdc_100 = cdc.iloc[0:100]
> plt.scatter(cdc_100["height"], cdc_100["weight"])
> plt.show()
>
> # method 2: pull out each column by position first
> cdc_100_weight = cdc.iloc[0:100, 5]
> cdc_100_height = cdc.iloc[0:100, 4]
> plt.scatter(cdc_100_height, cdc_100_weight)
> plt.show()
>
> # method 3: all in one line
> plt.scatter(cdc.iloc[0:100, 4], cdc.iloc[0:100, 5])
> plt.show()
> ```
>
> ![output of the code above](images/lab-1-1-9.webp)
>
> ![output of the code above](images/lab-1-1-10.webp)
>
> ![output of the code above](images/lab-1-1-11.webp)

### Section 2: Gene Transcript Lengths.

Before genes can be translated into proteins, DNA must first be transcribed into RNA. The dataset `coding_mrna` contains the length of known protein-coding transcripts (measured in base pairs). Load the dataset.

```python
coding_mrna = load_data("coding.mrna")
```

**1.** How many transcripts are represented in this dataset? Use the `len()` function to return the number of rows in the dataset.

```python
len(coding_mrna)
```

Output:

```text
79105
```

> [!success]- Answer
> Each row corresponds to a transcript; 79,105 transcripts are represented in this dataset.

**2.** Calculate the 5-number summary for the transcript lengths using the `.describe()` command. What striking feature do you notice in the summary?

> [!success]- Answer
> ```python
> coding_mrna["transcript_length"].describe()
> ```
>
> Output:
>
> ```text
> count     79105.000000
> mean       2219.407737
> std        2348.443496
> min          54.000000
> 25%         707.000000
> 50%        1547.000000
> 75%        2913.000000
> max      109224.000000
> Name: transcript_length, dtype: float64
> ```
>
> The maximum is much larger than the other numbers in the five-number summary, which implies that the data is heavily right-skewed. This is also suggested by the fact that the mean is larger than the median. Note that the mean is not part of the 5-number summary as defined in *OpenIntro Biostatistics*.

**3.** Draw a histogram and a boxplot of the distribution of transcript lengths. When you see them, you will notice that the plots are not particularly informative. Explain why you think that is the case.

> [!success]- Answer
> ```python
> fig, axes = plt.subplots(1, 2, figsize=(8, 3.5))
> axes[0].hist(coding_mrna["transcript_length"], bins=20)
> axes[1].boxplot(coding_mrna["transcript_length"])
> plt.show()
> ```
>
> ![output of the code above](images/lab-1-1-12.webp)
>
> These plots are not particularly informative because of the extreme skew, as well as the presence of a few very large outliers. This makes it nearly impossible to see features of the distribution around the mode.

**4.** For a data item `x`, the notation `x < a` is used to reference the subset of values of `x` that are less than the value `a`. Pick a reasonable length `a` and use square brackets with this condition to create a trimmed version of `coding_mrna` called `lengths_subset` that only contains data for transcripts with length less than `a`. This is one simple strategy for making the structure of the data easier to view in the plot.

```python
a = ...  # choose a cutoff
lengths_subset = coding_mrna[coding_mrna["transcript_length"] < a]
```

> [!success]- Code
> ```python
> lengths_subset = coding_mrna[coding_mrna["transcript_length"] < 10000]
> ```

With the trimmed data, draw a histogram and boxplot, and calculate summary statistics. Now describe the shape of the data. Explain your choice of where to trim the data.

> [!success]- Answer
> ```python
> fig, axes = plt.subplots(1, 2, figsize=(8, 3.5))
> axes[0].hist(lengths_subset["transcript_length"], bins=20)
> axes[1].boxplot(lengths_subset["transcript_length"])
> plt.show()
>
> lengths_subset["transcript_length"].describe()
> ```
>
> ![output of the code above](images/lab-1-1-13.webp)
>
> Output:
>
> ```text
> count    78171.000000
> mean      2081.403781
> std       1793.645307
> min         54.000000
> 25%        702.000000
> 50%       1521.000000
> 75%       2841.000000
> max       9996.000000
> Name: transcript_length, dtype: float64
> ```
>
> The following answers will vary depending on the chosen cutoff value. 10,000 bp was chosen as the cutoff value because nearly all of the values appear to fall in that range on the histogram -- the goal of trimming is to see the first bin on the original histogram more clearly (instead of having  70,000 transcripts grouped together). The data remains heavily right-skewed, but the new histogram reveals a mode between 500-1000 bp.

**5.** Use Python to find out how many transcripts you have trimmed from the dataset. Hint: this might involve notation used in Questions 1 and 4.

> [!success]- Answer
> ```python
> # method 1: count the rows that were left out
> trimmed_lengths = coding_mrna[coding_mrna["transcript_length"] >= 10000]
> print(len(trimmed_lengths))
>
> # method 2: subtract the number kept from the total
> print(len(coding_mrna) - len(lengths_subset))
> ```
>
> Output:
>
> ```text
> 934
> 934
> ```
>
> 934 transcripts were trimmed from the original list.

**6.** One way of manipulating a large dataset is to take a random sample and construct numerical and graphical summaries of the sample. Use the following code to construct a random sample that consists of 10% of the original number of transcripts; the sampling is done without replacement, such that a single transcript cannot be chosen more than once.
		
Using the `book_rng()` function allows for pseudo-random sampling; that is, a random sample that is reproducible. Replace the `...` in the function with four numbers of your choice, then run the code to create `transcript_sample`, an array of transcript lengths.

```python
rng = book_rng(...)  # four numbers of your choice
sample_size = int(0.1 * len(coding_mrna))
transcript_sample = rng.choice(coding_mrna["transcript_length"], size=sample_size, replace=False)
```

> [!success]- Code
> ```python
> rng = book_rng(5011)
> sample_size = int(0.1 * len(coding_mrna))
> transcript_sample = rng.choice(coding_mrna["transcript_length"], size=sample_size, replace=False)
> ```

Now with `transcript_sample`, calculate the number of transcripts in the dataset, the five-number summary, and draw a histogram and boxplot. Does the sample data more closely resemble the complete version of the data or the trimmed version from Question 4?

```python
# calculate the number of transcripts in transcript_sample
print(len(transcript_sample))

# calculate the five-number summary

# create a histogram

# create a boxplot
```

> [!success]- Answer
> ```python
> print(len(transcript_sample))
> print(pd.Series(transcript_sample).describe())
>
> fig, axes = plt.subplots(1, 2, figsize=(8, 3.5))
> axes[0].hist(transcript_sample, bins=20)
> axes[1].boxplot(transcript_sample)
> plt.show()
> ```
>
> Output:
>
> ```text
> 7910
> count     7910.000000
> mean      2177.790392
> std       2297.931143
> min         84.000000
> 25%        706.000000
> 50%       1495.500000
> 75%       2877.750000
> max      81357.000000
> dtype: float64
> ```
>
> ![output of the code above](images/lab-1-1-14.webp)
>
> For this particular sample, some of the most extreme outliers were picked up (such as a transcript of 81,357 bp), so the sample more closely resembles the complete data. All samples most likely will still be skewed right with some large outliers, since there are several in this data.

**7.** Make side-by-side boxplots of transcript lengths by chromosome. Use the command:

```python
coding_mrna.boxplot(column="transcript_length", by="chromosome_name", figsize=(11, 4), grid=False)
plt.suptitle("")
plt.show()
```

![output of the code above](images/lab-1-1-15.webp)

If the chromosome labels overlap, increase the first number in `figsize`. Where are the longest transcripts located?

> [!success]- Answer
> The longest transcripts are on Chromosome 2.

**8.** Subset `coding_mrna` to only include values from chromosome 2. Repeat for the Y chromosome. Hint: the notation is similar to that used in Question 4. 
		
Use `len()` to compare the number of transcripts on chromosome 2 and the Y chromosome. Are the results what you might expect, based on what you know about the inheritance of human sex chromosomes? Why or why not?

> [!success]- Answer
> ```python
> chr_2 = coding_mrna[coding_mrna["chromosome_name"] == "2"]
> chr_Y = coding_mrna[coding_mrna["chromosome_name"] == "Y"]
>
> print(len(chr_2))
> print(len(chr_Y))
> ```
>
> Output:
>
> ```text
> 5294
> 135
> ```
>
> There are many more protein-coding transcripts on Chromosome 2 than the Y chromsome. This is to be expected—the Y chromosome is much smaller than chromosome 2 (59 million bp versus  242 million bp). Additionally, the Y chromosome is only necessary for male sex determination. Genes absolutely essential for general development must be located on either the autosomes or the X chromosome.

### Section 3: NHANES.

The National Health and Nutrition Examination Survey (NHANES) is a survey conducted annually by the US National Center for Health Statistics (NCHS). While the original data uses a survey design that oversamples certain subpopulations, the data have been reweighted to undo oversampling effects and can be treated as if it were a simple random sample from the American population.

The following questions will be explored with the NHANES data:

**1.** At what age do Americans seem to reach full adult height?
   

**2.** What proportion of Americans age 25 or older have a college degree?
   

**3.** What is the relationship between education level and income?
   

**4.** How much more likely is it that someone *not* physically active has diabetes, compared to someone who is active?

The reweighted NHANES data are available with `load_data("NHANES")`. The complete list of study variables and their descriptions is in the [documentation for the NHANES package](https://cran.r-project.org/web/packages/NHANES/NHANES.pdf).

For convenience, descriptions of the variables used in this lab exercise are included below.
  
- `Age`: age in years at screening. Subjects 80 years or older were recorded as 80 years of age.
  
- `Education`: highest educational level of study participant, reported for participants aged 20 years or older. Recorded as either `8th Grade`, `9 - 11th Grade`, `High School`, `Some College`, or `College Grad`.
  
- `Poverty`: a ratio of family income to poverty guidelines. Smaller numbers indicate more poverty; i.e., a number below 1 indicates income below the poverty level.
  
- `Weight`: weight, measured in kilograms.
  
- `Height`: standing height, measured in centimeters.
  
- `Diabetes`: `Yes` if the participant was told by a health professional that they have diabetes, `No` otherwise.
  
- `PhysActive`: coded `Yes` if the participant does moderate or vigorous-intensity sports, fitness, or recreational activities; `No` otherwise. Reported for participants 12 years or older.

#### Question 1.

**a)** Describe in words the distribution of ages for the study participants.

> [!success]- Answer
> The distribution of ages is relatively symmetric. 50% of the respondents are below age 36, while the middle 50% of respondents are between ages 17 and 54. Note that the true maximum respondent age is not 80; subjects 80 years or older were recorded as 80 years of age.

```python
NHANES = load_data("NHANES")

print(NHANES["Age"].describe())

fig, axes = plt.subplots(1, 2, figsize=(8, 3.5))
axes[0].hist(NHANES["Age"], bins=16)
axes[1].boxplot(NHANES["Age"])
plt.show()
```

Output:

```text
count    10000.000000
mean        36.742100
std         22.397566
min          0.000000
25%         17.000000
50%         36.000000
75%         54.000000
max         80.000000
Name: Age, dtype: float64
```

![output of the code above](images/lab-1-1-16.webp)

**b)** Using numerical and graphical summaries, describe the distribution of heights among study participants in terms of inches.  Note that 1 centimeter is approximately 0.39 inches.

```python
# convert to inches, leaving out missing values
height_in = 0.39 * NHANES["Height"].dropna()

# numerical summaries

# graphical summaries
```

> [!success]- Answer
> The distribution of heights among study participants is highly left skewed; there are many more individuals with high values for height than there are for lower values.  The median height is about 65 inches ( 5.5 feet). The boxplot indicates the left skewed distribution as a series of dots on the lower end of the plot.
>
> ```python
> height_in = 0.39 * NHANES["Height"].dropna()
>
> print(height_in.describe())
>
> fig, axes = plt.subplots(1, 2, figsize=(8, 3.5))
> axes[0].hist(height_in, bins=15)
> axes[1].boxplot(height_in)
> plt.show()
> ```
>
> Output:
>
> ```text
> count    9647.000000
> mean       63.132357
> std         7.872761
> min        32.604000
> 25%        61.152000
> 50%        64.740000
> 75%        68.055000
> max        78.156000
> Name: Height, dtype: float64
> ```
>
> ![output of the code above](images/lab-1-1-17.webp)

**c)** Use the following code to draw a random sample of 200 participants from the entire dataset. Using the random sample, `nhanes_samp`, investigate at which age people generally reach their adult height. Is it possible to do the same for weight; why or why not?

```python
# draw a random sample
rng = book_rng(5011)
row_num = rng.choice(len(NHANES), size=200, replace=False)
nhanes_samp = NHANES.iloc[row_num]

# investigate age and height
plt.scatter(nhanes_samp["Age"], nhanes_samp["Height"], s=12)
plt.show()

# investigate age and weight
```

> [!success]- Answer
> The scatterplot shows that people generally reach their adult height around age 20. It is not possible to do the same for weight, since unlike height, weight can fluctuate throughout adulthood.
>
> ```python
> # draw a random sample
> rng = book_rng(5011)
> row_num = rng.choice(len(NHANES), size=200, replace=False)
> nhanes_samp = NHANES.iloc[row_num]
>
> # plot
> fig, axes = plt.subplots(1, 2, figsize=(9, 3.5))
> axes[0].scatter(nhanes_samp["Age"], nhanes_samp["Height"], s=12)
> axes[0].set(xlabel="Age", ylabel="Height")
> axes[1].scatter(nhanes_samp["Age"], nhanes_samp["Weight"], s=12)
> axes[1].set(xlabel="Age", ylabel="Weight")
> plt.show()
> ```
>
> ![Age](images/lab-1-1-18.webp)

#### Question 2.

**a)** What proportion of Americans at least 25 years of age are college graduates?

```python
# subset the Americans at least 25 years of age
adults = NHANES[NHANES["Age"] >= 25]

# age and education
print(adults["Education"].value_counts(sort=False, dropna=False))
total_adults = len(adults)

# calculations
```

> [!success]- Answer
> 0.307 of Americans at least 25 years of age are college graduates.
>
> ```python
> adults = NHANES[NHANES["Age"] >= 25]
> education = adults["Education"].value_counts(sort=False, dropna=False)
> print(education)
>
> # proportion of college graduates
> total_adults = len(adults)
> print(education["College Grad"] / total_adults)
> ```
>
> Output:
>
> ```text
> Education
> 8th Grade          435
> 9 - 11th Grade     814
> High School       1345
> Some College      1951
> College Grad      2016
> NaN                 10
> Name: count, dtype: int64
> 0.30680261756201493
> ```

**b)** What proportion of Americans at least 25 years of age with a high school degree are college graduates?

> [!success]- Answer
> Assuming that all students in college have a high school degree, the proportion of Americans at least 25 years of age with a high school degree that are college graduates is 0.380.
>
> ```python
> high_school_or_more = education[["High School", "Some College", "College Grad"]]
> education["College Grad"] / high_school_or_more.sum()
> ```
>
> Output:
>
> ```text
> np.float64(0.3795180722891566)
> ```

#### Question 3.

**a)** Calculate the median and interquartile range of the distribution of the variable `Poverty`. Write a sentence explaining the median in the context of these data.

> [!success]- Answer
> The median is 2.7, and the IQR is 3.47. The median indicates that 50% of surveyed individiuals have a poverty ratio above 2.7, and 50% have a poverty ratio above 2.7; 2.7 indicates an income level that is 2.7 times the poverty level.
>
> ```python
> print(NHANES["Poverty"].describe())
> print("median:", NHANES["Poverty"].median())
> print("IQR:", NHANES["Poverty"].quantile(0.75) - NHANES["Poverty"].quantile(0.25))
> ```
>
> Output:
>
> ```text
> count    9274.000000
> mean        2.801844
> std         1.677909
> min         0.000000
> 25%         1.240000
> 50%         2.700000
> 75%         4.710000
> max         5.000000
> Name: Poverty, dtype: float64
> median: 2.7
> IQR: 3.4699999999999998
> ```

**b)** Compare the distribution of `Poverty` across each group in `Education` among adults (defined as individuals 25 years of age or older). Describe any trends or interesting observations.

> [!success]- Answer
> The median level of poverty increases as the highest level of education completed increases. While individuals who only completed 8th grade have median poverty around 1.1, individuals who have college degrees have median poverty at 5. The data also show that some individuals who only completed 8th grade are relatively wealthy, while some individuals with college degrees have incomes below the poverty level.
>
> ```python
> adults.boxplot(column="Poverty", by="Education", figsize=(8, 4), grid=False)
> plt.suptitle("")
> plt.show()
> ```
>
> ![output of the code above](images/lab-1-1-19.webp)

#### Question 4.
 

**a)** Construct a two-way table, with `PhysActive` as the row variable and `Diabetes` as the column variable. Among participants who are not physically active, what proportion have diabetes? What proportion of physically active participants have diabetes?

```python
pd.crosstab(NHANES["PhysActive"], NHANES["Diabetes"], margins=True)
```

> [!success]- Answer
> Among participants who are not physically active, 0.30 have diabetes; 0.06 of participants who are physically active have diabetes.
>
> ```python
> table = pd.crosstab(NHANES["PhysActive"], NHANES["Diabetes"], margins=True)
> print(table)
>
> diabetes_not_active = table.loc["No", "Yes"] / table.loc["No", "All"]
> diabetes_active = table.loc["Yes", "Yes"] / table.loc["Yes", "All"]
>
> print(diabetes_not_active)
> print(diabetes_active)
> ```
>
> Output:
>
> ```text
> Diabetes      No  Yes   All
> PhysActive
> No          3203  472  3675
> Yes         4361  285  4646
> All         7564  757  8321
> 0.12843537414965986
> 0.06134309083082221
> ```

**b)** In this context, relative risk is the ratio of the proportion of participants who have diabetes among those who are not physically active to the proportion of participants with diabetes among those physically active. Relative risks greater than 1 indicate that people who are not physically active seem to be at a higher risk for diabetes than physically active people. Calculate the relative risk of diabetes for the participants.

From these calculations, is it possible to conclude that being physically active reduces one's chance of becoming diabetic?

> [!success]- Answer
> The relative risk of diabetes is 2.09. From these data, individuals who are not physically active are twice as likely as those who are physically active to have diabetes. However, this is not sufficient to make a causal claim about the relationship between physical activity and diabetes incidence.
>
> ```python
> rr_diabetes = diabetes_not_active / diabetes_active
> rr_diabetes
> ```
>
> Output:
>
> ```text
> np.float64(2.093721923857262)
> ```

---

[← Lab notes](1-0_lab_notes.md) · [All labs](labs.md) · [Lab 2: Exploratory Data Analysis: DDS Case Study →](1-2_dds.md)
