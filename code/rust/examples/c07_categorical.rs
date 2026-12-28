use biostat::{ols, print_fit, read_csv};

fn main() {
    let (mut x, mut y) = (Vec::new(), Vec::new());
    for row in read_csv("prevend.samp") {
        let education: u8 = row["Education"].parse().unwrap();
        // One 0/1 indicator column per level, leaving out the reference level (0, Primary)
        let mut line = vec![1.0];
        line.extend((1..=3).map(|level| f64::from(education == level)));
        x.push(line);
        y.push(row["RFFT"].parse().unwrap());
    }
    print_fit(&["(Intercept)", "LowerSecond", "HigherSecond", "Univ"], &ols(&x, &y));
}
