use statrs::distribution::{Discrete, DiscreteCDF, Poisson};

fn main() {
    let ami = Poisson::new(4.4).unwrap(); // admissions per day
    println!("P(no admissions)        = {:.4}", ami.pmf(0));
    println!("P(exactly 4)            = {:.4}", ami.pmf(4));
    println!("P(more than 8)          = {:.4}", ami.sf(8));
}
