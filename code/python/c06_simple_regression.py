import pandas as pd
import statsmodels.formula.api as smf

prevend = pd.read_csv("../data/prevend.samp.csv")

model = smf.ols("RFFT ~ Age", data=prevend).fit()  # same formula syntax as R's lm()
print(model.params.round(2))
print(model.conf_int().round(2))      # 95% confidence intervals
print(f"R-squared = {model.rsquared:.3f}")

# model.summary() prints everything at once, like summary(lm(...)) in R
