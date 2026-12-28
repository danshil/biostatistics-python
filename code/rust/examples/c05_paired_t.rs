use biostat::{mean, sd, t_dist, t_two_sided};
use statrs::distribution::ContinuousCDF;

fn main() {
    let wet = [1.57, 1.47, 1.42, 1.35, 1.22, 1.75, 1.64, 1.57, 1.56, 1.53, 1.49, 1.51];
    let swim = [1.49, 1.37, 1.35, 1.27, 1.12, 1.64, 1.59, 1.52, 1.50, 1.45, 1.44, 1.41];

    let diff: Vec<f64> = wet.iter().zip(&swim).map(|(w, s)| w - s).collect();
    let n = diff.len() as f64;
    let (m, se, df) = (mean(&diff), sd(&diff) / n.sqrt(), n - 1.0);
    let t = m / se;
    let margin = t_dist(df).inverse_cdf(0.975) * se;

    println!("t = {t:.2}, df = {df}, p = {:.1e}", t_two_sided(t, df));
    println!("95% CI for the difference: ({:.3}, {:.3})", m - margin, m + margin);
}
