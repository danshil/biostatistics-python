import jStat from "jstat";
import { mean, readCsv, sd, sum } from "./lib.ts";

const prevend = readCsv("prevend.samp");
const x = prevend.map((r) => Number(r.Age));
const y = prevend.map((r) => Number(r.RFFT));
const n = x.length;
const [mx, my, sx, sy] = [mean(x), mean(y), sd(x), sd(y)];

const r = sum(x.map((xi, i) => ((xi - mx) / sx) * ((y[i] - my) / sy))) / (n - 1);
const b1 = (sy / sx) * r;
const b0 = my - b1 * mx;
console.log(`RFFT = ${b0.toFixed(2)} + (${b1.toFixed(2)})(Age), R-squared = ${(r ** 2).toFixed(3)}`);

const residualSd = Math.sqrt(sum(x.map((xi, i) => (y[i] - b0 - b1 * xi) ** 2)) / (n - 2));
const seSlope = residualSd / (sx * Math.sqrt(n - 1));
const margin = jStat.studentt.inv(0.975, n - 2) * seSlope;
console.log(`95% CI for the slope: (${(b1 - margin).toFixed(2)}, ${(b1 + margin).toFixed(2)})`);
