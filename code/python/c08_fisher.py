from scipy.stats import fisher_exact

#         cured, uncured
table = [[13, 3],   # fecal infusion
         [4, 9]]    # vancomycin

print(f"one-sided p = {fisher_exact(table, alternative='greater').pvalue:.4f}")
print(f"two-sided p = {fisher_exact(table).pvalue:.4f}")
