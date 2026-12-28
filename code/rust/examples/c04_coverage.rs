use biostat::{mean, sd};
use rand::{distributions::Distribution, rngs::StdRng, SeedableRng};
use statrs::distribution::Normal;

fn main() {
    let (true_mean, true_sd, n, reps) = (170.0, 40.0, 60, 10_000);
    let population = Normal::new(true_mean, true_sd).unwrap();
    let mut rng = StdRng::seed_from_u64(4);
    let root_n = (n as f64).sqrt();

    let mut means = Vec::with_capacity(reps);
    let mut covered = 0;
    for _ in 0..reps {
        // one study of 60 people
        let sample: Vec<f64> = (0..n).map(|_| population.sample(&mut rng)).collect();
        let m = mean(&sample);
        if (m - true_mean).abs() <= 1.96 * sd(&sample) / root_n {
            covered += 1;
        }
        means.push(m);
    }
    println!("SD of the sample means: {:.2} (theory: {:.2})", sd(&means), true_sd / root_n);
    println!("intervals that contain the true mean: {:.1}%", 100.0 * covered as f64 / reps as f64);
}
