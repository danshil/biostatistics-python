import numpy as np
from scipy.stats import chi2, chi2_contingency

# Rows: genotypes CC, CT, TT. Columns: African Am, Asian, Caucasian, Hispanic, Other
observed = np.array([[16, 21, 125, 4, 7],
                     [6, 18, 216, 10, 11],
                     [5, 16, 126, 9, 5]])

result = chi2_contingency(observed)
print(f"chi-square = {result.statistic:.1f}, df = {result.dof}, p = {result.pvalue:.4f}")
print((observed - result.expected_freq) / np.sqrt(result.expected_freq))  # residuals

# R: pchisq(19.4, df = 8, lower.tail = FALSE)
print(f"{chi2.sf(19.4, df=8):.6f}")
