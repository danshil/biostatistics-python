use biostat::{mean, ols, read_csv, variance};

fn main() {
    let (mut x, mut y) = (Vec::new(), Vec::new());
    let (mut low, mut high) = (Vec::new(), Vec::new());
    for row in read_csv("wdi.2011") {
        // Rows with a missing value fail to parse and are skipped
        let Ok(access) = row["sanit.access.num"].parse::<f64>() else { continue };
        let log_mort = row["inf.mort"].parse::<f64>().unwrap().ln();
        if access == 1.0 { high.push(log_mort) } else { low.push(log_mort) }
        x.push(vec![1.0, access]);
        y.push(log_mort);
    }
    let diff = mean(&low) - mean(&high);
    let (n1, n2) = (low.len() as f64, high.len() as f64);
    let (v1, v2) = (variance(&low), variance(&high));

    let df = n1 + n2 - 2.0;
    let pooled = ((n1 - 1.0) * v1 + (n2 - 1.0) * v2) / df;
    println!("two-group t-test: t = {:.2}, df = {df}", diff / (pooled * (1.0 / n1 + 1.0 / n2)).sqrt());

    let (a, b) = (v1 / n1, v2 / n2);
    let welch_df = (a + b).powi(2) / (a.powi(2) / (n1 - 1.0) + b.powi(2) / (n2 - 1.0));
    println!("Welch t-test:     t = {:.2}, df = {welch_df:.2}", diff / (a + b).sqrt());

    println!("regression slope: t = {:.2}", ols(&x, &y).t[1]);
}
