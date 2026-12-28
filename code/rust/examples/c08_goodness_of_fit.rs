use statrs::distribution::{ChiSquared, ContinuousCDF};

fn main() {
    // African American, Asian, Caucasian, Other
    let observed = [27.0, 55.0, 467.0, 46.0];
    let census = [0.128, 0.01, 0.804, 0.058];

    let n: f64 = observed.iter().sum();
    let chi_sq: f64 = observed.iter().zip(&census)
        .map(|(o, p)| (o - n * p).powi(2) / (n * p))
        .sum();
    let p = ChiSquared::new(observed.len() as f64 - 1.0).unwrap().sf(chi_sq);
    println!("chi-square = {chi_sq:.1}, p = {p:.1e}");
}
