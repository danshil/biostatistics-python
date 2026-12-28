from scipy.stats import binom, geom, nbinom

p = 0.7
print(f"(a) {binom.pmf(3, 7, p):.3f}")
# scipy counts failures before the r-th success: 4 days with 2 successes is 2 failures
print(f"(b) {nbinom.pmf(4 - 2, 2, p):.3f}")
# scipy's geom counts trials, so pass 5. R's dgeom counts failures, so it would take 4
print(f"(c) {geom.pmf(5, p):.3f}")
