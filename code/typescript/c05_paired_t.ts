import jStat from "jstat";
import { mean, sd, tTwoSided } from "./lib.ts";

const wet = [1.57, 1.47, 1.42, 1.35, 1.22, 1.75, 1.64, 1.57, 1.56, 1.53, 1.49, 1.51];
const swim = [1.49, 1.37, 1.35, 1.27, 1.12, 1.64, 1.59, 1.52, 1.5, 1.45, 1.44, 1.41];

const diff = wet.map((w, i) => w - swim[i]);
const df = diff.length - 1;
const se = sd(diff) / Math.sqrt(diff.length);
const t = mean(diff) / se;
const margin = jStat.studentt.inv(0.975, df) * se;

console.log(`t = ${t.toFixed(2)}, df = ${df}, p = ${tTwoSided(t, df).toPrecision(2)}`);
console.log(`95% CI for the difference: (${(mean(diff) - margin).toFixed(3)}, ${(mean(diff) + margin).toFixed(3)})`);
