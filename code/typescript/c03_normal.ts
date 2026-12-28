import jStat from "jstat";

const { cdf, inv } = jStat.normal; // both take (x or p, mean, sd)

console.log(`P(SAT >= 1630)         = ${(1 - cdf(1630, 1500, 300)).toFixed(4)}`);
console.log(`P(69 < height < 74)    = ${(cdf(74, 70, 3.3) - cdf(69, 70, 3.3)).toFixed(4)}`);
console.log(`40th percentile height = ${inv(0.4, 70, 3.3).toFixed(2)} in`);
console.log(`95th percentile SAT    = ${inv(0.95, 1500, 300).toFixed(0)}`);
console.log(`97.5th percentile height = ${inv(0.975, 70, 3.3).toFixed(2)} in`);
