from math import sqrt
from scipy.stats import norm

mean, sd, n = 173.3, 49.04, 60
se = sd / sqrt(n)

for level in (0.95, 0.99):
    z = norm.ppf(1 - (1 - level) / 2)
    print(f"{level:.0%} CI: ({mean - z * se:.2f}, {mean + z * se:.2f}), z* = {z:.3f}")

print(f"one-sided lower 95% bound: {mean - norm.ppf(0.95) * se:.2f}")
