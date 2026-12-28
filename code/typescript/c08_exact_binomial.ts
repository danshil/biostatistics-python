import jStat from "jstat";

// R: 2 * pbinom(q = 23, size = 85, p = 0.05, lower.tail = FALSE)
// 1 - cdf loses precision this far into the tail, so add up P(X = 24) to P(X = 85)
let upper = 0;
for (let k = 24; k <= 85; k++) upper += jStat.binomial.pdf(k, 85, 0.05);
console.log(`p = ${(2 * upper).toExponential(4)}`);
