use biostat::{ols, print_fit, read_csv};

fn main() {
    let (mut x, mut y) = (Vec::new(), Vec::new());
    for row in read_csv("prevend.samp") {
        let get = |name: &str| row[name].parse::<f64>().unwrap();
        x.push(vec![1.0, get("Statin"), get("Age")]);
        y.push(get("RFFT"));
    }
    let fit = ols(&x, &y);
    print_fit(&["(Intercept)", "Statin", "Age"], &fit);
    println!("R-squared = {:.4}, adjusted = {:.4}", fit.r2, fit.adj_r2);
}
