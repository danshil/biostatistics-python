import jStat from "jstat";
import { sum } from "./lib.ts";

// African American, Asian, Caucasian, Other
const observed = [27, 55, 467, 46];
const census = [0.128, 0.01, 0.804, 0.058];

const expected = census.map((p) => p * sum(observed));
const chiSq = sum(observed.map((o, i) => (o - expected[i]) ** 2 / expected[i]));
const p = 1 - jStat.chisquare.cdf(chiSq, observed.length - 1);
console.log(`chi-square = ${chiSq.toFixed(1)}, p ${p < 0.001 ? "< 0.001" : `= ${p.toFixed(3)}`}`);
