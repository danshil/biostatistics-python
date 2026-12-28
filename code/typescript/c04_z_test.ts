import jStat from "jstat";

const [mean, sd, n, mu0] = [6.9, 1.39, 134, 7];
const z = (mean - mu0) / (sd / Math.sqrt(n));
const below = (x: number) => jStat.normal.cdf(x, 0, 1);

console.log(`test statistic          = ${z.toFixed(3)}`);
console.log(`p-value, H_A: mu < 7    = ${below(z).toFixed(3)}`);
console.log(`p-value, H_A: mu > 7    = ${(1 - below(z)).toFixed(3)}`);
console.log(`p-value, H_A: mu != 7   = ${(2 * below(-Math.abs(z))).toFixed(3)}`);
