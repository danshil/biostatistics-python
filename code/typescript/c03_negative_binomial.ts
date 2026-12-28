import jStat from "jstat";

const p = 0.7;
console.log(`(a) ${jStat.binomial.pdf(3, 7, p).toFixed(3)}`);
// jstat counts failures before the r-th success: 4 days with 2 successes is 2 failures
console.log(`(b) ${jStat.negbin.pdf(4 - 2, 2, p).toFixed(3)}`);
// jstat has no geometric distribution, but it is one line: 4 failures, then a success
console.log(`(c) ${((1 - p) ** 4 * p).toFixed(3)}`);
