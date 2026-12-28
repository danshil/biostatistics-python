from scipy.stats import ttest_ind_from_stats

result = ttest_ind_from_stats(
    mean1=7.18, std1=1.60, nobs1=100,  # nonsmokers
    mean2=6.78, std2=1.43, nobs2=50,   # smokers
    equal_var=False,  # Welch: do not assume equal standard deviations
)
print(f"t = {result.statistic:.2f}, p = {result.pvalue:.3f}")

# With raw data instead: scipy.stats.ttest_ind(a, b, equal_var=False)
