from scipy.stats import binom

print(f"P(X = 3)  = {binom.pmf(3, n=8, p=0.35):.4f}")
print(f"P(X <= 3) = {binom.cdf(3, n=8, p=0.35):.4f}")
print(f"P(X > 3)  = {binom.sf(3, n=8, p=0.35):.4f}")  # sf is 1 - cdf
