use statrs::distribution::{Binomial, ContinuousCDF, DiscreteCDF, Normal};

fn main() {
    let (n, p, k) = (400u64, 0.20, 59u64);
    let mu = n as f64 * p;
    let normal = Normal::new(mu, (mu * (1.0 - p)).sqrt()).unwrap();

    println!("exact binomial:       {:.4}", Binomial::new(p, n).unwrap().cdf(k));
    println!("normal approximation: {:.4}", normal.cdf(k as f64));
    // Adding 0.5 (a continuity correction) allows for the binomial being discrete
    println!("with the correction:  {:.4}", normal.cdf(k as f64 + 0.5));
}
