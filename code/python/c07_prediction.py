import pandas as pd
import statsmodels.formula.api as smf

prevend = pd.read_csv("../data/prevend.samp.csv")
model = smf.ols("RFFT ~ Statin + Age", data=prevend).fit()

new = pd.DataFrame({"Statin": [1], "Age": [67]})
result = model.get_prediction(new).summary_frame(alpha=0.05)
print(result[["mean", "mean_ci_lower", "mean_ci_upper"]].round(1))  # for the mean
print(result[["obs_ci_lower", "obs_ci_upper"]].round(1))            # for one person
