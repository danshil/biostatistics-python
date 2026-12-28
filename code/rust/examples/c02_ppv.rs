/// Returns (PPV, NPV).
fn predictive_values(prevalence: f64, sensitivity: f64, specificity: f64) -> (f64, f64) {
    let true_pos = sensitivity * prevalence;
    let false_pos = (1.0 - specificity) * (1.0 - prevalence);
    let true_neg = specificity * (1.0 - prevalence);
    let false_neg = (1.0 - sensitivity) * prevalence;
    (true_pos / (true_pos + false_pos), true_neg / (true_neg + false_neg))
}

fn main() {
    let (ppv, npv) = predictive_values(1.0 / 800.0, 0.98, 0.995);
    println!("PPV = {ppv:.3}, NPV = {npv:.6}");

    // Same test, different populations: PPV depends heavily on prevalence
    for prevalence in [0.001, 0.01, 0.1, 0.3] {
        println!("{prevalence} {:.3}", predictive_values(prevalence, 0.98, 0.995).0);
    }
}
