import pandas as pd
import statsmodels.formula.api as smf

nhanes = pd.read_csv("../data/nhanes.samp.adult.500.csv", low_memory=False)

# Age * Diabetes expands to Age + Diabetes + Age:Diabetes, as in R
model = smf.ols("TotChol ~ Age * Diabetes", data=nhanes).fit()
print(pd.DataFrame({"estimate": model.params, "se": model.bse,
                    "t": model.tvalues, "p": model.pvalues}).round(4))
