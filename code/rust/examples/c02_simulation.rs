use rand::{rngs::StdRng, Rng, SeedableRng};

fn main() {
    let mut rng = StdRng::seed_from_u64(2018);
    let (mut positives, mut true_positives) = (0u32, 0u32);

    for _ in 0..1_000_000 {
        let cancer = rng.gen_bool(0.0035);
        // P(positive) is 0.89 with cancer and 0.07 without
        if rng.gen_bool(if cancer { 0.89 } else { 0.07 }) {
            positives += 1;
            true_positives += cancer as u32;
        }
    }
    println!("P(cancer | positive) is about {:.3}", true_positives as f64 / positives as f64);
}
