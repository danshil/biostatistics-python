from math import sqrt
from scipy.stats import binom, norm

n, p, k = 400, 0.20, 59
mu, sigma = n * p, sqrt(n * p * (1 - p))

print(f"exact binomial:       {binom.cdf(k, n, p):.4f}")
print(f"normal approximation: {norm.cdf(k, mu, sigma):.4f}")
# Adding 0.5 (a continuity correction) allows for the binomial being discrete
print(f"with the correction:  {norm.cdf(k + 0.5, mu, sigma):.4f}")
