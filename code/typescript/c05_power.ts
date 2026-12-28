import jStat from "jstat";

const [sd, effect, alpha] = [12, 3, 0.05];
const z = (p: number) => jStat.normal.inv(p, 0, 1);
const zCrit = z(1 - alpha / 2);

const power = (nPerGroup: number) =>
  jStat.normal.cdf(effect / Math.sqrt((2 * sd ** 2) / nPerGroup) - zCrit, 0, 1);

console.log(`power with 100 per group: ${power(100).toFixed(3)}`);
console.log(`power with 500 per group: ${power(500).toFixed(3)}`);

const n = (2 * sd ** 2 * (zCrit + z(0.8)) ** 2) / effect ** 2;
console.log(`n per group for 80% power: ${Math.ceil(n)}`);
