from scipy.stats import norm

sat = norm(loc=1500, scale=300)
height = norm(loc=70, scale=3.3)

print(f"P(SAT >= 1630)         = {sat.sf(1630):.4f}")
print(f"P(69 < height < 74)    = {height.cdf(74) - height.cdf(69):.4f}")
print(f"40th percentile height = {height.ppf(0.40):.2f} in")
print(f"95th percentile SAT    = {sat.ppf(0.95):.0f}")
print(f"97.5th percentile height = {height.ppf(0.975):.2f} in")
