import { mean, sd } from "./lib.ts";

const [trueMean, trueSd, n, reps] = [170, 40, 60, 10_000];

// Box-Muller turns two uniform random numbers into one normal
const randomNormal = () =>
  trueMean + trueSd * Math.sqrt(-2 * Math.log(1 - Math.random())) * Math.cos(2 * Math.PI * Math.random());

const means: number[] = [];
let covered = 0;
for (let i = 0; i < reps; i++) {
  const sample = Array.from({ length: n }, randomNormal); // one study of 60 people
  const m = mean(sample);
  means.push(m);
  if (Math.abs(m - trueMean) <= (1.96 * sd(sample)) / Math.sqrt(n)) covered++;
}
console.log(`SD of the sample means: ${sd(means).toFixed(2)} (theory: ${(trueSd / Math.sqrt(n)).toFixed(2)})`);
console.log(`intervals that contain the true mean: ${((100 * covered) / reps).toFixed(1)}%`);
