use biostat::{mean, read_csv, t_two_sided, variance};
use statrs::distribution::{ContinuousCDF, FisherSnedecor};
use std::collections::BTreeMap;

fn main() {
    let mut groups: BTreeMap<String, Vec<f64>> = BTreeMap::new();
    let mut all = Vec::new();
    for row in read_csv("famuss") {
        let change: f64 = row["ndrm.ch"].parse().unwrap();
        groups.entry(row["actn3.r577x"].clone()).or_default().push(change);
        all.push(change);
    }
    let (n, k, grand_mean) = (all.len() as f64, groups.len() as f64, mean(&all));
    let msg = groups.values()
        .map(|g| g.len() as f64 * (mean(g) - grand_mean).powi(2)).sum::<f64>() / (k - 1.0);
    let mse = groups.values()
        .map(|g| (g.len() - 1) as f64 * variance(g)).sum::<f64>() / (n - k);
    let f = msg / mse;
    println!("F = {f:.2}, p = {:.3}", FisherSnedecor::new(k - 1.0, n - k).unwrap().sf(f));

    let list: Vec<_> = groups.iter().collect();
    let pairs = list.len() * (list.len() - 1) / 2;
    for (i, (a, ga)) in list.iter().enumerate() {
        for (b, gb) in &list[i + 1..] {
            let se = (mse * (1.0 / ga.len() as f64 + 1.0 / gb.len() as f64)).sqrt();
            let p = t_two_sided((mean(ga) - mean(gb)) / se, n - k);
            println!("{a} vs {b}: adjusted p = {:.2}", (p * pairs as f64).min(1.0));
        }
    }
}
