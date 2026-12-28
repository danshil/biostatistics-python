import pandas as pd
import statsmodels.formula.api as smf

prevend = pd.read_csv("../data/prevend.samp.csv")
levels = ["Primary", "LowerSecond", "HigherSecond", "Univ"]
# The first category becomes the reference level, like factor() in R
prevend["Education"] = pd.Categorical.from_codes(prevend["Education"], categories=levels)

model = smf.ols("RFFT ~ Education", data=prevend).fit()
print(pd.DataFrame({"estimate": model.params, "se": model.bse,
                    "t": model.tvalues, "p": model.pvalues}).round(4))
