from math import ceil, sqrt
from scipy.stats import norm
from statsmodels.stats.power import TTestIndPower

sd, effect, alpha = 12, 3, 0.05
z_crit = norm.ppf(1 - alpha / 2)

def power(n_per_group):
    se = sqrt(2 * sd**2 / n_per_group)
    return norm.cdf(effect / se - z_crit)

print(f"power with 100 per group: {power(100):.3f}")
print(f"power with 500 per group: {power(500):.3f}")

n = 2 * sd**2 * (z_crit + norm.ppf(0.80)) ** 2 / effect**2
print(f"n per group for 80% power: {ceil(n)}")

# Library version, using the t-distribution (so slightly larger)
n_t = TTestIndPower().solve_power(effect_size=effect / sd, alpha=alpha, power=0.80)
print(f"n per group, t-based:      {ceil(n_t)}")
