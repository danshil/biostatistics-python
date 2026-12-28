# Code setup and R equivalents

[← Distribution tables](10-distribution-tables.md) · [Contents](00-contents.md)

The original book points to R for its calculations. This edition adds the same calculations in Python, TypeScript and Rust. Each "Code" box sits right after the example it works through, and every program was run and checked against the book's own numbers.

## C.1 Which language to use

- **Python** is the strongest choice for the statistics itself. `scipy`, `pandas` and `statsmodels` cover almost everything R does here, and the regression formulas look the same.
- **TypeScript** has good distribution functions through `jstat`, but no standard library for tests or regression. Those boxes work through the formulas, which is good practice.
- **Rust** is similar: `statrs` for distributions and `nalgebra` for matrices, with the tests written out by hand.

## C.2 Setup

The boxes match the files in the companion project, the `code` folder of the repository. Download it, then set up whichever languages you want. Start with Python, since it also downloads the datasets.

**Python** (3.11 or later)

```bash
cd python
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python get_data.py          # downloads five datasets and saves them as CSV
python c07_multiple_regression.py
```

**TypeScript** (Node 22.18 or later, which runs `.ts` files directly)

```bash
cd typescript
npm install
node c07_multiple_regression.ts
```

**Rust**

```bash
cd rust
cargo run --example c07_multiple_regression
```

The datasets belong to the book's authors and are published as R files, so the project downloads them from the authors' GitHub repository and does not include copies.

## C.3 R functions and their equivalents

| R | Python | TypeScript | Rust |
| --- | --- | --- | --- |
| `mean(x)`, `sd(x)` | `x.mean()`, `x.std(ddof=1)` | `mean(x)`, `sd(x)` from `lib.ts` | `mean(&x)`, `sd(&x)` from `lib.rs` |
| `dbinom(k, n, p)` | `binom.pmf(k, n, p)` | `jStat.binomial.pdf(k, n, p)` | `Binomial::new(p, n)?.pmf(k)` |
| `pbinom(k, n, p)` | `binom.cdf(k, n, p)` | `jStat.binomial.cdf(k, n, p)` | `Binomial::new(p, n)?.cdf(k)` |
| `pnorm(x, m, s)` | `norm.cdf(x, m, s)` | `jStat.normal.cdf(x, m, s)` | `Normal::new(m, s)?.cdf(x)` |
| `qnorm(p, m, s)` | `norm.ppf(p, m, s)` | `jStat.normal.inv(p, m, s)` | `Normal::new(m, s)?.inverse_cdf(p)` |
| `dpois(k, rate)` | `poisson.pmf(k, rate)` | `jStat.poisson.pdf(k, rate)` | `Poisson::new(rate)?.pmf(k)` |
| `pt(t, df)` | `t.cdf(x, df)` | `jStat.studentt.cdf(t, df)` | `StudentsT::new(0.0, 1.0, df)?.cdf(t)` |
| `qt(p, df)` | `t.ppf(p, df)` | `jStat.studentt.inv(p, df)` | `StudentsT::new(0.0, 1.0, df)?.inverse_cdf(p)` |
| `pchisq(x, df)` | `chi2.cdf(x, df)` | `jStat.chisquare.cdf(x, df)` | `ChiSquared::new(df)?.cdf(x)` |
| `pf(x, d1, d2)` | `f.cdf(x, d1, d2)` | `jStat.centralF.cdf(x, d1, d2)` | `FisherSnedecor::new(d1, d2)?.cdf(x)` |
| `lower.tail = FALSE` | `.sf(...)` in place of `.cdf(...)` | `1 - cdf(...)` | `.sf(x)` in place of `.cdf(x)` |
| `rnorm(n, m, s)` | `rng.normal(m, s, n)` | write your own (see the Chapter 4 simulation) | `dist.sample(&mut rng)` |
| `t.test(a, b)` | `ttest_ind(a, b, equal_var=False)` | by hand | by hand |
| `chisq.test(tab)` | `chi2_contingency(tab)` | by hand | by hand |
| `fisher.test(tab)` | `fisher_exact(tab)` | by hand, with `jStat.hypgeom` | by hand, with `Hypergeometric` |
| `lm(y ~ x)` | `smf.ols("y ~ x", data).fit()` | `ols(X, y)` from `lib.ts` | `ols(&x, &y)` from `lib.rs` |

