use statrs::distribution::{ContinuousCDF, Normal};

fn main() {
    let z_dist = Normal::standard();
    let (mean, sd, n) = (173.3, 49.04, 60.0_f64);
    let se = sd / n.sqrt();

    for level in [0.95, 0.99] {
        let z = z_dist.inverse_cdf(1.0 - (1.0 - level) / 2.0);
        println!("{:.0}% CI: ({:.2}, {:.2}), z* = {z:.3}", level * 100.0, mean - z * se, mean + z * se);
    }
    println!("one-sided lower 95% bound: {:.2}", mean - z_dist.inverse_cdf(0.95) * se);
}
