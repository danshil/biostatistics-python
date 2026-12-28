# Sampling Variability

[← Lab notes](4-0_lab_notes.md) · [All labs](labs.md) · [Lab 2: Confidence Intervals →](4-2_confidence_intervals.md)

*Chapter 4: Foundations for inference*

**Topics:** Point estimates; Sampling distribution of the sample mean; Simulation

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

A natural way to estimate features of a population, such as a population mean, is to use the corresponding summary statistic calculated from a sample drawn from the population; a sample mean is a point estimate of a population mean. If a different sample is drawn, the new sample mean would likely be different as a result of sampling variability. This lab explores the relationship between point estimates and population parameters through simulation.

The material in this lab corresponds to Section 4.1 of *OpenIntro Biostatistics*.

### Background information

This lab uses data from the Youth Risk Behavioral Surveillance System (YRBSS), a yearly survey conducted by the US Centers for Disease Control to measure health-related activity in high-school aged youth. The dataset `yrbss` contains responses from the 13,572 participants in 2013 for a subset of the variables included in the complete survey data.

Variables in `yrbss` include:

- `age`: age in years
- `gender`: gender of participant, recorded as either `female` or `male`
- `grade`: grade in high school (9-12)
- `height`: height, in meters (1 m = 3.28 ft)
- `weight`: weight, in kilograms (1 kg = 2.2 lbs)

The CDC used the response from the 13,572 students to estimate the health behaviors of the target population: the 21.2 million high school aged students in the United States in 2013.

The goal in this lab is to observe the effect of sampling by treating the 13,572 individuals in `yrbss` as a target population and drawing random samples. How do point estimates of mean weight, $\overline{x}_{weight}$, calculated from random samples compare to the population parameter, $\mu_{weight}$?

### Taking one sample

**1.** Run the following code to take a random sample of 10 individuals from `yrbss` and store the subset as `yrbss_sample`.

```python
# load the data
yrbss = load_data("yrbss")

# set parameters
sample_size = 10

# choose rows at random
rng = book_rng(5011)
sample_rows = rng.choice(len(yrbss), size=sample_size, replace=False)

# create yrbss_sample
yrbss_sample = yrbss.iloc[sample_rows]
```

**a)** Which rows of `yrbss` were sampled from? (Row numbers start at 0.)

> [!success]- Answer
> The following ten rows were sampled from `yrbss`; the data from the respondents stored in these ten rows are stored as `yrbss_sample`.
>
> ```python
> sample_rows
> ```
>
> Output:
>
> ```text
> array([ 3494,  2626,   703,  5647,  8030,  1069,  8119,  1301,   424,
>        12772])
> ```

**b)** How many individuals of each gender have been sampled?

> [!success]- Answer
> There are 3 female students and 7 male students in `yrbss_sample`.
>
> ```python
> yrbss_sample["gender"].value_counts()
> ```
>
> Output:
>
> ```text
> gender
> male      7
> female    3
> Name: count, dtype: int64
> ```

**c)** What is the mean age of the sampled students?

> [!success]- Answer
> The mean age of the sampled students is 16.3 years.
>
> ```python
> yrbss_sample["age"].mean()
> ```
>
> Output:
>
> ```text
> np.float64(16.3)
> ```

**d)** Calculate $\overline{x}_{weight}$ and $s_{weight}$, the mean and standard deviation of weight in the sample.

> [!success]- Answer
> The mean weight in the sample is 63.64 kg and the standard deviation of weight in the sample is 10.03 kg.
>
> ```python
> print(yrbss_sample["weight"].mean())
> print(yrbss_sample["weight"].std())
> ```
>
> Output:
>
> ```text
> 63.63900000000001
> 10.031366861555366
> ```

**e)** Calculate $\mu_{weight}$, the mean weight in the `yrbss` population.

