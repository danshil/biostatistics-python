use statrs::distribution::{ChiSquared, ContinuousCDF};

fn main() {
    // Rows: genotypes CC, CT, TT. Columns: African Am, Asian, Caucasian, Hispanic, Other
    let observed = [
        [16.0, 21.0, 125.0, 4.0, 7.0],
        [6.0, 18.0, 216.0, 10.0, 11.0],
        [5.0, 16.0, 126.0, 9.0, 5.0],
    ];
    let row_sums = observed.map(|row| row.iter().sum::<f64>());
    let col_sums: [f64; 5] = std::array::from_fn(|j| observed.iter().map(|row| row[j]).sum());
    let total: f64 = row_sums.iter().sum();

    let mut chi_sq = 0.0;
    for (i, row) in observed.iter().enumerate() {
        for (j, o) in row.iter().enumerate() {
            let expected = row_sums[i] * col_sums[j] / total;
            chi_sq += (o - expected).powi(2) / expected;
        }
    }
    let dist = ChiSquared::new(8.0).unwrap(); // (3 - 1)(5 - 1)
    println!("chi-square = {chi_sq:.1}, p = {:.4}", dist.sf(chi_sq));

    // R: pchisq(19.4, df = 8, lower.tail = FALSE)
    println!("{:.6}", dist.sf(19.4));
}
