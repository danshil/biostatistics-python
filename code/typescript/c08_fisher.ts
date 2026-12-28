import jStat from "jstat";

// 29 patients, 17 cured, 16 given fecal infusion. How many of the 16 are cured?
const prob = (cured: number) => jStat.hypgeom.pdf(cured, 29, 17, 16);
const outcomes = Array.from({ length: 13 }, (_, i) => i + 4); // 4 to 16 are possible
const add = (xs: number[]) => xs.reduce((total, x) => total + prob(x), 0);

console.log(`one-sided p = ${add(outcomes.filter((x) => x >= 13)).toFixed(4)}`);
// Two-sided: every table no more likely than the observed one (allowing for rounding)
const cutoff = prob(13) * (1 + 1e-7);
console.log(`two-sided p = ${add(outcomes.filter((x) => prob(x) <= cutoff)).toFixed(4)}`);