> [!success]- Answer
> The mean weight in the `yrbss` population is 67.91 kg.
>
> ```python
> yrbss["weight"].mean()
> ```
>
> Output:
>
> ```text
> np.float64(67.9065029016615)
> ```

**2.** Take a new random sample of size 10 from `yrbss`, changing the seed to be the four digits representing your birth month and day (e.g., `1028` for October 28).

> [!success]- Code
> ```python
> # set parameters
> sample_size = 10
>
> # choose rows at random
> rng = book_rng(1028)
> sample_rows = rng.choice(len(yrbss), size=sample_size, replace=False)
>
> # create yrbss_sample
> yrbss_sample = yrbss.iloc[sample_rows]
> ```

**a)** Use the `.describe()` command on `weight` to check for any missing values, which are recorded as `NaN`. Are there any missing values in your sample?

> [!success]- Answer
> There are two missing values in this sample.
>
> ```python
> print(yrbss_sample["weight"].describe())
> print("missing values:", yrbss_sample["weight"].isna().sum())
> ```
>
> Output:
>
> ```text
> count     8.000000
> mean     62.992500
> std      10.588178
> min      50.800000
> 25%      56.812500
> 50%      60.780000
> 75%      66.450000
> max      81.650000
> Name: weight, dtype: float64
> missing values: 2
> ```

**b)** What is $\overline{x}_{weight}$, as calculated from your sample? Does it differ from $\overline{x}_{weight}$ as calculated in part d) of the previous question? How do these point estimates compare to the population mean $\mu_{weight}$?

> [!success]- Answer
> From this sample, $\overline{x}_{weight}$ is 62.99 kg. It is smaller than both the sample mean calculated in part d) of the previous question (63.64 kg) and the population parameter $\mu_{weight}$ (67.91 kg).

### Taking many samples

**3.** Run the following code to take 1,000 random samples of size 10 from `yrbss`. For each sample, the code calculates mean weight for participants in the sample and stores the value in the array `sample_means`.

```python
# set parameters
sample_size = 10
replicates = 1000

# set the seed for pseudo-random sampling
rng = book_rng(5011)

# create an empty array to store results
sample_means = np.empty(replicates)

# calculate sample means
for k in range(replicates):
    sample_rows = rng.choice(len(yrbss), size=sample_size, replace=False)
    sample_means[k] = yrbss["weight"].iloc[sample_rows].mean()

# create a histogram of sample means
plt.hist(sample_means, bins=20)
plt.xlim(54, 87)  # keeps the axis scale fixed

# draw a blue line at the mean of sample means
plt.axvline(sample_means.mean(), color="blue")

# draw a red line at the population mean weight in yrbss
plt.axvline(yrbss["weight"].mean(), color="red")
plt.show()
```

![output of the code above](images/lab-4-1-37.webp)

**a)** Describe the distribution of sample means.

> [!success]- Answer
> The distribution of sample means is somewhat symmetric, with some right skewing. The mean of sample means is about 67 kg, which is close to the population mean weight from `yrbss`.
>
> The histogram shows a visual approximation of the theoretical sampling distribution of $\overline{X}$ with $n = 10$.

**b)** Explore the effect of larger sample sizes by re-running the code for sample sizes of 25, 100, and 300. Describe how the distribution of sample means changes as sample size increases.

