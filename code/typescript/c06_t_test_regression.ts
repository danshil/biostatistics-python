import { mean, ols, readCsv, variance } from "./lib.ts";

const wdi = readCsv("wdi.2011")
  .filter((r) => r["sanit.access.num"] !== "")
  .map((r) => ({ high: Number(r["sanit.access.num"]), y: Math.log(Number(r["inf.mort"])) }));
const low = wdi.filter((r) => r.high === 0).map((r) => r.y);
const high = wdi.filter((r) => r.high === 1).map((r) => r.y);

const diff = mean(low) - mean(high);
const [n1, n2] = [low.length, high.length];
const [v1, v2] = [variance(low), variance(high)];

const pooledVar = ((n1 - 1) * v1 + (n2 - 1) * v2) / (n1 + n2 - 2);
console.log(`two-group t-test: t = ${(diff / Math.sqrt(pooledVar * (1 / n1 + 1 / n2))).toFixed(2)}, df = ${n1 + n2 - 2}`);

const [a, b] = [v1 / n1, v2 / n2];
const df = (a + b) ** 2 / (a ** 2 / (n1 - 1) + b ** 2 / (n2 - 1));
console.log(`Welch t-test:     t = ${(diff / Math.sqrt(a + b)).toFixed(2)}, df = ${df.toFixed(2)}`);

const fit = ols(wdi.map((r) => [1, r.high]), wdi.map((r) => r.y));
console.log(`regression slope: t = ${fit.t[1].toFixed(2)}`);
