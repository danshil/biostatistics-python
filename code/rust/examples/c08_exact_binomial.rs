use statrs::distribution::{Binomial, DiscreteCDF};

fn main() {
    // R: 2 * pbinom(q = 23, size = 85, p = 0.05, lower.tail = FALSE)
    // P(X >= 24) is P(X > 23), so the cutoff is 23, not 24
    let responses = Binomial::new(0.05, 85).unwrap();
    println!("p = {:.4e}", 2.0 * responses.sf(23));
}
