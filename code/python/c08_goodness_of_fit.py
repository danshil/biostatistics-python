import numpy as np
from scipy.stats import chisquare

# African American, Asian, Caucasian, Other
observed = np.array([27, 55, 467, 46])
census = np.array([0.128, 0.01, 0.804, 0.058])

result = chisquare(observed, f_exp=census * observed.sum())
print(f"chi-square = {result.statistic:.1f}, p = {result.pvalue:.2g}")