> [!success]- Answer
> As the sample size increases, the spread of the distribution decreases. With a sample size of 10, the sample means range from about 55 kg to 85 kg. Once sample size is 300, the sample means are all between 65 kg and 71 kg. Zooming in on the plots, by narrowing `plt.xlim()`, shows that as sample size increases, the mean of sample means (blue line) approaches the population mean weight (red line).
>
> ```python
> # set parameters
> sample_size = 25
> replicates = 1000
>
> # set the seed for pseudo-random sampling
> rng = book_rng(5011)
>
> # create an empty array to store results
> sample_means = np.empty(replicates)
>
> # calculate sample means
> for k in range(replicates):
>     sample_rows = rng.choice(len(yrbss), size=sample_size, replace=False)
>     sample_means[k] = yrbss["weight"].iloc[sample_rows].mean()
>
> # create a histogram of sample means
> plt.hist(sample_means, bins=20)
> plt.xlim(54, 87)  # keeps the axis scale fixed
>
> # draw a blue line at the mean of sample means
> plt.axvline(sample_means.mean(), color="blue")
>
> # draw a red line at the population mean weight in yrbss
> plt.axvline(yrbss["weight"].mean(), color="red")
> plt.show()
> ```
>
> ![output of the code above](images/lab-4-1-38.webp)
>
> ```python
> # set parameters
> sample_size = 100
> replicates = 1000
>
> # set the seed for pseudo-random sampling
> rng = book_rng(5011)
>
> # create an empty array to store results
> sample_means = np.empty(replicates)
>
> # calculate sample means
> for k in range(replicates):
>     sample_rows = rng.choice(len(yrbss), size=sample_size, replace=False)
>     sample_means[k] = yrbss["weight"].iloc[sample_rows].mean()
>
> # create a histogram of sample means
> plt.hist(sample_means, bins=20)
> plt.xlim(54, 87)  # keeps the axis scale fixed
>
> # draw a blue line at the mean of sample means
> plt.axvline(sample_means.mean(), color="blue")
>
> # draw a red line at the population mean weight in yrbss
> plt.axvline(yrbss["weight"].mean(), color="red")
> plt.show()
> ```
>
> ![output of the code above](images/lab-4-1-39.webp)
>
> ```python
> # set parameters
> sample_size = 300
> replicates = 1000
>
> # set the seed for pseudo-random sampling
> rng = book_rng(5011)
>
> # create an empty array to store results
> sample_means = np.empty(replicates)
>
> # calculate sample means
> for k in range(replicates):
>     sample_rows = rng.choice(len(yrbss), size=sample_size, replace=False)
>     sample_means[k] = yrbss["weight"].iloc[sample_rows].mean()
>
> # create a histogram of sample means
> plt.hist(sample_means, bins=20)
> plt.xlim(54, 87)  # keeps the axis scale fixed
>
> # draw a blue line at the mean of sample means
> plt.axvline(sample_means.mean(), color="blue")
>
> # draw a red line at the population mean weight in yrbss
> plt.axvline(yrbss["weight"].mean(), color="red")
> plt.show()
> ```
>
> ![output of the code above](images/lab-4-1-40.webp)

**c)** Recall that the goal of inference is to learn about characteristics of a target population through the information obtained by taking one sample. What is the advantage of a larger sample size?

> [!success]- Answer
> Increasing sample size causes the distribution of $\overline{X}$ to be clustered more tightly around the population mean $\mu$, allowing for more accurate estimates of $\mu$ from a single sample. When sample size is large, it is more likely that any one particular sample will have a mean close to the population mean.

**d)** From what you have observed in this exercise about the relationship between a point estimate for the mean $\overline{x}$ and the population mean ($\mu$), evaluate the following statement:
    
"Since the mean weight of the 13,572 sampled high school students in the 2013 YRBSS survey is 67.91 kg, it is possible to definitively conclude that the mean weight of the 21.2 million high school students in the US in 2013 is also 67.91 kg."

> [!success]- Answer
> It is not possible to conclude that the point estimate from the 13,572 sampled students is precisely equal to the population mean weight across the target population of 21.2 million students. As observed in the histograms, there is variation from sample to sample; it is quite possible that the mean of any one particular sample is not equal to the population mean weight.
>
> A more defensible conclusion is to say that the sample mean of 67.91 kg is a reasonable estimate of the actual population mean weight.

---

[← Lab notes](4-0_lab_notes.md) · [All labs](labs.md) · [Lab 2: Confidence Intervals →](4-2_confidence_intervals.md)
