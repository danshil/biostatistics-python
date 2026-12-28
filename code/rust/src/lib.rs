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
