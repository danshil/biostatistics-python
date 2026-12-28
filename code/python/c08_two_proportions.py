from math import sqrt
from scipy.stats import norm

x1, n1 = 500, 44_925  # deaths and total, mammogram group
x2, n2 = 505, 44_910  # control group
p1, p2 = x1 / n1, x2 / n2

# The test pools the groups, because H0 says they share one proportion
pooled = (x1 + x2) / (n1 + n2)
z = (p1 - p2) / sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n2))
print(f"z = {z:.2f}, p = {2 * norm.sf(abs(z)):.3f}")

# The interval does not pool
margin = norm.ppf(0.975) * sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
print(f"95% CI: ({p1 - p2 - margin:.4f}, {p1 - p2 + margin:.4f})")
