from scipy.stats import poisson

ami = poisson(4.4)  # admissions per day
print(f"P(no admissions)        = {ami.pmf(0):.4f}")
print(f"P(exactly 4)            = {ami.pmf(4):.4f}")
print(f"P(more than 8)          = {ami.sf(8):.4f}")
