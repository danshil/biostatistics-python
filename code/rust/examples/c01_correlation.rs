use biostat::{mean, sd};

fn main() {
    let x = [1.0, 2.0, 3.0];
    let y = [5.0, 4.0, 0.0];

    let (mx, my, sx, sy) = (mean(&x), mean(&y), sd(&x), sd(&y));
    let total: f64 = x.iter().zip(&y)
        .map(|(xi, yi)| (xi - mx) / sx * (yi - my) / sy)
        .sum();
    println!("r = {:.4}", total / (x.len() - 1) as f64);
}
