import numpy as np
from scipy.stats import ttest_rel

wet = np.array([1.57, 1.47, 1.42, 1.35, 1.22, 1.75, 1.64, 1.57, 1.56, 1.53, 1.49, 1.51])
swim = np.array([1.49, 1.37, 1.35, 1.27, 1.12, 1.64, 1.59, 1.52, 1.50, 1.45, 1.44, 1.41])

result = ttest_rel(wet, swim)  # the same as ttest_1samp(wet - swim, 0)
low, high = result.confidence_interval(0.95)

print(f"t = {result.statistic:.2f}, df = {result.df}, p = {result.pvalue:.2g}")
print(f"95% CI for the difference: ({low:.3f}, {high:.3f})")