Python names come from `scipy.stats`, apart from `rng` (`numpy.random.default_rng()`) and `smf` (`statsmodels.formula.api`). In Rust, `?` stands for handling the `Result`; the boxes use `.unwrap()`.

Three differences catch people out:

- **Argument order.** Rust's `Binomial::new` takes the probability first, then n.
- **Geometric and negative binomial.** R counts failures. `scipy` and `statrs` count trials for the geometric, but failures for the negative binomial.
- **Standard deviation.** NumPy's `.std()` divides by n unless you pass `ddof=1`. Pandas already divides by n − 1.

## C.4 Helper code for TypeScript

The TypeScript boxes import these functions from `lib.ts`.

```typescript
import { readFileSync } from "node:fs";
import jStat from "jstat";

export const sum = (x: number[]) => x.reduce((a, b) => a + b, 0);
export const mean = (x: number[]) => sum(x) / x.length;
export const variance = (x: number[]) => {
  const m = mean(x);
  return sum(x.map((v) => (v - m) ** 2)) / (x.length - 1);
};
export const sd = (x: number[]) => Math.sqrt(variance(x));

/** Two-sided p-value for a t-statistic. */
export const tTwoSided = (t: number, df: number) =>
  2 * jStat.studentt.cdf(-Math.abs(t), df);

/** Split one CSV line, keeping commas inside "quoted fields". */
const splitLine = (line: string) =>
  [...line.matchAll(/(?:^|,)(?:"([^"]*)"|([^,]*))/g)].map((m) => m[1] ?? m[2]);

/** Read a dataset from ../data as one object per row. */
export function readCsv(name: string): Record<string, string>[] {
  const text = readFileSync(new URL(`../data/${name}.csv`, import.meta.url), "utf8");
  const [head, ...rows] = text.trim().split(/\r?\n/).map(splitLine);
  return rows.map((r) => Object.fromEntries(head.map((h, i) => [h, r[i]])));
}

/** Invert a square matrix by Gauss-Jordan elimination. */
function invert(m: number[][]): number[][] {
  const n = m.length;
  const a = m.map((row, i) => [...row, ...row.map((_, j) => (i === j ? 1 : 0))]);
  for (let c = 0; c < n; c++) {
    let p = c;
    for (let r = c + 1; r < n; r++) if (Math.abs(a[r][c]) > Math.abs(a[p][c])) p = r;
    [a[c], a[p]] = [a[p], a[c]];
    const d = a[c][c];
    a[c] = a[c].map((v) => v / d);
    for (let r = 0; r < n; r++) {
      if (r === c) continue;
      const f = a[r][c];
      a[r] = a[r].map((v, j) => v - f * a[c][j]);
    }
  }
  return a.map((row) => row.slice(n));
}

/** Least squares: b = (X'X)^-1 X'y. Each row of X starts with 1 for the intercept. */
export function ols(X: number[][], y: number[]) {
  const k = X[0].length;
  const idx = [...Array(k).keys()];
  const XtXinv = invert(idx.map((i) => idx.map((j) => sum(X.map((r) => r[i] * r[j])))));
  const Xty = idx.map((i) => sum(X.map((r, n) => r[i] * y[n])));
  const b = XtXinv.map((row) => sum(row.map((v, j) => v * Xty[j])));
  const predict = (x: number[]) => sum(x.map((v, j) => v * b[j]));
  const rss = sum(X.map((r, n) => (y[n] - predict(r)) ** 2));
  const tss = variance(y) * (y.length - 1);
  const df = y.length - k;
  const mse = rss / df;
  const se = idx.map((j) => Math.sqrt(mse * XtXinv[j][j]));
  const t = b.map((v, j) => v / se[j]);
  return {
    b, se, t, df, mse, XtXinv, predict,
    p: t.map((v) => tTwoSided(v, df)),
    r2: 1 - rss / tss,
    adjR2: 1 - mse / variance(y),
  };
}

export function printFit(names: string[], fit: ReturnType<typeof ols>) {
  names.forEach((name, j) =>
    console.log(name.padEnd(14), fit.b[j].toFixed(4), fit.se[j].toFixed(4),
      fit.t[j].toFixed(2), fit.p[j].toFixed(4)));
}
```

