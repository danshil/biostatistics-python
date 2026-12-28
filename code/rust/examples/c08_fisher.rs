use statrs::distribution::{Discrete, Hypergeometric};

fn main() {
    // 29 patients, 17 cured, 16 given fecal infusion. How many of the 16 are cured?
    let dist = Hypergeometric::new(29, 17, 16).unwrap();

    let one_sided: f64 = (13..=16).map(|x| dist.pmf(x)).sum();
    // Two-sided: every table no more likely than the observed one (allowing for rounding)
    let cutoff = dist.pmf(13) * (1.0 + 1e-7);
    let two_sided: f64 = (4..=16).map(|x| dist.pmf(x)).filter(|p| *p <= cutoff).sum();

    println!("one-sided p = {one_sided:.4}");
    println!("two-sided p = {two_sided:.4}");
}
