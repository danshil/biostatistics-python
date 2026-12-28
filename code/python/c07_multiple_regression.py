import pandas as pd
import statsmodels.formula.api as smf

prevend = pd.read_csv("../data/prevend.samp.csv")
model = smf.ols("RFFT ~ Statin + Age", data=prevend).fit()

print(pd.DataFrame({"estimate": model.params, "se": model.bse,
                    "t": model.tvalues, "p": model.pvalues}).round(4))
print(f"R-squared = {model.rsquared:.4f}, adjusted = {model.rsquared_adj:.4f}")
