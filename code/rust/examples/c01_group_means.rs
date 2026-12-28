use biostat::{mean, read_csv};
use std::collections::BTreeMap;

fn main() {
    let mut overall: BTreeMap<String, Vec<f64>> = BTreeMap::new();
    let mut by_cohort: BTreeMap<(String, String), Vec<f64>> = BTreeMap::new();

    for row in read_csv("dds.discr") {
        let ethnicity = row["ethnicity"].clone();
        if ethnicity != "Hispanic" && ethnicity != "White not Hispanic" {
            continue;
        }
        let spend: f64 = row["expenditures"].parse().unwrap();
        overall.entry(ethnicity.clone()).or_default().push(spend);
        by_cohort.entry((row["age.cohort"].clone(), ethnicity)).or_default().push(spend);
    }
    for (ethnicity, x) in &overall {
        println!("{ethnicity}: n = {}, mean = {:.0}", x.len(), mean(x));
    }
    // The same comparison within each age cohort
    for ((cohort, ethnicity), x) in &by_cohort {
        println!("{cohort} | {ethnicity}: {:.0}", mean(x));
    }
}
