import { ols, printFit, readCsv } from "./lib.ts";

const prevend = readCsv("prevend.samp");
const X = prevend.map((r) => [1, Number(r.Statin), Number(r.Age)]);
const y = prevend.map((r) => Number(r.RFFT));

const fit = ols(X, y);
printFit(["(Intercept)", "Statin", "Age"], fit);
console.log(`R-squared = ${fit.r2.toFixed(4)}, adjusted = ${fit.adjR2.toFixed(4)}`);
