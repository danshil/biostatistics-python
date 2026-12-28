use biostat::{ols, read_csv, t_dist};
use nalgebra::DVector;
use statrs::distribution::ContinuousCDF;

fn main() {
    let (mut x, mut y) = (Vec::new(), Vec::new());
    for row in read_csv("prevend.samp") {
        let get = |name: &str| row[name].parse::<f64>().unwrap();
        x.push(vec![1.0, get("Statin"), get("Age")]);
        y.push(get("RFFT"));
    }
    let fit = ols(&x, &y);

    let x0 = DVector::from_vec(vec![1.0, 1.0, 67.0]); // intercept, statin user, age 67
    let y_hat = x0.dot(&fit.b);
    // x0' (X'X)^-1 x0 measures how far this person is from the centre of the data
    let leverage = x0.dot(&(&fit.xtx_inv * &x0));
    let t_star = t_dist(fit.df).inverse_cdf(0.975);

    let mean_margin = t_star * (fit.mse * leverage).sqrt();
    let person_margin = t_star * (fit.mse * (1.0 + leverage)).sqrt();
    println!("prediction: {y_hat:.1}");
    println!("95% CI for the mean:       ({:.1}, {:.1})", y_hat - mean_margin, y_hat + mean_margin);
    println!("95% prediction interval:   ({:.1}, {:.1})", y_hat - person_margin, y_hat + person_margin);
}
