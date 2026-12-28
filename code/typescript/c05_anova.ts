import jStat from "jstat";
import { mean, readCsv, sum, tTwoSided, variance } from "./lib.ts";

const famuss = readCsv("famuss");
const all = famuss.map((r) => Number(r["ndrm.ch"]));
const groups = [...Map.groupBy(famuss, (r) => r["actn3.r577x"])]
  .map(([name, rows]) => ({ name, x: rows.map((r) => Number(r["ndrm.ch"])) }))
  .sort((a, b) => a.name.localeCompare(b.name));

const [n, k, grandMean] = [all.length, groups.length, mean(all)];
const msg = sum(groups.map((g) => g.x.length * (mean(g.x) - grandMean) ** 2)) / (k - 1);
const mse = sum(groups.map((g) => (g.x.length - 1) * variance(g.x))) / (n - k);
const F = msg / mse;
console.log(`F = ${F.toFixed(2)}, p = ${(1 - jStat.centralF.cdf(F, k - 1, n - k)).toFixed(3)}`);

const pairs = groups.flatMap((a, i) => groups.slice(i + 1).map((b) => [a, b] as const));
for (const [a, b] of pairs) {
  const se = Math.sqrt(mse * (1 / a.x.length + 1 / b.x.length));
  const p = tTwoSided((mean(a.x) - mean(b.x)) / se, n - k);
  console.log(`${a.name} vs ${b.name}: adjusted p = ${Math.min(1, p * pairs.length).toFixed(2)}`);
}
