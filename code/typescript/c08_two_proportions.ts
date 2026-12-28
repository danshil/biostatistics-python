import jStat from "jstat";

const [x1, n1] = [500, 44_925]; // deaths and total, mammogram group
const [x2, n2] = [505, 44_910]; // control group
const [p1, p2] = [x1 / n1, x2 / n2];

// The test pools the groups, because H0 says they share one proportion
const pooled = (x1 + x2) / (n1 + n2);
const z = (p1 - p2) / Math.sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n2));
console.log(`z = ${z.toFixed(2)}, p = ${(2 * jStat.normal.cdf(-Math.abs(z), 0, 1)).toFixed(3)}`);

// The interval does not pool
const se = Math.sqrt((p1 * (1 - p1)) / n1 + (p2 * (1 - p2)) / n2);
const margin = jStat.normal.inv(0.975, 0, 1) * se;
console.log(`95% CI: (${(p1 - p2 - margin).toFixed(4)}, ${(p1 - p2 + margin).toFixed(4)})`);
