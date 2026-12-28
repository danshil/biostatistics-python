import jStat from "jstat";

const [n, p, k] = [400, 0.2, 59];
const [mu, sigma] = [n * p, Math.sqrt(n * p * (1 - p))];

console.log(`exact binomial:       ${jStat.binomial.cdf(k, n, p).toFixed(4)}`);
console.log(`normal approximation: ${jStat.normal.cdf(k, mu, sigma).toFixed(4)}`);
// Adding 0.5 (a continuity correction) allows for the binomial being discrete
console.log(`with the correction:  ${jStat.normal.cdf(k + 0.5, mu, sigma).toFixed(4)}`);
