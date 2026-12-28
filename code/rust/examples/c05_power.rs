use statrs::distribution::{ContinuousCDF, Normal};

fn main() {
    let dist = Normal::standard();
    let (sd, effect, alpha) = (12.0_f64, 3.0_f64, 0.05);
    let z_crit = dist.inverse_cdf(1.0 - alpha / 2.0);

    let power = |n_per_group: f64| {
        let se = (2.0 * sd.powi(2) / n_per_group).sqrt();
        dist.cdf(effect / se - z_crit)
    };
    println!("power with 100 per group: {:.3}", power(100.0));
    println!("power with 500 per group: {:.3}", power(500.0));

    let n = 2.0 * sd.powi(2) * (z_crit + dist.inverse_cdf(0.80)).powi(2) / effect.powi(2);
    println!("n per group for 80% power: {}", n.ceil());
}
