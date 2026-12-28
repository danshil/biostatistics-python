use biostat::{ols, print_fit, read_csv};

fn main() {
    let (mut x, mut y) = (Vec::new(), Vec::new());
    for row in read_csv("nhanes.samp.adult.500") {
        // Rows with missing cholesterol fail to parse and are skipped
        let Ok(chol) = row["TotChol"].parse::<f64>() else { continue };
        let age: f64 = row["Age"].parse().unwrap();
        let diabetes = f64::from(row["Diabetes"] == "Yes");
        // The interaction is just another column: the product of the two predictors
        x.push(vec![1.0, age, diabetes, age * diabetes]);
        y.push(chol);
    }
    print_fit(&["(Intercept)", "Age", "Diabetes", "Age:Diabetes"], &ols(&x, &y));
}
