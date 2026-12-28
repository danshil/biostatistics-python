import numpy as np

rng = np.random.default_rng(4)
true_mean, true_sd, n, reps = 170, 40, 60, 10_000

# Each row is one study of 60 people
samples = rng.normal(true_mean, true_sd, size=(reps, n))
means = samples.mean(axis=1)
margins = 1.96 * samples.std(axis=1, ddof=1) / np.sqrt(n)

print(f"SD of the sample means: {means.std():.2f} (theory: {true_sd / np.sqrt(n):.2f})")
covered = np.abs(means - true_mean) <= margins
print(f"intervals that contain the true mean: {covered.mean():.1%}")
