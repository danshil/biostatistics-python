import numpy as np

rng = np.random.default_rng(2018)
n = 1_000_000

cancer = rng.random(n) < 0.0035
# P(positive) is 0.89 with cancer and 0.07 without
positive = rng.random(n) < np.where(cancer, 0.89, 0.07)

print(f"P(cancer | positive) is about {cancer[positive].mean():.3f}")
