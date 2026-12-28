use statrs::distribution::{ContinuousCDF, StudentsT};

fn main() {
    let (mean, sd, n) = (4.4, 2.3, 19.0_f64);
    // location 0, scale 1, then degrees of freedom. R: qt(0.975, df = 18)
    let t_star = StudentsT::new(0.0, 1.0, n - 1.0).unwrap().inverse_cdf(0.975);
    let margin = t_star * sd / n.sqrt();

    println!("t* = {t_star:.4}");
    println!("95% CI: ({:.2}, {:.2})", mean - margin, mean + margin);
}