## C.5 Helper code for Rust

The Rust boxes import these functions from the `biostat` crate, in `src/lib.rs`.

```rust
use nalgebra::{DMatrix, DVector};
use statrs::distribution::{ContinuousCDF, StudentsT};
use std::collections::HashMap;

pub fn mean(x: &[f64]) -> f64 {
    x.iter().sum::<f64>() / x.len() as f64
}

pub fn variance(x: &[f64]) -> f64 {
    let m = mean(x);
    x.iter().map(|v| (v - m).powi(2)).sum::<f64>() / (x.len() - 1) as f64
}

pub fn sd(x: &[f64]) -> f64 {
    variance(x).sqrt()
}

pub fn t_dist(df: f64) -> StudentsT {
    StudentsT::new(0.0, 1.0, df).unwrap()
}

/// Two-sided p-value for a t-statistic.
pub fn t_two_sided(t: f64, df: f64) -> f64 {
    2.0 * t_dist(df).cdf(-t.abs())
}

/// Read a dataset from ../data as one map per row.
pub fn read_csv(name: &str) -> Vec<HashMap<String, String>> {
    let path = format!("{}/../data/{name}.csv", env!("CARGO_MANIFEST_DIR"));
    let mut reader = csv::Reader::from_path(path).expect("run python/get_data.py first");
    reader.deserialize().map(|row| row.unwrap()).collect()
}

pub struct Fit {
    pub b: DVector<f64>,
    pub se: Vec<f64>,
    pub t: Vec<f64>,
    pub p: Vec<f64>,
    pub df: f64,
    pub mse: f64,
    pub r2: f64,
    pub adj_r2: f64,
    pub xtx_inv: DMatrix<f64>,
}

/// Least squares: b = (X'X)^-1 X'y. Each row starts with 1 for the intercept.
pub fn ols(rows: &[Vec<f64>], y: &[f64]) -> Fit {
    let (n, k) = (rows.len(), rows[0].len());
    let x = DMatrix::from_fn(n, k, |i, j| rows[i][j]);
    let yv = DVector::from_column_slice(y);
    let xtx_inv = (x.transpose() * &x).try_inverse().expect("predictors are collinear");
    let b = &xtx_inv * x.transpose() * &yv;
    let rss = (&yv - &x * &b).norm_squared();
    let df = (n - k) as f64;
    let mse = rss / df;
    let se: Vec<f64> = (0..k).map(|j| (mse * xtx_inv[(j, j)]).sqrt()).collect();
    let t: Vec<f64> = (0..k).map(|j| b[j] / se[j]).collect();
    let p = t.iter().map(|&t| t_two_sided(t, df)).collect();
    let r2 = 1.0 - rss / (variance(y) * (n - 1) as f64);
    let adj_r2 = 1.0 - mse / variance(y);
    Fit { b, se, t, p, df, mse, r2, adj_r2, xtx_inv }
}

pub fn print_fit(names: &[&str], fit: &Fit) {
    for (j, name) in names.iter().enumerate() {
        println!("{name:<14} {:.4} {:.4} {:.2} {:.4}", fit.b[j], fit.se[j], fit.t[j], fit.p[j]);
    }
}
```

## C.6 The labs

The labs mentioned in each chapter's Notes are separate from this book. The originals use R; all 33 are converted to Python here, along with the lab notes and the two introductory tutorials. See [Python labs](labs/labs.md).

To run them, use the notebooks in the `labs` folder of the repository.

---

[← Distribution tables](10-distribution-tables.md) · [Contents](00-contents.md)
