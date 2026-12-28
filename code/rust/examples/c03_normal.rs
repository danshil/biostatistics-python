use statrs::distribution::{ContinuousCDF, Normal};

fn main() {
    let sat = Normal::new(1500.0, 300.0).unwrap();
    let height = Normal::new(70.0, 3.3).unwrap();

    println!("P(SAT >= 1630)         = {:.4}", sat.sf(1630.0));
    println!("P(69 < height < 74)    = {:.4}", height.cdf(74.0) - height.cdf(69.0));
    println!("40th percentile height = {:.2} in", height.inverse_cdf(0.40));
    println!("95th percentile SAT    = {:.0}", sat.inverse_cdf(0.95));
    println!("97.5th percentile height = {:.2} in", height.inverse_cdf(0.975));
}
