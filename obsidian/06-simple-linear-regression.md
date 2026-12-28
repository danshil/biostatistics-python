# Chapter 6: Simple linear regression

[← Chapter 5: Inference for numerical data](05-inference-for-numerical-data.md) · [Contents](00-contents.md) · [Chapter 7: Multiple linear regression →](07-multiple-linear-regression.md)

The relationship between two numerical variables can be visualized using a scatterplot in the $xy$-plane. The **predictor** or **explanatory variable** is plotted on the horizontal axis, while the **response variable** is plotted on the vertical axis.[^1]

This chapter explores simple linear regression, a technique for estimating a straight line that best fits data on a scatterplot.[^2] A line of best fit functions as a linear model that can not only be used for prediction, but also for inference. Linear regression should only be used with data that exhibit linear or approximately linear relationships.

For example, scatterplots in [Chapter 1](01-introduction-to-data.md) illustrated the linear relationship between height and weight in the NHANES data, with height as a predictor of weight. Adding a best-fitting line to these data using regression techniques would allow for prediction of an individual’s weight based on their height. The linear model could also be used to investigate questions about the population-level relationship between height and weight, since the data are a random sample from the population of adults in the United States.

Not all relationships in data are linear. For example, the scatterplot in [Figure 1.28](01-introduction-to-data.md#^fig-1-28) of [Chapter 1](01-introduction-to-data.md) shows a highly non-linear relationship between between annual per capita income and life expectancy for 165 countries in 2011. Relationships are called **strong relationships** if the pattern of the dependence between the predictor and response variables is clear, even if it is nonlinear as in [Figure 1.28](01-introduction-to-data.md#^fig-1-28). A **weak relationship** is one in which the points in the scatterplot are so diffuse as to make it difficult to discern any relationship. [Figure 1.29](01-introduction-to-data.md#^fig-1-29) in [Chapter 1](01-introduction-to-data.md) showed relationships progressing from weak to strong moving from left to right in the top and bottom panels. Each of the relationships shown in the second panels from the left are **moderate relationships**. Finally, changing the scale of measurement of one or both variables, such as changing age from age in years to age in months, simply stretches or compresses one or both axes and does not change the nature of the relationship. If a relationship is linear it will remain so, and with a simple change of scale, a nonlinear relationship will remain nonlinear.

The next chapter covers multiple regression, a statistical model used to estimate the relationship between a single numerical response variable and several predictor variables.

## 6.1 Examining scatterplots

Various demographic and cardiovascular risk factors were collected as a part of the Prevention of REnal and Vascular END-stage Disease (PREVEND) study, which took place in the Netherlands. The initial study population began as 8,592 participants aged 28-75 years who took a first survey in 1997-1998.[^3] Participants were followed over time; 6,894 participants took a second survey in 2001-2003, and 5,862 completed the third survey in 2003-2006. In the third survey, measurement of cognitive function was added to the study protocol. Data from 4,095 individuals who completed cognitive testing are in the `prevend` dataset, available in the R package `oibiostat`.

As adults age, cognitive function changes over time, largely due to various cerebrovascular and neurodegenerative changes. It is thought that cognitive decline is a long-term process that may start as early as 45 years of age.[^4] The Ruff Figural Fluency Test (RFFT) is one measure of cognitive function that provides information about cognitive abilities such as planning and the ability to switch between different tasks. The test consists of drawing as many unique designs as possible from a pattern of dots, under timed conditions; scores range from 0 to 175 points (worst and best score, respectively).

RFFT scores for a random sample of 500 individuals are shown in [Figure 6.1](#^fig-6-1), plotted against age at enrollment, which is measured in years. The variables `Age` and `RFFT` are negatively associated; older participants tend to have lower cognitive function. There is an approximately linear trend observable in the data, which suggests that adding a line could be useful for summarizing the relationship between the two variables.

It is important to avoid adding straight lines to non-linear data, such as in [Figure 1.28](01-introduction-to-data.md#^fig-1-28).

![A scatterplot showing age vs. RFFT. Age is the predictor variable, while RFFT score is the response variable.|550](images/prevendagerfftplot.webp)

**Figure 6.1:** A scatterplot showing `age` vs. `RFFT`. Age is the predictor variable, while RFFT score is the response variable. ^fig-6-1

The following conditions should be true in a scatterplot for a line to be considered a reasonable approximation to the relationship in the plot and for the application of the methods of inference discussed later in the chapter:

- **1 Linearity.** The data shows a linear trend. If there is a nonlinear trend, an advanced regression method should be applied; such methods are not covered in this text. Occasionally, a transformation of the data will uncover a linear relationship in the transformed scale.
- **2 Constant variability.** The variability of the response variable about the line remains roughly constant as the predictor variable changes.
- **3 Independent observations.** The $(x,y)$ pairs are independent; i.e., the value of one pair provides no information about other pairs. Be cautious about applying regression to sequential observations in time (**time series** data), such as height measurements taken over the course of several years. Time series data may have a complex underlying structure, and the relationship between the observations should be accounted for in a model.
- **4 Residuals that are approximately normally distributed.** This condition can be checked only after a line has been fit to the data and will be explained in [Section 6.3.1](#6.3.1%20Checking%20residuals%20from%20a%20linear%20model), where the term residual is defined. In large datasets, it is sufficient for the residuals to be approximately symmetric with only a few outliers. This condition becomes particularly important when inferences are made about the line, as discussed in [Section 6.4](#6.4%20Statistical%20inference%20with%20regression).

> [!question] Guided practice 6.1
> [Figure 6.2](#^fig-6-2) shows the relationship between `clutch.volume` and `body.size` in the `frog` data. The plot also appears as [Figure 1.26](01-introduction-to-data.md#^fig-1-26) in [Chapter 1](01-introduction-to-data.md). Are the first three conditions met for linear regression?
>
> > [!success]- Answer
> > No. While the relationship appears linear and it is reasonable to assume the observations are independent (based on information about the frogs given in [Chapter 1](01-introduction-to-data.md)), the variability in `clutch.volume` is noticeably less for smaller values of `body.size` than for larger values.

![A plot of clutch.volume versus body.size in the frog data.|420](images/frogclutchvolbodysize.webp)

**Figure 6.2:** A plot of `clutch.volume` versus `body.size` in the `frog` data. ^fig-6-2

## 6.2 Estimating a regression line using least squares

[Figure 6.3](#^fig-6-3) shows the scatterplot of age versus RFFT score, with the **least squares regression line** added to the plot; this line can also be referred to as a **linear model** for the data. An RFFT score can be predicted for a given age from the equation of the regression line:

$$
\widehat{\text{RFFT}} = 137.55 - 1.26(\text{age}).
$$

The vertical distance between a point in the scatterplot and the predicted value on the regression line is the **residual** for the observation represented by the point; observations below the line have negative residuals, while observations above the line have positive residuals. The size of a residual is usually discussed in terms of its absolute value; for example, a residual of $-13$ is considered larger than a residual of 5.

For example, consider the predicted RFFT score for an individual of age 56. According to the linear model, this individual has a predicted score of $137.550 - 1.261(56) = 66.934$ points. In the data, however, there is a participant of age 56 with an RFFT score of 72; their score is about 5 points higher than predicted by the model (this observation is shown on the plot with a “$\times$”).

![A scatterplot showing age (horizontal axis) vs. RFFT (vertical axis) with the regression line added to the plot. Three observati|558](images/prevendresid.webp)

**Figure 6.3:** A scatterplot showing `age` (horizontal axis) vs. `RFFT` (vertical axis) with the regression line added to the plot. Three observations are marked in the figure; the one marked by a “$+$” has a large residual of about +38, the one marked by a “$\times$” has a small residual of about +5, and the one marked by a “$\triangle$” has a moderate residual of about -13. The vertical dotted lines extending from the observations to the regression line represent the residuals. ^fig-6-3

> [!abstract] Residual: difference between observed and expected
> The residual of the $i^{th}$ observation $(x_i, y_i)$ is the difference of the observed response ($y_i$) and the response predicted based on the model fit ($\widehat{y}_i$):
>
> $$
> \begin{align*}
> e_i = y_i - \widehat{y}_i
> \end{align*}
> $$
>
> The value $\widehat{y}_i$ is calculated by plugging $x_i$ into the model equation.

The **least squares regression line** is the line which minimizes the sum of the squared residuals for all the points in the plot. Let $\hat{y}_i$ be the predicted value for an observation with value $x_i$ for the explanatory variable. The value $e_i = y_i - \hat{y}_i$ is the residual for a data point $(x_i, y_i)$ in a scatterplot with $n$ pairs of points. The least squares line is the line for which

$$
\begin{align*}
e_{1}^2 + e_{2}^2 + \dots + e_{n}^2 \tag{6.2}
\end{align*}
$$

is smallest.

For a general population of ordered pairs $(x,y)$, the **population regression model** is

$$
y = \beta_0 + \beta_1x + \varepsilon.
$$

The term $\varepsilon$ is a normally distributed ‘error term’ that has mean 0 and standard deviation $\sigma$. Since $E(\varepsilon) = 0$, the model can also be written

$$
\begin{align*}
E(Y|x) = \beta_0 + \beta_1 x,
\end{align*}
$$

where the notation $E(Y|x)$ denotes the expected value of $Y$ when the predictor variable has value $x$.[^5] For the PREVEND data, the population regression line can be written as

$$
\text{RFFT} = \beta_0 + \beta_{1}(\text{age}) + \varepsilon, \, \text{or as }
 E (\text{RFFT}| \text{age}) = \beta_0 + \beta_{1}(\text{age}).
$$

The term $\beta_0$ is the vertical intercept for the line (often referred to simply as the intercept) and $\beta_1$ is the slope. The notation $b_0$ and $b_1$ are used to represent the point estimates of the parameters $\beta_0$ and $\beta_1$. The point estimates $b_0$ and $b_1$ are estimated from data; $\beta_0$ and $\beta_1$ are parameters from the population model for the regression line.

> [!info] Notation: $b_0, b_1$: Sample estimates of $\beta_0$, $\beta_1$

The regression line can be written as $\hat{y} = b_0 + b_1(x)$, where $\hat{y}$ represents the predicted value of the response variable. The slope of the least squares line, $b_1$, is estimated by

$$
\begin{align*}
b_1 = \frac{s_y}{s_x} r, \tag{6.3}
\end{align*}
$$

where $r$ is the correlation between the two variables, and $s_x$ and $s_y$ are the sample standard deviations of the explanatory and response variables, respectively. The intercept for the regression line is estimated by

$$
\begin{align*}
b_0 = \overline{y} - b_1\overline{x}. \tag{6.4}
\end{align*}
$$

Typically, regression lines are estimated using statistical software.

> [!example] Example 6.5
> **Question.** From the summary statistics displayed in [Figure 6.4](#^fig-6-4) for `prevend.samp`, calculate the equation of the least-squares regression line for the PREVEND data.
>
> **Answer.**
>
> $$
> b_1 = \frac{s_y}{s_x} r = \frac{27.40}{11.60}(-0.534) = -1.26
> $$
>
> $$
> b_0 = \overline{y} - b_1\overline{x} = 68.40 - (-1.26)(54.82) = 137.55.
> $$
>
> The results agree with the equation shown at the beginning of this section:
>
> $$
> \widehat{\text{RFFT}} = 137.55 - 1.26(\text{age}).
> $$

> [!tip]- Code: Fitting the PREVEND regression line
>
> > [!example]+ Python
> > ```python
> > import pandas as pd
> > import statsmodels.formula.api as smf
> >
> > prevend = pd.read_csv("../data/prevend.samp.csv")
> >
> > model = smf.ols("RFFT ~ Age", data=prevend).fit()  # same formula syntax as R's lm()
> > print(model.params.round(2))
> > print(model.conf_int().round(2))      # 95% confidence intervals
> > print(f"R-squared = {model.rsquared:.3f}")
> >
> > # model.summary() prints everything at once, like summary(lm(...)) in R
> > ```
> >
> > Output:
> >
> > ```text
> > Intercept    137.55
> > Age           -1.26
> > dtype: float64
> >                 0       1
> > Intercept  127.69  147.41
> > Age         -1.44   -1.09
> > R-squared = 0.285
> > ```
>
> > [!example]- TypeScript
> > ```typescript
> > import jStat from "jstat";
> > import { mean, readCsv, sd, sum } from "./lib.ts";
> >
> > const prevend = readCsv("prevend.samp");
> > const x = prevend.map((r) => Number(r.Age));
> > const y = prevend.map((r) => Number(r.RFFT));
> > const n = x.length;
> > const [mx, my, sx, sy] = [mean(x), mean(y), sd(x), sd(y)];
> >
> > const r = sum(x.map((xi, i) => ((xi - mx) / sx) * ((y[i] - my) / sy))) / (n - 1);
> > const b1 = (sy / sx) * r;
> > const b0 = my - b1 * mx;
> > console.log(`RFFT = ${b0.toFixed(2)} + (${b1.toFixed(2)})(Age), R-squared = ${(r ** 2).toFixed(3)}`);
> >
> > const residualSd = Math.sqrt(sum(x.map((xi, i) => (y[i] - b0 - b1 * xi) ** 2)) / (n - 2));
> > const seSlope = residualSd / (sx * Math.sqrt(n - 1));
> > const margin = jStat.studentt.inv(0.975, n - 2) * seSlope;
> > console.log(`95% CI for the slope: (${(b1 - margin).toFixed(2)}, ${(b1 + margin).toFixed(2)})`);
> > ```
> >
> > Output:
> >
> > ```text
> > RFFT = 137.55 + (-1.26)(Age), R-squared = 0.285
> > 95% CI for the slope: (-1.44, -1.09)
> > ```
>
> > [!example]- Rust
> > ```rust
> > use biostat::{mean, read_csv, sd, t_dist};
> > use statrs::distribution::ContinuousCDF;
> >
> > fn main() {
> >     let rows = read_csv("prevend.samp");
> >     let column = |name: &str| -> Vec<f64> { rows.iter().map(|r| r[name].parse().unwrap()).collect() };
> >     let (x, y) = (column("Age"), column("RFFT"));
> >     let n = x.len() as f64;
> >     let (mx, my, sx, sy) = (mean(&x), mean(&y), sd(&x), sd(&y));
> >
> >     let r = x.iter().zip(&y).map(|(x, y)| (x - mx) / sx * (y - my) / sy).sum::<f64>() / (n - 1.0);
> >     let b1 = sy / sx * r;
> >     let b0 = my - b1 * mx;
> >     println!("RFFT = {b0:.2} + ({b1:.2})(Age), R-squared = {:.3}", r * r);
> >
> >     let rss: f64 = x.iter().zip(&y).map(|(x, y)| (y - b0 - b1 * x).powi(2)).sum();
> >     let se_slope = (rss / (n - 2.0)).sqrt() / (sx * (n - 1.0).sqrt());
> >     let margin = t_dist(n - 2.0).inverse_cdf(0.975) * se_slope;
> >     println!("95% CI for the slope: ({:.2}, {:.2})", b1 - margin, b1 + margin);
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > RFFT = 137.55 + (-1.26)(Age), R-squared = 0.285
> > 95% CI for the slope: (-1.44, -1.09)
> > ```
>
> File: `c06_simple_regression`. [Setup and helper code](11-code-setup.md)

|  | Age (yrs) | RFFT score |
| --- | --: | --: |
| mean | $\overline{x} = 54.82$ | $\overline{y} = 68.40$ |
| standard deviation | $s_x = 11.60$ | $s_y = 27.40$ |
|  | $r=-0.534$ |  |

**Figure 6.4:** Summary statistics for `age` and `RFFT` from `prevend.samp`. ^fig-6-4

> [!question] Guided practice 6.6
> [Figure 6.5](#^fig-6-5) shows the relationship between `height` and `weight` in a sample from the NHANES dataset introduced in [Chapter 1](01-introduction-to-data.md). Calculate the equation of the regression line given the summary statistics: $\overline{x} = 168.78, \overline{y} = 83.83, s_{x} = 10.29, s_{y} = 21.04, r = 0.410$.
>
> > [!success]- Answer
> > The equation of the line is $\widehat{weight} = -57.738 + 0.839(height)$, where height is in centimeters and weight is in kilograms.

![A plot of Height versus Weight in nhanes.samp.adult.500, with a least-squares regression line|378](images/nhanesheightweightregress.webp)

**Figure 6.5:** A plot of `Height` versus `Weight` in `nhanes.samp.adult.500`, with a least-squares regression line ^fig-6-5

> [!question] Guided practice 6.7
> Predict the weight in pounds for an adult who is 5 feet, 11 inches tall. 1 cm = .3937 in; 1 lb = 0.454 kg.
>
> > [!success]- Answer
> > 5 feet, 11 inches equals $71/.3937 = 180.34$ centimeters. From the regression equation, the predicted weight is $-57.738 + 0.839(180.34) = 93.567$ kilograms. In pounds, this weight is $93.567/0.454 = 206.280$.

## 6.3 Interpreting a linear model

A least squares regression line functions as a statistical model that can be used to estimate the relationship between an explanatory and response variable. While the calculations for constructing a regression line are relatively simple, interpreting the linear model is not always straightforward. In addition to discussing the mathematical interpretation of model parameters, this section also addresses methods for assessing whether a linear model is an appropriate choice, interpreting categorical predictors, and identifying outliers.

The slope parameter of the regression line specifies how much the line rises (positive slope) or declines (negative slope) for one unit of change in the explanatory variable. In the PREVEND data, the line decreases by 1.26 points for every increase of 1 year. However, it is important to clarify that RFFT score *tends* to decrease as age increases, with *average* RFFT score decreasing by 1.26 points for each additional year of age. As visible from the scatter of the data around the line, the line does not perfectly predict RFFT score from age; if this were the case, all the data would fall exactly on the line.

When interpreting the slope parameter, it is also necessary to avoid phrasing indicative of a causal relationship, since the line describes an association from data collected in an observational study. From these data, it is not possible to conclude that increased age causes a decline in cognitive function.[^6]

Mathematically, the intercept on the vertical axis is a predicted value on the line when the explanatory variable has value 0. In biological or medical examples, 0 is rarely a meaningful value of the explanatory variable. For example, in the PREVEND data, the linear model predicts a score of 137.55 when age is 0—however, it is nonsensical to predict an RFFT score for a newborn infant.

In fact, least squares lines should never be used to extrapolate values outside the range of observed values. Since the PREVEND data only includes participants between ages 36 and 81, it should not be used to predict RFFT scores for people outside that age range. The nature of a relationship may change for very small or very large values of the explanatory variable; for example, if participants between ages 15 and 25 were studied, a different relationship between age and RFFT scores might be observed. Even making predictions for values of the explanatory variable slightly larger than the minimum or slightly smaller than the maximum can be dangerous, since in many datasets, observations near the minimum or maximum values (of the explanatory variable) are sparse.

Linear models are useful tools for summarizing a relationship between two variables, but it is important to be cautious about making potentially misleading claims based on a regression line. The following subsection discusses two commonly used approaches for examining whether a linear model can reasonably be applied to a dataset.

### 6.3.1 Checking residuals from a linear model

Recall that there are four assumptions that must be met for a linear model to be considered reasonable: linearity, constant variability, independent observations, normally distributed residuals. In the PREVEND data, the relationship between RFFT score and age appears approximately linear, and it is reasonable to assume that the data points are independent. To check the assumptions of constant variability around the line and normality of the residuals, it is helpful to consult residual plots and normal probability plots ([Section 3.3.7](03-distributions-of-random-variables.md#3.3.7%20Evaluating%20the%20normal%20approximation)).[^7]

#### Examining patterns in residuals

There are a variety of residual plots used to check the fit of a least squares line. The plots shown in this text are scatterplots in which the residuals are plotted on the vertical axis against predicted values from the model on the horizontal axis. Other residual plots may instead show values of the explanatory variable or the observed response variable on the horizontal axis. When a least squares line fits data very well, the residuals should scatter about the horizontal line $y = 0$ with no apparent pattern.

[Figure 6.6](#^fig-6-6) shows three residual plots from simulated data; the plots on the left show data plotted with the least squares regression line, and the plots on the right show residuals on the $y$-axis and predicted values on the $x$-axis. A linear model is a particularly good fit for the data in the first row, where the residual plot shows random scatter above and below the horizontal line. In the second row, the original data cycles below and above the regression line; this nonlinear pattern is more evident in the residual plot. In the last row, the variability of the residuals is not constant; the residuals are slightly more variable for larger predicted values.

![Sample data with their best fitting lines (left) and their corresponding residual plots (right).|421](images/samplelinesandresplots.webp)

**Figure 6.6:** Sample data with their best fitting lines (left) and their corresponding residual plots (right). ^fig-6-6

[Figure 6.7](#^fig-6-7) shows a residual plot from the estimated linear model $\widehat{\text{RFFT}} = 137.55 - 1.26(\text{age})$. While the residuals show scatter around the line, there is less variability for lower predicted RFFT scores. A data analyst might still decide to use the linear model, with the knowledge that predictions of high RFFT scores may not be as accurate as for lower scores. Reading a residual plot critically can reveal weaknesses about a linear model that should be taken into account when interpreting model results. More advanced regression methods beyond the scope of this text may be more suitable for these data.

![Residual plot for the model in Figure 6.3 using prevend.samp.|567](images/prevendresidplot.webp)

**Figure 6.7:** Residual plot for the model in [Figure 6.3](#^fig-6-3) using `prevend.samp`. ^fig-6-7

> [!example] Example 6.8
> **Question.** [Figure 6.8](#^fig-6-8) shows a residual plot for the model predicting weight from height using the sample of 500 adults from the NHANES data, `nhanes.samp.adult.500`. Assess whether the constant variability assumption holds for the linear model.
>
> **Answer.**
>
> The residuals above the line are more variable, taking on more extreme values than those below the line. Larger than expected residuals imply that there are many large weights that are under-predicted; in other words, the model is less accurate at predicting relatively large weights.

![A residual plot from the linear model for height versus weight in nhanes.samp.adult.500.|425](images/nhanesheightweightresidualplot.webp)

**Figure 6.8:** A residual plot from the linear model for height versus weight in `nhanes.samp.adult.500`. ^fig-6-8

#### Checking normality of the residuals

The normal probability plot, introduced in [Section 3.3.7](03-distributions-of-random-variables.md#3.3.7%20Evaluating%20the%20normal%20approximation), is best suited for checking normality of the residuals, since normality can be difficult to assess using histograms alone. [Figure 6.9](#^fig-6-9) shows both the histogram and normal probability plot of the residuals after fitting a least squares regression to the age versus RFFT data.

![A histogram and normal probability plot of the residuals from the linear model for RFFT versus Age in prevend.samp.|499](images/prevendresidnormplot.webp)

**Figure 6.9:** A histogram and normal probability plot of the residuals from the linear model for RFFT versus Age in `prevend.samp`. ^fig-6-9

The normal probability plot shows that the residuals are nearly normally distributed, with only slight deviations from normality in the left and right tails.

> [!question] Guided practice 6.9
> [Figure 6.10](#^fig-6-10) shows a histogram and normal probability plot for the linear model to predict weight from height in `nhanes.samp.adult.500`. Evaluate the normality of the residuals.
>
> > [!success]- Answer
> > The data are roughly normal, but there are deviations from normality in the tails, particularly the upper tail. There are some relatively large observations, which is evident from the residual plot shown in [Figure 6.8](#^fig-6-8).

![A histogram and normal probability plot of the residuals from the linear model for height versus weight in nhanes.samp.adult.50|504](images/nhanesheightweightresiduals.webp)

**Figure 6.10:** A histogram and normal probability plot of the residuals from the linear model for height versus weight in `nhanes.samp.adult.500`. ^fig-6-10

### 6.3.2 Using $R^2$ to describe the strength of a fit

The correlation coefficient $r$ measures the strength of the linear relationship between two variables. However, it is more common to measure the strength of a linear fit using $r^2$, which is commonly written as $R^2$ in the context of regression.[^8]

The quantity $R^2$ describes the amount of variation in the response that is explained by the least squares line. While $R^2$ can be easily calculated by simply squaring the correlation coefficient, it is easier to understand the interpretation of $R^2$ by using an alternative formula:

$$
R^{2} = \dfrac{\text{variance of predicted }{y}\text{-values}}{\text{variance of observed }{y}\text{-values}}.
$$

It is possible to show that $R^2$ can also be written

$$
R^{2} = \dfrac{s^{2}_{y} - s_{\text{residuals}}^2}{s^{2}_{y}}.
$$

In the linear model predicting RFFT scores from age, the predicted values on the least squares line are the values of RFFT that are ’explained’ by the linear model. The variability of the residuals about the line represents the remaining variability after the prediction; i.e., the variability unexplained by the model. For example, if a linear model perfectly captured all the data, then the variance of the predicted $y$-values would be equal to the variance of the observed $y$-values, resulting in $R^2 = 1$. In the linear model for $\widehat{RFFT}$, the proportion of variability explained is

$$
R^{2} = \dfrac{s^{2}_{RFFT} - s_{\text{residuals}}^2}{s^{2}_{RFFT}} = \dfrac{750.52 - 536.62}{750.52} = \dfrac{213.90}{750.52} = 0.285,
$$

about 29%. This is equal to the square of the correlation coefficient, $r^2 = -0.534^{2} = 0.285$.

Since $R^2$ in simple linear regression is simply the square of the correlation coefficient between the predictor and the response, it does not add a new tool to regression. It becomes much more useful in models with several predictors, where it has the same interpretation as the proportion of variability explained by a model but is no longer the square of any one of the correlation coefficients between the individual responses and the predictor. Those models are discussed in [Chapter 7](07-multiple-linear-regression.md).

> [!question] Guided practice 6.10
> In the NHANES data, the variance of `Weight` is $442.53$ $\text{kg}^2$ and the variance of the residuals is 368.1. What proportion of the variability in the data is explained by the model?
>
> > [!success]- Answer
> > About 16.8%: $\frac{s_{\text{weight}}^2 - s_{\text{residuals}}^2}{s_{\text{weight}}^2} = \frac{442.53 - 368.1}{442.53} = \frac{74.43}{442.53} = 0.168$

> [!question] Guided practice 6.11
> If a linear model has a very strong negative relationship with a correlation of -0.97, how much of the variation in the response is explained by the explanatory variable?
>
> > [!success]- Answer
> > About $R^2 = (-0.97)^2 = 0.94$ or 94% of the variation is explained by the linear model.

### 6.3.3 Categorical predictors with two levels

Although the response variable in linear regression is necessarily numerical, the predictor variable may be either numerical or categorical. This section explores the association between a country’s infant mortality rate and whether or not 50% of the population has access to adequate sanitation facilities.

The World Development Indicators (WDI) is a database of country-level variables (i.e., indicators) recording outcomes for a variety of topics, including economics, health, mortality, fertility, and education.[^9] The dataset `wdi.2011` contains a subset of variables on 165 countries from the year 2011.[^10] The infant mortality rate in a country is recorded as the number of deaths in the first year of life per 1,000 live births. Access to sanitation is recorded as the percentage of the population with adequate disposal facilities for human waste. Due to the availability of death certificates, infant mortality is measured reasonably accurately throughout the world. However, it is more difficult to obtain precise measurements of the percentage of a population with access to adequate sanitation facilities; instead, considering whether half the population has such access may be a more reliable measure. The analysis presented here is based on 163 of the 165 countries; the values for access to sanitation are missing for New Zealand and Turkmenistan.

[Figure 6.11(a)](#^fig-6-11) shows that infant mortality rates are highly right-skewed, with a relatively small number of countries having high infant mortality rates. In 13 countries, infant mortality rates are higher than 70 deaths per thousand live births. [Figure 6.11(b)](#^fig-6-11) shows infant mortality after a log transformation; the following analysis will use the more nearly symmetric transformed version of `inf.mortality`.

(a)

![(a) Histogram of infant mortality, measured in deaths per 1,000 live births in the first year of life. (b) Histogram of the log|329](images/wdihistreg.webp)

(b)

![(a) Histogram of infant mortality, measured in deaths per 1,000 live births in the first year of life. (b) Histogram of the log|320](images/wdihistlog.webp)

**Figure 6.11:** (a) Histogram of infant mortality, measured in deaths per 1,000 live births in the first year of life. (b) Histogram of the log-transformed infant mortality. ^fig-6-11

[Figure 6.12](#^fig-6-12) shows a scatterplot of log(`inf.mortality`) against the categorical variable for sanitation access, coded `1` if at least 50% of the population has access to adequate sanitation, and `0` otherwise. Since there are only two values of the predictor, the values of infant mortality are stacked above the two predictor values 0 and 1.[^11]

![Country-level infant mortality rates, divided into low access (x=0) and high access (x=1) to sanitation. The least squares regr|420](images/wdiplotb.webp)

**Figure 6.12:** Country-level infant mortality rates, divided into low access ($x=0$) and high access ($x=1$) to sanitation. The least squares regression line is also shown. ^fig-6-12

The least squares regression line has the form

$$
\begin{align*}
\widehat{\log(\texttt{inf.mortality})} = b_0 + b_1(\texttt{sanit.access}). \tag{6.12}
\end{align*}
$$

^eq-6-12

The estimated least squares regression line has intercept and slope parameters of 4.018 and -1.681, respectively. While the scatterplot appears unlike those for two numerical variables, the interpretation of the parameters remains unchanged. The slope, -1.681, is the estimated change in the logarithm of infant mortality when the categorical predictor changes from low access to sanitation facilities to high access. The intercept term 4.018 is the estimated log infant mortality for the set of countries where less than 50% of the population has access to adequate sanitation facilities (`sanit.access` = 0).

Using the model in [Equation 6.12](#^eq-6-12), the prediction equation can be written

$$
\widehat{\log(\texttt{inf.mortality})} = 4.018 -1.681(\texttt{sanit.access}).
$$

Exponentiating both sides of the equation yields

$$
\widehat{\texttt{inf.mortality}} = e^{4.018 -1.681(\texttt{sanit.access})}.
$$

When `sanit.access` = 0, the equation simplifies to $e^{4.018} = 55.590$ deaths among 1,000 live births; this is the estimated infant mortality rate in the countries with low access to sanitation facilities. When `sanit.access` = 1, the estimated infant mortality rate is $e^{4.018-1.681(1)}= e^{2.337} = 10.350$ deaths per 1,000 live births. The infant mortality rate drops by a factor of $0.186$; i.e., the mortality rate in the high access countries is approximately 20% of that in the low access countries.[^12]

> [!example] Example 6.13
> **Question.** Check the assumptions of constant variability around the regression line and normality of the residuals in the model for the relationship between the transformed infant mortality variable and access to sanitation variable. Residual plots are shown in [Figure 6.13](#^fig-6-13).
>
> **Answer.**
>
> While the normal probability plot does show that the residuals are approximately normally distributed, the residual plot reveals that variability is far from constant around the two predictors. Another method for assessing the relationship between the two groups is advisable; this is discussed further in [Section 6.4](#6.4%20Statistical%20inference%20with%20regression).

^eq-6-13

(a)

![(a) Residual plot of log(inf.mortality) and sanit.access. (b) Histogram and normal probability plot of the residuals.|341](images/wdiresidualplot.webp)

(b)

![(a) Residual plot of log(inf.mortality) and sanit.access. (b) Histogram and normal probability plot of the residuals.|346](images/wdiresidnormplot.webp)

**Figure 6.13:** (a) Residual plot of `log(inf.mortality)` and `sanit.access`. (b) Histogram and normal probability plot of the residuals. ^fig-6-13

### 6.3.4 Outliers in regression

Depending on their position, data points in a scatterplot have varying degrees of contribution to the estimated parameters of a regression line. Points that are at particularly low or high values of the predictor ($x$) variable are said to have **high leverage**, and have a large influence on the estimated intercept and slope of the regression line; observations with $x$ values closer to the center of the distribution of $x$ do not have a large effect on the slope.

A data point in a scatterplot is considered an **outlier in regression** if its value for the response ($y$) variable does not follow the general linear trend in the data. Outliers that sit at extreme values of the predictor variable (i.e., have high leverage) have the potential to contribute disproportionately to the estimated parameters of a regression line. If an observation does have a strong effect on the estimates of the line, such that estimates change substantially when the point is omitted, the observation is **influential**. These terms are formally defined in advanced regression courses.

This section examines the relationship between infant mortality and number of doctors, using data for each state and the District of Columbia.[^13] Infant mortality is measured as the number of infant deaths in the first year of life per 1,000 live births, and number of doctors is recorded as number of doctors per 100,000 members of the population. [Figure 6.14](#^fig-6-14) shows scatterplots with infant mortality on the $y$-axis and number of doctors on the $x$-axis.

One point in [Figure 6.14(a)](#^fig-6-14), marked in red, is clearly distant from the main cluster of points. This point corresponds to the District of Columbia, where there were approximately 807.2 doctors per 100,000 members of the population, and the infant mortality rate was 11.3 per 1,000 live births. Since 807.2 is a high value for the predictor variable, this observation has high leverage. It is also an outlier; the other points exhibit a downward sloping trend as the number of doctors increases, but this point, with an unusually high $y$-value paired with a high $x$-value, does not follow the trend.

[Figure 6.14(b)](#^fig-6-14) illustrates that the DC observation is influential. Not only does the observation simply change the numerical value of the slope parameter, it reverses the direction of the linear trend; the regression line fitted with the complete dataset has a positive slope, but the line re-fitted without the DC observation has a negative slope. The large number of doctors per population is due to the presence of several large medical centers in an area with a population that is much smaller than a typical state.

(a)

![(a) Plot including District of Columbia data point. (b) Plot without influential District of Columbia data point.|454](images/infmortus.webp)

(b)

![(a) Plot including District of Columbia data point. (b) Plot without influential District of Columbia data point.|454](images/infmortusnodc.webp)

**Figure 6.14:** (a) Plot including District of Columbia data point. (b) Plot without influential District of Columbia data point. ^fig-6-14

It seems natural to ask whether or not an influential point should be removed from a dataset, but that may not be the right question. Instead, it is usually more important to assess whether the influential point might be an error in the data, or whether it belongs in the dataset. In this case, the District of Columbia has certain characteristics that may make comparisons with other states inappropriate; this is one argument in favor of excluding the DC observation from the data.

Generally speaking, if an influential point arises from random sampling from a large population and is not a data error, it should be left in the dataset, since it probably represents a small subset of the population from which the data were sampled.

> [!question] Guided practice 6.14
> Once the influential DC point is removed, assess whether it is appropriate to use linear regression on these data by checking the four assumptions behind least squares regression: linearity, constant variability, independent observations, and approximate normality of the residuals. Refer to the residual plots shown in [Figure 6.15](#^fig-6-15).
>
> > [!success]- Answer
> > The scatterplot in [Figure 6.14(b)](#^fig-6-14) does not show any nonlinear trends. Similarly, [Figure 6.15(a)](#^fig-6-15) does not indicate any nonlinear trends or noticeable difference in the variability of the residuals, although it does show that there are relatively few observations for low values of predicted infant mortality. From [Figure 6.15(b)](#^fig-6-15), the residuals are approximately normally distributed. Infant mortality across the states reflects a complex mix of different levels of income, access to health care, and individual state initiatives in health care; these and other state-specific features probably act independently across the states, although there is some dependence from federal influence such as funding for pre-natal care. Overall, independence seems like a reasonable assumption.

^eq-6-14

(a)

![(a) Residual plot of inf.mortality and doctors. (b) Histogram and normal probability plot of the residuals.|341](images/infmortusresidualplot.webp)

(b)

![(a) Residual plot of inf.mortality and doctors. (b) Histogram and normal probability plot of the residuals.|346](images/infmortusresidnormplot.webp)

**Figure 6.15:** (a) Residual plot of `inf.mortality` and `doctors`. (b) Histogram and normal probability plot of the residuals. ^fig-6-15

## 6.4 Statistical inference with regression

The previous sections in this chapter have focused on linear regression as a tool for summarizing trends in data and making predictions. These numerical summaries are analogous to the methods discussed in [Chapter 1](01-introduction-to-data.md) for displaying and summarizing data. Regression is also used to make inferences about a population.

The same ideas covered in [Chapters 4](04-foundations-for-inference.md) and [5](05-inference-for-numerical-data.md) about using data from a sample to draw inferences about population parameters apply with regression. Previously, the goal was to draw inference about the population parameter $\mu$; in regression, the population parameter of interest is typically the slope parameter $\beta_1$. Inference about the intercept term is rare, and limited to the few problems where the vertical intercept has scientific meaning.[^14]

Inference in regression relies on the population linear model for the relationship between an explanatory variable $X$ and a response variable $Y$ given by

$$
\begin{align*}
Y = \beta_0 + \beta_1 X + \varepsilon, \tag{6.15}
\end{align*}
$$

^eq-6-15

where $\varepsilon$ is assumed to have a normal distribution with mean 0 and standard deviation $\sigma$ ($\varepsilon \sim N(0, \sigma)$). This population model specifies that a response $Y$ has value $\beta_0 + \beta_1 X$ plus a random term that pushes $Y$ symmetrically above or below the value specified by the line.[^15]

The set of ordered pairs $(x_i,y_i)$ used when fitting a least squares regression line are assumed to have been sampled from a population in which the relationship between the explanatory and response variables follows [Equation 6.15](#^eq-6-15). Under this assumption, the slope and intercept values of the least squares regression line, $b_0$ and $b_1$, are estimates of the population parameters $\beta_0$ and $\beta_1$; $b_0$ and $b_1$ have sampling distributions, just as $\overline{X}$ does when thought of as an estimate of a population mean $\mu$. A more advanced treatment of regression would demonstrate that the sampling distribution of $b_1$ is normal with mean $E(b_1) = \beta_1$ and standard deviation

$$
\sigma_{b_1} = \frac{\sigma}{\sqrt{\sum(x_i -\overline{x})^2}}.
$$

The sampling distribution of $b_0$ has mean $E(b_0) = \beta_0$ and standard deviation

$$
\sigma_{b_0} = \sigma \sqrt{\frac{1}{n} + \frac{\overline{x}^2}{\sum(x_i - \overline{x})^2}}.
$$

In both of these expressions, $\sigma$ is the standard deviation of $\varepsilon$.

Hypothesis tests and confidence intervals for regression parameters have the same basic form as tests and intervals about population means. The test statistic for a null hypothesis $H_0: \beta_1 = \beta^0_1$ about a slope parameter is

$$
t = \frac{b_1 - \beta^0_1}{\text{s.e.}(b_1)},
$$

where the formula for $\text{s.e.}(b_1)$ is given below. In this setting, $t$ has a $t$-distribution with $n - 2$ degrees of freedom, where $n$ is the number of ordered pairs used to estimate the least squares line.

Typically, hypothesis testing in regression involves tests of whether the $x$ and $y$ variables are associated; in other words, whether the slope is significantly different from 0. In these settings, the null hypothesis is that there is no association between the explanatory and response variables, or $H_0: \beta_1 = 0 = \beta^0_1$, in which case

$$
t = \frac{b_1}{\text{s.e.}(b_1)}.
$$

The hypothesis is rejected in favor of the two-sided alternative $H_A: \beta_1 \neq 0$ with significance level $\alpha$ when $|t| \ge t^\star_{\text{df}}$, where $t^\star_{\text{df}}$ is the point on a $t$-distribution with $n-2$ degrees of freedom that has $\alpha/2$ area to its right (i.e., when $p \leq \alpha$).

A two-sided confidence interval for $\beta_1$ is given by

$$
b_1 \pm \text{s.e.}(b_1) \times t^\star_{\text{df}}.
$$

Tests for one-sided alternatives and one-sided confidence intervals make the usual adjustments to the rejection rule and confidence interval, and $p$-values are interpreted just as in Chapters 4 and 5.

#### Formulas for calculating standard errors

Statistical software is typically used to obtain $t$-statistics and $p$-values for inference with regression, since using the formulas for calculating standard error can be cumbersome.

The standard errors of $b_0$ and $b_1$ used in confidence intervals and hypothesis tests replace $\sigma$ with $s$, the standard deviation of the residuals from a fitted line. Formally,

$$
\begin{align*}
s = \sqrt{\frac{\sum e^{2}_{i}}{n-2}} =  \sqrt{\frac{\sum (y_{i}-\hat{y}_{i})^{2}}{n-2}}. \tag{6.16}
\end{align*}
$$

^eq-6-16

The term $s^2$ is often called the mean squared error from the regression, and $s$ the root mean squared error.

The two standard errors are

$$
\text{s.e.}(b_1) = \frac{s}{\sqrt{\sum(x_i -\overline{x})^2}}  \qquad \text{and} \qquad \text{s.e.}(b_0) = s \sqrt{\frac{1}{n} + \frac{\overline{x}^2}
    {\sum(x_i - \overline{x})^2}}.
$$

> [!example] Example 6.17
> **Question.** Is there evidence of a significant association between number of doctors per 100,000 members of the population in a state and infant mortality rate?
>
> The numerical output that R returns is shown in [Figure 6.16](#^fig-6-16).[^16]
>
> **Answer.**
>
> The question implies that the District of Columbia should not be included in the analysis. The assumptions for applying a least squares regression have been verified in [Exercise 6.14](#^eq-6-14). Whenever possible, formal inference should be preceded by a check of the assumptions for regression.
>
> The null and alternative hypotheses are $H_0:\beta_1 = 0$ and $H_A:\beta_1 \neq 0.$
>
> The estimated slope of the least squares line is -0.0068, with standard error 0.0028. The $t$-statistic equals -2.40, and the probability that the absolute value of a $t$-statistic with $50-2=48$ degrees of freedom is smaller than $-2.40$ or larger than $2.40$ is 0.021.
>
> Since $p = 0.021 < 0.05$, the data support the alternative hypothesis that the number of physicians is associated with infant mortality at the 0.05 significance level. The sign of the slope implies that the association is negative; states with more doctors tend to have lower rates of infant mortality.

|  | Estimate | Std. Error | t value | Pr($>$ $\vert$t$\vert$) |
| --: | --: | --: | --: | --: |
| (Intercept) | 8.5991 | 0.7603 | 11.31 | 0.0000 |
| Doctors Per 100,000 | -0.0068 | 0.0028 | -2.40 | 0.0206 |

**Figure 6.16:** Summary of regression output from R for the model predicting infant mortality from number of doctors, using the `census.2010` dataset. ^fig-6-16

Care should be taken in interpreting the above results. The $R^2$ for the model is 0.107; the model explains only about 10% of the state-to-state variability in infant mortality, which suggests there are several other factors affecting infant mortality that are not accounted for in the model.[^17] Additionally, an important implicit assumption being made in this example is that data from the year 2010 are representative; in other words, that the relationship between number of physicians and infant mortality is constant over time, and that the data from 2010 can be used to make inference about other years.

Note that it would be incorrect to make claims of causality from these data, such as stating that an additional 100 physicians (per 100,000 residents) would lead to a decrease of 0.68 in the infant mortality rate.

> [!question] Guided practice 6.18
> Calculate a 95% two-sided confidence interval for the slope parameter $\beta_{1}$ in the state-level infant mortality data.
>
> > [!success]- Answer
> > The $t^{\star}$ value for a $t$-distribution with 48 degrees of freedom is 2.01, and the standard error of $b_1$ is 0.0028. The 95% confidence interval is $-0.0068 \pm 2.01(0.0028)$ = (-0.0124, -0.0012).

#### Connection to two-group hypothesis testing

Conducting a regression analysis with a numerical response variable and a categorical predictor with two levels is analogous to conducting a two-group hypothesis test.

For example, [Section 6.3.3](#6.3.3%20Categorical%20predictors%20with%20two%20levels) shows a regression model that compares the average infant mortality rate in countries with low access to sanitation facilities versus high access.[^18] In other words, the purpose of the analysis is to compare mean infant mortality rate between the two groups: countries with low access versus countries with high access. Recall that the slope parameter $b_1$ is the difference between the means of log(mortality rate). A test of the null hypothesis $H_0: \beta_1 = 0$ in the context of a categorical predictor with two levels is a test of whether the two means are different, just as for the two-group null hypothesis, $H_0: \mu_1 = \mu_2$.

When the pooled standard deviation assumption ([Section 5.3.5](05-inference-for-numerical-data.md#5.3.5%20Pooled%20standard%20deviation%20estimate)) is used, the $t$-statistic and $p$-value from a two-group hypothesis test are equivalent to that returned from a regression model.

[Figure 6.17](#^fig-6-17) shows the R output from a regression model in the `wdi.2011` data, in which `sanit.access` = 1 for countries where at least 50% of the population has access to adequate sanitation and 0 otherwise. The abbreviated R output from two-group $t$-tests are shown in [Figure 6.18](#^fig-6-18). The version of the $t$-test that does not assume equal standard deviations and uses non-integer degrees of freedom is often referred to as the Welch test.

|  | Estimate | Std. Error | t value | Pr($>$ $\vert$t$\vert$) |
| --: | --: | --: | --: | --: |
| (Intercept) | 4.0184 | 0.1100 | 36.52 | \< 0.001 |
| High Access | -1.6806 | 0.1322 | -12.72 | 0.001 |

**Figure 6.17:** Regression of log(infant mortality) versus sanitation access. ^fig-6-17

| Test | df | t value | Pr(>\|t\|) |
| --- | --- | --- | --- |
| Two-group $t$-test | 161 | 12.72 | $< 0.001$ |
| Welch two-group $t$-test | 155.82 | 17.36 | $< 0.001$ |

**Figure 6.18:** Results from the independent two-group $t$-test, under differing assumptions about standard deviations between groups, for mean log(infant mortality) between sanitation access groups. ^fig-6-18

> [!tip]- Code: The t-test and regression give the same answer
>
> > [!example]+ Python
> > ```python
> > import numpy as np
> > import pandas as pd
> > import statsmodels.formula.api as smf
> > from scipy.stats import ttest_ind
> >
> > wdi = pd.read_csv("../data/wdi.2011.csv").dropna(subset=["sanit.access.num"])
> > wdi["log_mort"] = np.log(wdi["inf.mort"])
> > wdi["high_access"] = wdi["sanit.access.num"]
> >
> > low = wdi.loc[wdi["high_access"] == 0, "log_mort"]
> > high = wdi.loc[wdi["high_access"] == 1, "log_mort"]
> >
> > pooled = ttest_ind(low, high)
> > welch = ttest_ind(low, high, equal_var=False)
> > slope_t = smf.ols("log_mort ~ high_access", data=wdi).fit().tvalues["high_access"]
> >
> > print(f"two-group t-test: t = {pooled.statistic:.2f}, df = {pooled.df:.0f}")
> > print(f"Welch t-test:     t = {welch.statistic:.2f}, df = {welch.df:.2f}")
> > print(f"regression slope: t = {slope_t:.2f}")
> > ```
> >
> > Output:
> >
> > ```text
> > two-group t-test: t = 12.72, df = 161
> > Welch t-test:     t = 17.36, df = 155.82
> > regression slope: t = -12.72
> > ```
>
> > [!example]- TypeScript
> > ```typescript
> > import { mean, ols, readCsv, variance } from "./lib.ts";
> >
> > const wdi = readCsv("wdi.2011")
> >   .filter((r) => r["sanit.access.num"] !== "")
> >   .map((r) => ({ high: Number(r["sanit.access.num"]), y: Math.log(Number(r["inf.mort"])) }));
> > const low = wdi.filter((r) => r.high === 0).map((r) => r.y);
> > const high = wdi.filter((r) => r.high === 1).map((r) => r.y);
> >
> > const diff = mean(low) - mean(high);
> > const [n1, n2] = [low.length, high.length];
> > const [v1, v2] = [variance(low), variance(high)];
> >
> > const pooledVar = ((n1 - 1) * v1 + (n2 - 1) * v2) / (n1 + n2 - 2);
> > console.log(`two-group t-test: t = ${(diff / Math.sqrt(pooledVar * (1 / n1 + 1 / n2))).toFixed(2)}, df = ${n1 + n2 - 2}`);
> >
> > const [a, b] = [v1 / n1, v2 / n2];
> > const df = (a + b) ** 2 / (a ** 2 / (n1 - 1) + b ** 2 / (n2 - 1));
> > console.log(`Welch t-test:     t = ${(diff / Math.sqrt(a + b)).toFixed(2)}, df = ${df.toFixed(2)}`);
> >
> > const fit = ols(wdi.map((r) => [1, r.high]), wdi.map((r) => r.y));
> > console.log(`regression slope: t = ${fit.t[1].toFixed(2)}`);
> > ```
> >
> > Output:
> >
> > ```text
> > two-group t-test: t = 12.72, df = 161
> > Welch t-test:     t = 17.36, df = 155.82
> > regression slope: t = -12.72
> > ```
>
> > [!example]- Rust
> > ```rust
> > use biostat::{mean, ols, read_csv, variance};
> >
> > fn main() {
> >     let (mut x, mut y) = (Vec::new(), Vec::new());
> >     let (mut low, mut high) = (Vec::new(), Vec::new());
> >     for row in read_csv("wdi.2011") {
> >         // Rows with a missing value fail to parse and are skipped
> >         let Ok(access) = row["sanit.access.num"].parse::<f64>() else { continue };
> >         let log_mort = row["inf.mort"].parse::<f64>().unwrap().ln();
> >         if access == 1.0 { high.push(log_mort) } else { low.push(log_mort) }
> >         x.push(vec![1.0, access]);
> >         y.push(log_mort);
> >     }
> >     let diff = mean(&low) - mean(&high);
> >     let (n1, n2) = (low.len() as f64, high.len() as f64);
> >     let (v1, v2) = (variance(&low), variance(&high));
> >
> >     let df = n1 + n2 - 2.0;
> >     let pooled = ((n1 - 1.0) * v1 + (n2 - 1.0) * v2) / df;
> >     println!("two-group t-test: t = {:.2}, df = {df}", diff / (pooled * (1.0 / n1 + 1.0 / n2)).sqrt());
> >
> >     let (a, b) = (v1 / n1, v2 / n2);
> >     let welch_df = (a + b).powi(2) / (a.powi(2) / (n1 - 1.0) + b.powi(2) / (n2 - 1.0));
> >     println!("Welch t-test:     t = {:.2}, df = {welch_df:.2}", diff / (a + b).sqrt());
> >
> >     println!("regression slope: t = {:.2}", ols(&x, &y).t[1]);
> > }
> > ```
> >
> > Output:
> >
> > ```text
> > two-group t-test: t = 12.72, df = 161
> > Welch t-test:     t = 17.36, df = 155.82
> > regression slope: t = -12.72
> > ```
>
> File: `c06_t_test_regression`. [Setup and helper code](11-code-setup.md)

The sign of the $t$-statistic differs because for the two-group test, the difference in mean log(infant mortality) was calculated by subtracting the mean in the high access group from the mean in the low access group; in the regression model, the negative sign reflects the reduction in mean log(infant mortality) when changing from low access to high access. Since the $t$-distribution is symmetric, the two-sided $p$-value is equal. In this case, $p$ is a small number less than 0.001, as calculated from a $t$-distribution with $163-2 = 161$ degrees of freedom (recall that 163 countries are represented in the dataset). The degrees of freedom for the pooled two-group test and linear regression are equivalent.

[Example 6.13](#^eq-6-13) showed that the constant variability assumption does not hold for these data. As a result, it might be advisable for a researcher interested in comparing the infant mortality rates between these two groups to conduct a two-group hypothesis test without using the pooled standard deviation assumption. Since this test uses a different formula for calculating the standard error of the difference in means, the $t$-statistic is different; additionally, the degrees of freedom are not equivalent. In this particular example, there is not a noticeable effect on the $p$-value.

## 6.5 Interval estimates with regression

[Section 6.4](#6.4%20Statistical%20inference%20with%20regression) introduced interval estimates for regression parameters, such as the population slope $\beta_1$. An estimated regression line can also be used to construct interval estimates for the regression line itself and to calculate prediction intervals for a new observation.

### 6.5.1 Confidence intervals

As initially discussed in [Section 6.2](#6.2%20Estimating%20a%20regression%20line%20using%20least%20squares), the estimated regression line for the association between RFFT score and age from the 500 individuals in `prevend.samp` is

$$
\widehat{\text{RFFT}} = 137.55 - 1.26(\text{age}).
$$

[Figure 6.19](#^fig-6-19) shows the summary output from R when the regression model is fit. R also provides the value of $R^2$ as 0.285 and the value of $s$, the estimated standard deviation of the residuals, as 23.2.

|  | Estimate | Std. Error | t value | Pr($>$ $\vert$t$\vert$) |
| --: | --: | --: | --: | --: |
| (Intercept) | 137.55 | 5.02 | 27.42 | 0.000 |
| Age | -1.26 | 0.09 | -14.09 | 0.000 |
| $df = 498$ |  |  |  |  |

**Figure 6.19:** Summary of regression output from R for the model predicting RFFT score from age, using the `prevend.samp` dataset. ^fig-6-19

A confidence interval for the slope parameter $\beta_1$ is centered at the point estimate $b_1$, with a width based on the standard error for the slope. For this model, the 95% confidence interval for age is $-1.26 \pm (1.96)(0.09) = (-1.44, -1.09)$ years.[^19] With 95% confidence, each additional year of age is associated with between a 1.1 and 1.4 point lower RFFT score.

A confidence interval can also be calculated for a specific point on a least squares line. Consider a specific value of the predictor variable, $x^*$, such as 60 years of age. At age 60 years, the predicted value of RFFT score is $137.55 - 1.26(60) = 61.95$ points. The fitted line suggests that individuals from this population who are 60 years of age score, on average, about 62 points on the RFFT. Each point on the estimated regression line represents the predicted average RFFT score for a certain age.

More generally, the population model for a regression line is $E(Y|x) = \beta_0 + \beta_1 x$, and at a value $x^*$ of the predictor $x$, the fitted regression line

$$
\widehat{E(Y|x^*)} = b_0 + b_1 x^*
$$

estimates the mean of $Y$ for members of the population with predictor value $x^*$.

Thus, each point on a fitted regression line represents a point estimate for $E(Y|x^*)$. The corresponding interval estimate for $E(Y|x^*)$ measures the uncertainty in the estimated mean of $Y$ at predictor value $x^*$, just as how an interval estimate for the population slope $\beta_1$ represents the uncertainty around $b_1$.

The confidence interval for $E(Y|x^*)$ is computed using the standard error of the estimated mean of the regression model at a value of the predictor:

$$
\text{s.e.}(\widehat{E(Y|x^*)}) = \sqrt{s^2 \left( \frac{1}{n} + \dfrac{(x^*-\overline{x})^2}{\sum(x_i-\overline{x})^2}\right)} = s\sqrt{\frac{1}{n} + \dfrac{(x^*-\overline{x})^2}{\sum(x_i-\overline{x})^2}}.
$$

In this expression, $s$ is given by [Equation 6.16](#^eq-6-16), the usual estimate of $\sigma$, the standard deviation of the error term $\epsilon$ in the population linear model $Y = \beta_0 + \beta_1X + \epsilon$.

The standard error of an estimated mean in regression is rarely calculated by hand; with all but the smallest datasets, the calculations are long and best left to software. When necessary, it can be calculated from basic features of the data and summary statistics.

Consider computing a 95% confidence interval for $E(RFFT|age = 60)$.

- The sample size is $n = 500$.
- $s = 23.2$ appears in the regression output.
- The sample mean $\overline{x}$ of the predictor is $\overline{age} = 54.8$ years.
- $(x^* - \overline{x})^2$ is the squared distance between the predictor value of interest and the sample mean of the predictors: $(60 - 54.8)^2 = 27.04$.
- The sum $\sum(x_i-\overline{x})^2$ is the numerator in the calculation of the variance of the predictor, and equals $(n - 1)\text{Var}(x) = (499)(134.4445) = 67,088$.

Using these values, the standard error of the estimated mean RFFT score at age 60 is

$$
\text{s.e.}(\widehat{E(RFFT|age = 60)}) = 23.2 \sqrt{\frac{1}{500} + \frac{27.04}{67,088}} = 1.14.
$$

Thus, a 95% confidence interval for the estimated mean is $61.95 \pm (1.96)(1.14) = (59.72, 64.18)$ points. With 95% confidence, the interval (59.72, 64.18) points contains the average RFFT score of a 60-year-old individual.

It is also possible to calculate approximate confidence intervals for the estimated mean at a specific value of a predictor. When $x^* = \overline{x}$, the second term in the square root will be 0, and the standard error of the estimated mean at the average value $\overline{x}$ will have the simple form $s/\sqrt{n}$. For values close to $\overline{x}$, approximating the standard error as $s/\sqrt{n}$ is often sufficient. In the PREVEND data, 60 years is reasonably close to the average age 54.8 years, and the approximate value of the standard error is $23.2/\sqrt{500} = 1.03$. For values $x^*$ that are more distant from the mean, the second term in the square root cannot be reasonably ignored.

The approximate form of the standard error for the mean at a predictor value, $s/\sqrt{n}$, makes it easier to see that for large $n$, the standard error approaches 0; thus, the confidence interval narrows as sample size increases, allowing the estimates to become more precise. This behavior is identical to the confidence interval for a simple mean, as one would expect. It is possible to show algebraically that the confidence intervals at any value of the predictor become increasingly narrow as the sample size increases.

### 6.5.2 Prediction intervals

After fitting a regression line, a **prediction interval** is used to estimate a range of values for a new observation of the response variable $Y$ with predictor value $x^*$; that is, an observation not in the data used to estimate the line. The point estimate $\widehat{Y|x^*} = b_0 + b_1x^*$ is the same as $\widehat{E(Y|x^*)}$, but the corresponding interval estimate is wider than a confidence interval for the mean.

The width of the interval reflects both the uncertainty in the estimate of the mean, $\widehat{E(Y|x^*)}$, and the inherent variability of the response variable. The standard error for a predicted value $\widehat{Y|x^*}$ at predictor $x^*$ is

$$
\text{s.e.}(\widehat{Y|x^*}) = \sqrt{s^2 + s^2\left(\frac{1}{n} + \dfrac{(x^*-\overline{x})^2}{\sum(x_i-\overline{x})^2}\right)} = s\sqrt{1 + \frac{1}{n} + \dfrac{(x^*-\overline{x})^2}{\sum(x_i-\overline{x})^2}}.
$$

The increased variability when estimating $Y|x^*$ versus $E(Y|x^*)$ is accounted for by the additional $s^2$ term inside the square root.

The standard error for a prediction can also be calculated from summary statistics; the calculation is similar to that for the standard error for a mean. From the values of the summary statistics,

$$
\begin{align*}
\text{s.e.}(\widehat{RFFT|age = 60}) = 23.2 \sqrt{1 +  \frac{1}{500} + \frac{27.04}{67,088}} = 23.23.
\end{align*}
$$

The 95% prediction interval is $61.95 \pm (1.96)(23.23) = (16.42, 107.68)$ points. These data and the model suggest that with 95% confidence, a newly selected 60-year-old will score between 16 and 108 points on the RFFT. This interval is wider than the confidence interval for the mean RFFT score (at age 60 years).

Just as with confidence intervals, an approximate prediction interval for a predictor near the average of the predictors can be constructed by considering the case when $x^* = \overline{x}$ and the standard error reduces to $s\sqrt{1 + 1/n}$. This approximate standard error shows why prediction intervals are wider than confidence intervals and do not become narrower as sample size increases. For large sample sizes, the term $1/n$ is close to 0, and the standard error is close to $s$, the standard deviation of the residuals about the line. Even when the mean is estimated perfectly, a prediction interval will reflect the variability in the data (specifically, the variability in the response variable).

![A scatterplot showing RFFT versus age, with the regression line in blue. The confidence intervals are marked by solid red lines|550](images/prevendpredictionintervalssimpleregression.webp)

**Figure 6.20:** A scatterplot showing RFFT versus age, with the regression line in blue. The confidence intervals are marked by solid red lines, while the prediction intervals are shown in dashed red lines. ^fig-6-20

[Figure 6.20](#^fig-6-20) visually demonstrates confidence intervals and prediction intervals in the PREVEND example; the regression line is shown in blue, while the 95% confidence intervals and prediction intervals for each value of age are shown in red. At any value of age, the width of the interval estimate at that value is represented by the vertical distance between the two red lines. For example, the width of the confidence interval at age 60 years is represented by the distance between the points (60, 59.72) and (60, 64.18); the solid red lines pass through the upper and lower confidence bounds calculated in the earlier example. Similarly, the dashed red lines that represent prediction intervals pass through (60, 16.42) and (60, 107.68), the 95% upper and lower bounds for the predicted RFFT score of a 60-year-old.

The plot shows how the confidence intervals are most narrow at the mean age, 54.8 years, and become wider at values of age further from the mean. The prediction intervals are always wider than the confidence intervals. While the mean can be estimated with relative precision along the regression line, prediction intervals reflect the scatter of RFFT scores about the line (which is directly related to the inherent variability of RFFT scores within the study participants). While larger sample sizes can lead to narrower confidence intervals, the width of the prediction intervals will remain essentially unchanged unless the sampling scheme is changed in a way that reduces the variability of the response. A sample of individuals restricted to ages 60 - 70 years, for example, would be expected to have less variable RFFT scores, which would allow for narrower prediction intervals.

The distinction between confidence and prediction intervals is important and often overlooked. A clinical practitioner interested in the expected outcomes of a test generally should rely on confidence intervals for the mean along a regression line. The PREVEND data suggest that 60 year olds will score on average about 62 points on the test, and the average score is between 59.7 points and 62.2 points. When the RFFT is administered to a new 60 year old, however, the likely range of responses will be between 16.4 and 107.7. The prediction interval is wide because the scores on the test are quite variable.

## 6.6 Notes

This chapter provides only an introduction to simple linear regression; the next chapter, [Chapter 7](07-multiple-linear-regression.md), expands on the principles of simple regression to models with more than one predictor variable.

When fitting a simple regression, be sure to visually assess whether the model is appropriate. Nonlinear trends or outliers are often obvious in a scatterplot with the least squares line plotted. If outliers are evident, the data source should be consulted when possible, since outliers may be indicative of errors in data collection. It is also important to consider whether observed outliers belong to the target population of inference, and assess whether the outliers should be included in the analysis.

There are several variants of residual plots used for model diagnostics. The ones shown in [Section 6.3.1](#6.3.1%20Checking%20residuals%20from%20a%20linear%20model), which plot the predicted values on the horizontal axis, easily generalize to settings with multiple predictors, since there is always a single predicted value even when there is more than one predictor. If the only model used is a simple regression, plotting residuals against predictor values may make it easier to identify a case with a notable residual. Additionally, data analysts will sometimes plot residuals against case number of the predictor, since runs of large or small residuals may indicate that adjacent cases are correlated.

The $R^2$ statistic is widely used in the social sciences, where the unexplained variability in the data is typically much larger than the variability captured or explained by a model. It is important to be aware of what information $R^2$ does and does not provide. Even though a model may have a low proportion of explained variability, regression coefficients in the model can still be highly statistically significant. The $R^2$ should not be interpreted as a measure of the quality of the fit of the model. It is possible for $R^2$ to be large even when the data do not show a linear relationship.

Linear regression models are often estimated after an investigator has noticed a linear relationship in data, and experienced investigators can often guess correctly that regression coefficients will be significant before calculating a $p$-value. Unlike with two-sample hypothesis tests, regression models are rarely specified in advance at the design stage. In practice, it is best to be skeptical about a small $p$-value in a regression setting, and wait to see whether the observed statistically significant relationship can be confirmed in an independent dataset. The issue of model validation and assessing whether results of a regression analysis will generalize to other datasets is often discussed at length in advanced courses.

In more advanced texts, substantial attention is devoted to the subtleties of fitting straight line models. For instance, there are strategies for adjusting an analysis when one or more of the assumptions for regression do not hold. There are also specific methods to numerically assess the leverage or influence that each observation has on a fitted model.

Lab 1 explores the relationship between cognitive function and age in adults by fitting and interpreting a straight line to these variables in the PREVEND dataset, in addition to discussing the statistical model for least squares regression and residual plots used to assess the assumptions for linear regression. The lab is a useful reminder that least squares regression is much more than the mechanics of finding a line that best fits a dataset. Lab 2 uses simulated data to explore the quantity $R^2$. Lab 3 explores the use of binary categorical predictor variables in regression and shows how two-sample $t$-tests can be calculated using linear regression, in addition to introducing inference in a regression context. Categorical predictor variables are common in medicine and the life sciences.

## 6.7 Exercises

### 6.7.1 Examining scatterplots

#### 6.1 Identify relationships, Part I

For each of the six plots, identify the strength of the relationship (e.g. weak, moderate, or strong) in the data and whether fitting a linear model would be reasonable.

![|219](images/identify-relationships-u.webp) ![|219](images/identify-relationships-lin-pos-strong.webp) ![|219](images/identify-relationships-lin-pos-weak.webp) ![|219](images/identify-relationships-n.webp) ![|219](images/identify-relationships-lin-neg-strong.webp) ![|219](images/identify-relationships-none.webp)

[Solution](09-exercise-solutions.md#Solution%206.1)

#### 6.2 Identify relationships, Part II

For each of the six plots, identify the strength of the relationship (e.g. weak, moderate, or strong) in the data and whether fitting a linear model would be reasonable.

![|219](images/identify-relationships-s.webp) ![|219](images/identify-relationships-hockey-stick.webp) ![|219](images/identify-relationships-pos-lin-strong.webp) ![|219](images/identify-relationships-pos-weak.webp) ![|219](images/identify-relationships-pos-weaker.webp) ![|219](images/identify-relationships-neg-lin-weak.webp)

### 6.7.2 Estimating a regression line using least squares

#### 6.3 Body measurements, Part I

Researchers studying anthropometry collected body girth measurements and skeletal diameter measurements, as well as age, weight, height and gender for 507 physically active individuals.[^20] The scatterplot below shows the relationship between height and shoulder girth (over deltoid muscles), both measured in centimeters.

- (a) Describe the relationship between shoulder girth and height.
- (b) How would the relationship change if shoulder girth was measured in inches while the units of height remained in centimeters?

$\:$  
![|716](images/body-measurements-height-shoulder-girth.webp)

[Solution](09-exercise-solutions.md#Solution%206.3)

#### 6.4 Body measurements, Part II

The scatterplot below shows the relationship between weight measured in kilograms and hip girth measured in centimeters from the data described in [Exercise 6.3](#6.3%20Body%20measurements,%20Part%20I).

- (a) Describe the relationship between hip girth and weight.
- (b) How would the relationship change if weight was measured in pounds while the units for hip girth remained in centimeters?

$\:$  
![|720](images/body-measurements-weight-hip-girth.webp)

#### 6.5 Over-under, Part I

Suppose we fit a regression line to predict the shelf life of an apple based on its weight. For a particular apple, we predict the shelf life to be 4.6 days. The apple’s residual is -0.6 days. Did we over or under estimate the shelf-life of the apple? Explain your reasoning.

[Solution](09-exercise-solutions.md#Solution%206.5)

#### 6.6 Over-under, Part II

Suppose we fit a regression line to predict the number of incidents of skin cancer per 1,000 people from the number of sunny days in a year. For a particular year, we predict the incidence of skin cancer to be 1.5 per 1,000 people, and the residual for this year is 0.5. Did we over or under estimate the incidence of skin cancer? Explain your reasoning.

#### 6.7 Murders and poverty, Part I

The following regression output is for predicting annual murders per million from percentage living in poverty in a random sample of 20 metropolitan areas.

|  | Estimate | Std. Error | t value | Pr($>$ $\vert$t$\vert$) |
| --: | --: | --: | --: | --: |
| (Intercept) | -29.901 | 7.789 | -3.839 | 0.001 |
| poverty% | 2.559 | 0.390 | 6.562 | 0.000 |

$s = 5.512 R^2 = 70.52\% R^2_{adj} = 68.89\%$

- (a) Write out the linear model.
- (b) Interpret the intercept.
- (c) Interpret the slope.
- (d) Calculate the correlation coefficient.

$\:$  
![|716](images/murders-poverty.webp)

[Solution](09-exercise-solutions.md#Solution%206.7)

#### 6.8 Cats, Part I

The following regression output is for predicting the heart weight (in g) of cats from their body weight (in kg). The coefficients are estimated using a dataset of 144 domestic cats.

|  | Estimate | Std. Error | t value | Pr($>$ $\vert$t$\vert$) |
| --: | --: | --: | --: | --: |
| (Intercept) | -0.357 | 0.692 | -0.515 | 0.607 |
| body wt | 4.034 | 0.250 | 16.119 | 0.000 |

$s = 1.452 R^2 = 64.66\% R^2_{adj} = 64.41\%$

- (a) Write out the linear model.
- (b) Interpret the intercept.
- (c) Interpret the slope.
- (d) Calculate the correlation coefficient.

$\:$  
![|716](images/cat-body-heart.webp)

#### 6.9 Age and RFFT score, Part I

A linear model fit to RFFT scores and age for 500 randomly sampled individuals from the PREVEND data has equation $\widehat{RFFT} = 137.55 - 1.26(Age)$.

- (a) Interpret the slope and intercept values in the context of the data; i.e., explain the linear model in terms that a non-statistician would understand. Comment on whether the intercept value has any interpretive meaning in this setting.
- (b) Based on the linear model, how much does RFFT score differ, on average, between an individual who is 60 years old versus an individual who is 50 years old?
- (c) According to the linear model, what is the average RFFT score for an individual who is 70 years old?
- (d) Examine [Figure 6.1](#^fig-6-1). Is it valid to use the linear model to estimate RFFT score for an individual who is 20 years old? Explain your answer.

[Solution](09-exercise-solutions.md#Solution%206.9)

#### 6.10 Guppies, Part I

Guppies are small, brightly colored tropical fish often seen in freshwater fish aquariums. A study was conducted in 147 male guppies to examine the relationship between coloration and heterozygosity; heterozygosity refers to the condition of having different alleles at a given genetic locus. The guppies were randomly sampled from a river in the wild.

In an initial stage of the study, researchers examined whether length and height are linearly associated. The mean length is 1261.21 cm, with standard deviation 95.62 cm. The mean height is 201.75 cm, with standard deviation 20.68. The correlation between length and height is 0.85.

- (a) From a visual inspection, does it seem like the line is a reasonable fit for the data?
- (b) Write the equation of the regression line for predicting length from height.
- (c) Estimate the predicted mean length of a guppy with height 180 cm.

$\:$  
![|720](images/guppies-length-height.webp)

### 6.7.3 Interpreting a linear model

#### 6.11 Visualize the residuals

The scatterplots shown below each have a superimposed regression line. If we were to construct a residual plot (residuals versus $x$) for each, describe what those plots would look like.

![|302](images/visualize-residuals-linear.webp) ![|302](images/visualize-residuals-fan-back.webp)

[Solution](09-exercise-solutions.md#Solution%206.11)

#### 6.12 Trends in the residuals

Shown below are two plots of residuals remaining after fitting a linear model to two different sets of data. Describe important features and determine if a linear model would be appropriate for these data. Explain your reasoning.

![|302](images/trends-in-residuals-fan.webp) ![|302](images/trends-in-residuals-log.webp)

#### 6.13 Guppies, Part II

[Exercise 6.10](#6.10%20Guppies,%20Part%20I) showed a plot of length versus height for 147 male guppies with a least squares regression line.

- (a) Identify two points that have relatively high leverage and discuss whether these points seem to be particularly influential.
- (b) Based on the plot, comment on whether it is appropriate to use $R^2$ as a metric for describing the strength of the model fit.
- (c) The $R^2$ for this model is 0.718. Interpret this value in the context of the data.

[Solution](09-exercise-solutions.md#Solution%206.13)

#### 6.14 Nutrition at Starbucks, Part I

The scatterplot below shows the relationship between the number of calories and amount of carbohydrates (in grams) Starbucks food menu items contain.[^21] Since Starbucks only lists the number of calories on the display items, we are interested in predicting the amount of carbs a menu item has based on its calorie content.

![|230](images/starbucks-cals-carbos.webp) ![|230](images/starbucks-cals-carbos-residuals.webp) ![|226](images/starbucks-cals-carbos-residuals-hist.webp)

- (a) Describe the relationship between number of calories and amount of carbohydrates (in grams) that Starbucks food menu items contain.
- (b) In this scenario, what are the explanatory and response variables?
- (c) Why might we want to fit a regression line to these data?
- (d) Do these data meet the conditions required for fitting a least squares line?

#### 6.15 Nutrition at Starbucks, Part II

[Exercise 6.14](#6.14%20Nutrition%20at%20Starbucks,%20Part%20I) introduced a data set on nutrition information on Starbucks food menu items. Based on the scatterplot and the residual plot provided, describe the relationship between the protein content and calories of these menu items, and determine if a simple linear model is appropriate to predict amount of protein from the number of calories.

![|418](images/starbucks-cals-protein.webp)

[Solution](09-exercise-solutions.md#Solution%206.15)

#### 6.16 Body measurements, Part III

[Exercise 6.3](#6.3%20Body%20measurements,%20Part%20I) introduces data on shoulder girth and height of a group of individuals. The mean shoulder girth is 107.20 cm with a standard deviation of 10.37 cm. The mean height is 171.14 cm with a standard deviation of 9.41 cm. The correlation between height and shoulder girth is 0.67.

- (a) Write the equation of the regression line for predicting height.
- (b) Interpret the slope and the intercept in this context.
- (c) Calculate $R^2$ of the regression line for predicting height from shoulder girth, and interpret it in the context of the application.
- (d) A randomly selected student from your class has a shoulder girth of 100 cm. Predict the height of this student using the model.
- (e) The student from part (d) is 160 cm tall. Calculate the residual, and explain what this residual means.
- (f) A one year old has a shoulder girth of 56 cm. Would it be appropriate to use this linear model to predict the height of this child?

#### 6.17 Outliers, Part I

Identify the outliers in the scatterplots shown below, and determine what type of outliers they are. Explain your reasoning.

![|225](images/outliers-1-influential.webp) ![|225](images/outliers-2-leverage.webp) ![|225](images/outliers-3-outlier.webp)

[Solution](09-exercise-solutions.md#Solution%206.17)

#### 6.18 Outliers, Part II

Identify the outliers in the scatterplots shown below and determine what type of outliers they are. Explain your reasoning.

![|225](images/outliers-1-influential-2.webp) ![|225](images/outliers-2-influential.webp) ![|225](images/outliers-3-outlier-2.webp)

#### 6.19 Guppies, Part III

The residual plots below are for the linear model fit in [Exercise 6.10](#6.10%20Guppies,%20Part%20I) predicting length from height for 147 male guppies.

![|341](images/guppies-resid.webp) ![|339](images/guppies-qq.webp)

- (a) From a plot of residual values versus predicted values, are the assumptions of linearity and constant variability satisfied? Explain your answer.
- (b) Is it reasonable to assume that the observations were independent, based on the description of the study? Explain your answer.
- (c) Are the residuals approximately normally distributed? Explain your answer.

[Solution](09-exercise-solutions.md#Solution%206.19)

#### 6.20 Guppies, Part IV

Multilocus heterozygosity (MLH) is reflective of genetic quality; according to sexual selection research, it is thought that sexual ornamentation functions as a visual indicator of fitness. By selecting males with features such as bright coloration, females can improve the chances of reproductive success.

Male guppies are covered in a mixture of colored spots; orange coloration is consistently preferred by females. Heterozygosity was assessed by genotyping 9 loci and calculating the proportion of loci that are heterozygous. The research question of interest is whether MLH and orange color are linearly associated.

![|229](images/guppies-orange-mlh.webp) ![|227](images/guppies-mlh-resid.webp) ![|226](images/guppies-mlh-qq.webp)

- (a) Based on the plot of MLH versus relative orange area, describe the nature of the association in language accessible to a general audience.
- (b) Comment on whether the assumptions of linearity and constant variability are reasonably met.
- (c) Comment on whether the residuals are approximately normally distributed.

#### 6.21 Diamond prices, Part II

[Exercise 5.24](05-inference-for-numerical-data.md#5.24%20Diamond%20prices,%20Part%20I) introduced data on the price of diamonds based on whether a diamond is 0.99 carats or 1 carat. Based on the summary statistics, write an estimated model equation predicting price from a binary indicator of carat weight. Be sure to clearly define the variables used in the model.

|  | 0.99 carats | 1 carat |
| --- | :-: | :-: |
| Mean | \$ 44.51 | \$ 56.81 |
| SD | \$ 13.32 | \$ 16.13 |
| n | 23 | 23 |

[Solution](09-exercise-solutions.md#Solution%206.21)

#### 6.22 Avian influenza, Part II

[Exercise 5.28](05-inference-for-numerical-data.md#5.28%20Avian%20influenza,%20Part%20I) introduced data from an analysis investigating whether hatch weights between transgenic and non-transgenic chicks differ.

|  | transgenic chicks (g) | non-transgenic chicks (g) |
| --- | :-: | :-: |
| $\bar{x}$ | 45.14 | 44.99 |
| $s$ | 3.32 | 4.57 |
| $n$ | 54 | 54 |

- (a) Write an estimated least squares regression line for a model predicting hatch weight from chick type, where non-transgenic chicks are the reference group; i.e., the group for which the binary predictor takes on value `0`.
- (b) Write an estimated least squares regression line for a model predicting hatch weight from chick type, where transgenic chicks are the reference group.

### 6.7.4 Statistical inference with regression

#### 6.23 Body measurements, Part IV

The scatterplot and least squares summary below show the relationship between weight measured in kilograms and height measured in centimeters of 507 physically active individuals.

![|720](images/body-measurements-weight-height.webp)

|  | Estimate | Std. Error | t value | Pr($>$ $\vert$t$\vert$) |
| --: | --: | --: | --: | --: |
| (Intercept) | -105.0113 | 7.5394 | -13.93 | 0.0000 |
| height | 1.0176 | 0.0440 | 23.13 | 0.0000 |

- (a) Describe the relationship between height and weight.
- (b) Write the equation of the regression line. Interpret the slope and intercept in context.
- (c) Do the data provide strong evidence that an increase in height is associated with an increase in weight? State the null and alternative hypotheses, report the p-value, and state your conclusion.
- (d) The correlation coefficient for height and weight is 0.72. Calculate $R^2$ and interpret it in context.

[Solution](09-exercise-solutions.md#Solution%206.23)

#### 6.24 Beer and blood alcohol content

Many people believe that gender, weight, drinking habits, and many other factors are much more important in predicting blood alcohol content (BAC) than simply considering the number of drinks a person consumed. Here we examine data from sixteen student volunteers at Ohio State University who each drank a randomly assigned number of cans of beer. These students were evenly divided between men and women, and they differed in weight and drinking habits. Thirty minutes later, a police officer measured their blood alcohol content (BAC) in grams of alcohol per deciliter of blood. [^22] The scatterplot and regression table summarize the findings.

![|716](images/beer-blood-alcohol.webp)

|  | Estimate | Std. Error | t value | Pr($>$ $\vert$t$\vert$) |
| --: | --: | --: | --: | --: |
| (Intercept) | -0.0127 | 0.0126 | -1.00 | 0.3320 |
| beers | 0.0180 | 0.0024 | 7.48 | 0.0000 |

- (a) Describe the relationship between the number of cans of beer and BAC.
- (b) Write the equation of the regression line. Interpret the slope and intercept in context.
- (c) Do the data provide strong evidence that drinking more cans of beer is associated with an increase in blood alcohol? State the null and alternative hypotheses, report the p-value, and state your conclusion.
- (d) The correlation coefficient for number of cans of beer and BAC is 0.89. Calculate $R^2$ and interpret it in context.
- (e) Suppose we visit a bar, ask people how many drinks they have had, and also take their BAC. Do you think the relationship between number of drinks and BAC would be as strong as the relationship found in the Ohio State study?

#### 6.25 Husbands and wives, Part I

The scatterplot below summarizes husbands’ and wives’ heights in a random sample of 170 married couples in Britain, where both partners’ ages are below 65 years. Summary output of the least squares fit for predicting wife’s height from husband’s height is also provided in the table.

![|716](images/husbands-wives-height-inf-2s.webp)

|  | Estimate | Std. Error | t value | Pr($>$ $\vert$t$\vert$) |
| --: | --: | --: | --: | --: |
| (Intercept) | 43.5755 | 4.6842 | 9.30 | 0.0000 |
| height\_ husband | 0.2863 | 0.0686 | 4.17 | 0.0000 |

- (a) Is there strong evidence that taller men marry taller women? State the hypotheses and include any information used to conduct the test.
- (b) Write the equation of the regression line for predicting wife’s height from husband’s height.
- (c) Interpret the slope and intercept in the context of the application.
- (d) Given that $R^2 = 0.09$, what is the correlation of heights in this data set?
- (e) You meet a married man from Britain who is 5’9" (69 inches). What would you predict his wife’s height to be? How reliable is this prediction?
- (f) You meet another married man from Britain who is 6’7" (79 inches). Would it be wise to use the same linear model to predict his wife’s height? Why or why not?
- (g) Is there statistically significant evidence of an association between husband height and wife height based on these data? Explain your answer.
- (h) Would you expect a 95% confidence interval for husband height to contain 0? Explain your answer.

[Solution](09-exercise-solutions.md#Solution%206.25)

#### 6.26 Helmets and lunches

The scatterplot shows the relationship between socioeconomic status measured as the percentage of children in a neighborhood receiving reduced-fee lunches at school (`lunch`) and the percentage of bike riders in the neighborhood wearing helmets (`helmet`). The average percentage of children receiving reduced-fee lunches is 30.8% with a standard deviation of 26.7% and the average percentage of bike riders wearing helmets is 38.8% with a standard deviation of 16.9%.

- (a) If the $R^2$ for the least-squares regression line for these data is $72\%$, what is the correlation between `lunch` and `helmet`?
- (b) Calculate the slope and intercept for the least-squares regression line for these data.
- (c) Interpret the intercept of the least-squares regression line in the context of the application.
- (d) Interpret the slope of the least-squares regression line in the context of the application.
- (e) What would the value of the residual be for a neighborhood where 40% of the children receive reduced-fee lunches and 40% of the bike riders wear helmets? Interpret the meaning of this residual in the context of the application.

$\:$  
![|719](images/helmet-lunch.webp)

#### 6.27 Husbands and wives, Part II

[Exercise 6.25](#6.25%20Husbands%20and%20wives,%20Part%20I) presents a scatterplot displaying the relationship between husbands’ and wives’ ages in a random sample of 170 married couples in Britain, where both partners’ ages are below 65 years. Given below is summary output of the least squares fit for predicting wife’s age from husband’s age.

![|716](images/husbands-wives-age.webp)

|  | Estimate | Std. Error | t value | Pr($>$ $\vert$t$\vert$) |
| --: | --: | --: | --: | --: |
| (Intercept) | 1.5740 | 1.1501 | 1.37 | 0.1730 |
| age\_ husband | 0.9112 | 0.0259 | 35.25 | 0.0000 |
| $df = 168$ |  |  |  |  |

- (a) We might wonder, is the age difference between husbands and wives consistent across ages? If this were the case, then the slope parameter would be $\beta_1 = 1$. Use the information above to evaluate if there is strong evidence that the difference in husband and wife ages differs for different ages.
- (b) Write the equation of the regression line for predicting wife’s age from husband’s age.
- (c) Interpret the slope and intercept in context.
- (d) Given that $R^2 = 0.88$, what is the correlation of ages in this data set?
- (e) You meet a married man from Britain who is 55 years old. What would you predict his wife’s age to be? How reliable is this prediction?
- (f) You meet another married man from Britain who is 85 years old. Would it be wise to use the same linear model to predict his wife’s age? Explain.

[Solution](09-exercise-solutions.md#Solution%206.27)

#### 6.28 Guppies, Part V

[Exercise 6.20](#6.20%20Guppies,%20Part%20IV) introduced a linear model for predicting relative orange area from proportion of loci that are heterozygous (MLH). Relative orange area refers to the percentage of the body that is orange (rather than a different color).

|  | Estimate | Std. Error | t value | Pr($>$ $\vert$t$\vert$) |
| --: | --: | --: | --: | --: |
| (Intercept) | 0.037 | 0.010 | 3.68 | 0.0033 |
| MLH | 0.051 | 0.018 | 2.77 | 0.0063 |
| $df = 145$ |  |  |  |  |

- (a) Write the estimated model equation.
- (b) What is the predicted mean relative orange area for a guppy that is heterozygous at 8 out of 9 loci?
- (c) Based on the linear model, how much does mean relative orange area differ between a guppy that is heterozygous at 2 loci versus 4 loci (out of 9 total)?
- (d) Conduct a hypothesis test to determine whether relative orange area is significantly associated with MLH. Do the results suggest that more elaborate sexual ornaments are associated with increased heterozygosity? Explain.
- (e) Compute and interpret a 95% confidence interval for the slope parameter $\beta_1$.

#### 6.29 Age and RFFT score, Part II

The following regression output is for predicting RFFT score of 500 randomly sampled individuals from the PREVEND data based on age (years).

|  | Estimate | Std. Error | t value | Pr($>$ $\vert$t$\vert$) |
| --: | --: | --: | --: | --: |
| (Intercept) | 137.55 | 5.02 | 27.42 | 0.000 |
| Age | -1.26 | 0.09 | -14.09 | 0.000 |
| $df = 498$ |  |  |  |  |

- (a) Do these data provide statistically significant evidence at the $\alpha = 0.01$ significance level that age is associated with RFFT score? State the null and alternative hypotheses, report the relevant $p$-value, and state your conclusion.
- (b) Compute and interpret a 99% confidence interval for the population slope.

[Solution](09-exercise-solutions.md#Solution%206.29)

#### 6.30 Avian influenza, Part III

[Exercise 5.28](05-inference-for-numerical-data.md#5.28%20Avian%20influenza,%20Part%20I) introduced data from an analysis investigating whether hatch weights between transgenic and non-transgenic chicks differ. Based on the results from conducting the two-group test, explain whether the 95% confidence interval for the $\beta_1$ parameter in a model predicting hatch weight from a group indicator would contain 0.

### 6.7.5 Interval estimates with regression

#### 6.31 Husbands and wives, Part III

[Exercise 6.27](#6.27%20Husbands%20and%20wives,%20Part%20II) introduces data from a random sample of 170 married couples in Britain, where both partners’ ages are below 65 years, and fits a model predicting wife’s age from husband’s age. Wife’s age has a mean of 40.68 years, with standard deviation 11.41 years. Husband’s age has a mean of 42.92 years, with standard deviation 11.76 years. From software, the residual standard error is $s = 3.95$.

- (a) Use the summary statistics to calculate a 95% confidence interval for the average age of wives whose husbands are 55 years old.
- (b) You meet a married man from Britain who is 55 years old. Predict his wife’s age and give a 95% prediction interval for her age.
- (c) Repeat parts (a) and (b) using the approximate formulas for the appropriate standard errors.

[Solution](09-exercise-solutions.md#Solution%206.31)

#### 6.32 Guppies, Part VI

The relationship between length and height for 147 male guppies was introduced in [Exercise 6.10](#6.10%20Guppies,%20Part%20I), which used the summary statistics to calculate the equation of the least squares line for length as a function of height and estimate the mean length of an adult male guppy with height 180 cm. The estimated residual standard error from this model is $s = 50.93$.

- (a) Use the summary statistics given in [Exercise 6.10](#6.10%20Guppies,%20Part%20I) to construct a 95% confidence interval for the estimated mean length when height is 180 cm.
- (b) Use a prediction interval based on the summary statistics to estimate the lengths for a new 180 cm guppy that would be more than two standard deviations above and below the estimated mean.
- (c) Use the approximate formulas for the standard error for a mean and for a prediction to recalculate the intervals in parts (a) and (b).

[^1]: Sometimes, the predictor variable is referred to as the independent variable, and the response variable referred to as the dependent variable.
[^2]: Although the response variable in linear regression is necessarily numerical, the predictor variable can be numerical or categorical.
[^3]: Participants were selected from the city of Groningen on the basis of their urinary albumin excretion; urinary albumin excretion is known to be associated with abnormalities in renal function.
[^4]: Joosten H, et al. Cardiovascular risk profile and cognitive function in young, middle-aged, and elderly subjects. Stroke. 2013;44:1543-1549, <https://doi.org/10.1161/STROKEAHA.111.000496>
[^5]: The error term $\varepsilon$ can be thought of as a population parameter for the residuals ($e$). While $\varepsilon$ is a theoretical quantity that refers to the deviation between an observed value and $E(Y|x)$, a residual is calculated as the deviation between an observed value and the prediction from the linear model.
[^6]: Similarly, avoid language such as increased age *leads to* or *produces* lower RFFT scores.
[^7]: While simple arithmetic can be used to calculate the residuals, the size of most datasets makes hand calculations impractical. The plots here are based on calculations done in R.
[^8]: In software output, $R^2$ is usually labeled **R-squared**.
[^9]: <http://data.worldbank.org/data-catalog/world-development-indicators>
[^10]: The data were collected by a Harvard undergraduate in the Statistics department, and are accessible via the `oibiostat` package.
[^11]: Typically, side-by-side boxplots are used to display the relationship between a numerical variable and a categorical variable. In a regression context, it can be useful to use a scatterplot instead, in order to see the variability around the regression line.
[^12]: When examining event rates in public health, associations are typically measured using rate ratios rather than rate differences.
[^13]: Data are from the Statistical Abstract of the United States, published by the US Census Bureau. Data are for 2010, and available as `census.2010` in the `oibiostat` package.
[^14]: In some applications of regression, the predictor $x$ is replaced by $x^* = x - \overline{x}$. In that case, the vertical intercept is the value of the line when $x^* = 0$, or $x = \overline{x}$.
[^15]: Since $E(\varepsilon) = 0$, this model can also be written as $Y\sim N(\mu_x)$, with $\mu_x = E(Y) = \beta_0 + \beta_1 X$. The term $\varepsilon$ is the population model for the observed residuals $e_i$ in regression.
[^16]: Other software packages, such as Stata or Minitab, provide similar information but with slightly different labeling.
[^17]: Calculations of the $R^2$ value are not shown here.
[^18]: Recall that a log transformation was used on the infant mortality rate.
[^19]: The critical value 1.96 is used here because at degrees of freedom 498, the $t$-distribution is very close to a normal distribution. From software, $t^\star_{0.975, df = 498} = 1.9647$.
[^20]: G. Heinz et al. “Exploring relationships in body dimensions”. *Journal of Statistics Education* 11.2 (2003). [(link)](http://www.openintro.org/redirect.php?go=textbook-body_dim_2003)
[^21]: Source: Starbucks.com, collected on March 10, 2011, www.starbucks.com/menu/nutrition [(link)](http://www.openintro.org/redirect.php?go=textbook-starbucks_com_menu_nutrition)
[^22]: J. Malkevitch and L. M. Lesser. “For All Practical Purposes: Mathematical Literacy in Today’s World”. (2008), WH Freeman & Co.

---

[← Chapter 5: Inference for numerical data](05-inference-for-numerical-data.md) · [Contents](00-contents.md) · [Chapter 7: Multiple linear regression →](07-multiple-linear-regression.md)
