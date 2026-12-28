use statrs::distribution::{Binomial, Discrete, Geometric, NegativeBinomial};

fn main() {
    let p = 0.7;
    println!("(a) {:.3}", Binomial::new(p, 7).unwrap().pmf(3));
    // statrs counts failures before the r-th success: 4 days with 2 successes is 2 failures
    println!("(b) {:.3}", NegativeBinomial::new(2.0, p).unwrap().pmf(4 - 2));
    // Geometric counts trials, so pass 5
    println!("(c) {:.3}", Geometric::new(p).unwrap().pmf(5));
}
