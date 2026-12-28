import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy.stats import ttest_ind

wdi = pd.read_csv("../data/wdi.2011.csv").dropna(subset=["sanit.access.num"])
wdi["log_mort"] = np.log(wdi["inf.mort"])
wdi["high_access"] = wdi["sanit.access.num"]

low = wdi.loc[wdi["high_access"] == 0, "log_mort"]
high = wdi.loc[wdi["high_access"] == 1, "log_mort"]

pooled = ttest_ind(low, high)
welch = ttest_ind(low, high, equal_var=False)
slope_t = smf.ols("log_mort ~ high_access", data=wdi).fit().tvalues["high_access"]

print(f"two-group t-test: t = {pooled.statistic:.2f}, df = {pooled.df:.0f}")
print(f"Welch t-test:     t = {welch.statistic:.2f}, df = {welch.df:.2f}")
print(f"regression slope: t = {slope_t:.2f}")
