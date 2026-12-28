import jStat from "jstat";

const [mean, sd, n] = [4.4, 2.3, 19];
const tStar = jStat.studentt.inv(0.975, n - 1); // R: qt(0.975, df = 18)
const margin = (tStar * sd) / Math.sqrt(n);

console.log(`t* = ${tStar.toFixed(4)}`);
console.log(`95% CI: (${(mean - margin).toFixed(2)}, ${(mean + margin).toFixed(2)})`);
