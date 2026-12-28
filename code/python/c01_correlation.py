import numpy as np

x = np.array([1, 2, 3])
y = np.array([5, 4, 0])

# ddof=1 divides by n - 1, matching the book's formula
zx = (x - x.mean()) / x.std(ddof=1)
zy = (y - y.mean()) / y.std(ddof=1)
print(f"from the formula: {(zx * zy).sum() / (len(x) - 1):.4f}")
print(f"built in:         {np.corrcoef(x, y)[0, 1]:.4f}")
