use statrs::distribution::{ContinuousCDF, Normal};

fn main() {
    let (mean, sd, n, mu0) = (6.90, 1.39, 134.0_f64, 7.0);
    let z: f64 = (mean - mu0) / (sd / n.sqrt());
    let dist = Normal::standard();

    println!("test statistic          = {z:.3}");
    println!("p-value, H_A: mu < 7    = {:.3}", dist.cdf(z));
    println!("p-value, H_A: mu > 7    = {:.3}", dist.sf(z));
    println!("p-value, H_A: mu != 7   = {:.3}", 2.0 * dist.sf(z.abs()));
}
