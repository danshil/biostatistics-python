import jStat from "jstat";

const [n, p] = [8, 0.35];
console.log(`P(X = 3)  = ${jStat.binomial.pdf(3, n, p).toFixed(4)}`);
console.log(`P(X <= 3) = ${jStat.binomial.cdf(3, n, p).toFixed(4)}`);
console.log(`P(X > 3)  = ${(1 - jStat.binomial.cdf(3, n, p)).toFixed(4)}`);
