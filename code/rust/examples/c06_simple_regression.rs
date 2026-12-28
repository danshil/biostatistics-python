use biostat::{mean, read_csv, sd, t_dist};
use statrs::distribution::ContinuousCDF;

fn main() {
    let rows = read_csv("prevend.samp");
    let column = |name: &str| -> Vec<f64> { rows.iter().map(|r| r[name].parse().unwrap()).collect() };
    let (x, y) = (column("Age"), column("RFFT"));
    let n = x.len() as f64;
    let (mx, my, sx, sy) = (mean(&x), mean(&y), sd(&x), sd(&y));

    let r = x.iter().zip(&y).map(|(x, y)| (x - mx) / sx * (y - my) / sy).sum::<f64>() / (n - 1.0);
    let b1 = sy / sx * r;
    let b0 = my - b1 * mx;
    println!("RFFT = {b0:.2} + ({b1:.2})(Age), R-squared = {:.3}", r * r);

    let rss: f64 = x.iter().zip(&y).map(|(x, y)| (y - b0 - b1 * x).powi(2)).sum();
    let se_slope = (rss / (n - 2.0)).sqrt() / (sx * (n - 1.0).sqrt());
    let margin = t_dist(n - 2.0).inverse_cdf(0.975) * se_slope;
    println!("95% CI for the slope: ({:.2}, {:.2})", b1 - margin, b1 + margin);
}
