import jStat from "jstat";

const [mean, sd, n] = [173.3, 49.04, 60];
const se = sd / Math.sqrt(n);

for (const level of [0.95, 0.99]) {
  const z = jStat.normal.inv(1 - (1 - level) / 2, 0, 1);
  const [lo, hi] = [mean - z * se, mean + z * se].map((v) => v.toFixed(2));
  console.log(`${level * 100}% CI: (${lo}, ${hi}), z* = ${z.toFixed(3)}`);
}
console.log(`one-sided lower 95% bound: ${(mean - jStat.normal.inv(0.95, 0, 1) * se).toFixed(2)}`);
