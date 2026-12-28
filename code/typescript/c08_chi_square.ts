import jStat from "jstat";
import { sum } from "./lib.ts";

// Rows: genotypes CC, CT, TT. Columns: African Am, Asian, Caucasian, Hispanic, Other
const observed = [
  [16, 21, 125, 4, 7],
  [6, 18, 216, 10, 11],
  [5, 16, 126, 9, 5],
];
const rowSums = observed.map(sum);
const colSums = observed[0].map((_, j) => sum(observed.map((row) => row[j])));
const total = sum(rowSums);

const residuals = observed.map((row, i) => row.map((o, j) => {
  const expected = (rowSums[i] * colSums[j]) / total;
  return (o - expected) / Math.sqrt(expected);
}));
const chiSq = sum(residuals.flat().map((r) => r ** 2));
const df = (rowSums.length - 1) * (colSums.length - 1);
console.log(`chi-square = ${chiSq.toFixed(1)}, df = ${df}, p = ${(1 - jStat.chisquare.cdf(chiSq, df)).toFixed(4)}`);

// R: pchisq(19.4, df = 8, lower.tail = FALSE)
console.log((1 - jStat.chisquare.cdf(19.4, 8)).toFixed(6));
