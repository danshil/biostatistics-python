from math import sqrt
from scipy.stats import t

mean, sd, n = 4.4, 2.3, 19
t_star = t.ppf(0.975, df=n - 1)  # R: qt(0.975, df = 18)
margin = t_star * sd / sqrt(n)

print(f"t* = {t_star:.4f}")
print(f"95% CI: ({mean - margin:.2f}, {mean + margin:.2f})")
