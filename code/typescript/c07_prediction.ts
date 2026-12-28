import jStat from "jstat";
import { ols, readCsv, sum } from "./lib.ts";

const prevend = readCsv("prevend.samp");
const fit = ols(prevend.map((r) => [1, Number(r.Statin), Number(r.Age)]),
  prevend.map((r) => Number(r.RFFT)));

const x0 = [1, 1, 67]; // intercept, statin user, age 67
const yHat = fit.predict(x0);
// x0' (X'X)^-1 x0 measures how far this person is from the centre of the data
const leverage = sum(x0.map((a, i) => sum(x0.map((b, j) => a * fit.XtXinv[i][j] * b))));
const tStar = jStat.studentt.inv(0.975, fit.df);

const show = (se: number) => `(${(yHat - tStar * se).toFixed(1)}, ${(yHat + tStar * se).toFixed(1)})`;
console.log(`prediction: ${yHat.toFixed(1)}`);
console.log(`95% CI for the mean:       ${show(Math.sqrt(fit.mse * leverage))}`);
console.log(`95% prediction interval:   ${show(Math.sqrt(fit.mse * (1 + leverage)))}`);
