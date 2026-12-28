from math import sqrt
from scipy.stats import norm

mean, sd, n, mu0 = 6.90, 1.39, 134, 7
z = (mean - mu0) / (sd / sqrt(n))

print(f"test statistic          = {z:.3f}")
print(f"p-value, H_A: mu < 7    = {norm.cdf(z):.3f}")
print(f"p-value, H_A: mu > 7    = {norm.sf(z):.3f}")
print(f"p-value, H_A: mu != 7   = {2 * norm.sf(abs(z)):.3f}")
