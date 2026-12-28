use biostat::t_two_sided;

struct Summary {
    mean: f64,
    sd: f64,
    n: f64,
}

fn welch(a: &Summary, b: &Summary) -> (f64, f64, f64) {
    let (va, vb) = (a.sd.powi(2) / a.n, b.sd.powi(2) / b.n);
    let t = (a.mean - b.mean) / (va + vb).sqrt();
    // The exact degrees of freedom, rather than min(n1 - 1, n2 - 1)
    let df = (va + vb).powi(2) / (va.powi(2) / (a.n - 1.0) + vb.powi(2) / (b.n - 1.0));
    (t, df, t_two_sided(t, df))
}

fn main() {
    let nonsmokers = Summary { mean: 7.18, sd: 1.60, n: 100.0 };
    let smokers = Summary { mean: 6.78, sd: 1.43, n: 50.0 };
    let (t, df, p) = welch(&nonsmokers, &smokers);
    println!("t = {t:.2}, df = {df:.1}, p = {p:.3}");
}
