from scipy.stats import binom

# R: 2 * pbinom(q = 23, size = 85, p = 0.05, lower.tail = FALSE)
# P(X >= 24) is P(X > 23), so the cutoff is 23, not 24
p_value = 2 * binom.sf(23, n=85, p=0.05)
print(f"p = {p_value:.4e}")
