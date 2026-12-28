use statrs::distribution::{ContinuousCDF, Normal};

fn main() {
    let dist = Normal::standard();
    let (x1, n1) = (500.0, 44_925.0); // deaths and total, mammogram group
    let (x2, n2) = (505.0, 44_910.0); // control group
    let (p1, p2): (f64, f64) = (x1 / n1, x2 / n2);

    // The test pools the groups, because H0 says they share one proportion
    let pooled: f64 = (x1 + x2) / (n1 + n2);
    let z = (p1 - p2) / (pooled * (1.0 - pooled) * (1.0 / n1 + 1.0 / n2)).sqrt();
    println!("z = {z:.2}, p = {:.3}", 2.0 * dist.sf(z.abs()));

    // The interval does not pool
    let se = (p1 * (1.0 - p1) / n1 + p2 * (1.0 - p2) / n2).sqrt();
    let margin = dist.inverse_cdf(0.975) * se;
    println!("95% CI: ({:.4}, {:.4})", p1 - p2 - margin, p1 - p2 + margin);
}
