from itertools import combinations
from math import sqrt
import pandas as pd
from scipy.stats import f, t

famuss = pd.read_csv("../data/famuss.csv")
groups = {name: g["ndrm.ch"] for name, g in famuss.groupby("actn3.r577x")}

n, k = len(famuss), len(groups)
grand_mean = famuss["ndrm.ch"].mean()
msg = sum(len(g) * (g.mean() - grand_mean) ** 2 for g in groups.values()) / (k - 1)
mse = sum((len(g) - 1) * g.var() for g in groups.values()) / (n - k)
print(f"F = {msg / mse:.2f}, p = {f.sf(msg / mse, k - 1, n - k):.3f}")
# Shortcut for this step: scipy.stats.f_oneway(*groups.values())

pairs = list(combinations(groups, 2))
for a, b in pairs:
    ga, gb = groups[a], groups[b]
    stat = (ga.mean() - gb.mean()) / sqrt(mse * (1 / len(ga) + 1 / len(gb)))
    p = 2 * t.sf(abs(stat), n - k)
    print(f"{a} vs {b}: adjusted p = {min(1, p * len(pairs)):.2f}")
