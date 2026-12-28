import jStat from "jstat";

const rate = 4.4; // admissions per day
console.log(`P(no admissions)        = ${jStat.poisson.pdf(0, rate).toFixed(4)}`);
console.log(`P(exactly 4)            = ${jStat.poisson.pdf(4, rate).toFixed(4)}`);
console.log(`P(more than 8)          = ${(1 - jStat.poisson.cdf(8, rate)).toFixed(4)}`);
