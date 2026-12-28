use statrs::distribution::{Binomial, Discrete, DiscreteCDF};

fn main() {
    let x = Binomial::new(0.35, 8).unwrap(); // note the order: p, then n
    println!("P(X = 3)  = {:.4}", x.pmf(3));
    println!("P(X <= 3) = {:.4}", x.cdf(3));
    println!("P(X > 3)  = {:.4}", x.sf(3)); // sf is 1 - cdf
}
