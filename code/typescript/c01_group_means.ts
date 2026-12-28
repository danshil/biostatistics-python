import { mean, readCsv } from "./lib.ts";

const groups = ["Hispanic", "White not Hispanic"];
const dds = readCsv("dds.discr").filter((r) => groups.includes(r.ethnicity));
const spend = (rows: typeof dds) => Math.round(mean(rows.map((r) => Number(r.expenditures))));

for (const [ethnicity, rows] of Map.groupBy(dds, (r) => r.ethnicity)) {
  console.log(ethnicity, rows.length, spend(rows));
}
// The same comparison within each age cohort
for (const [key, rows] of Map.groupBy(dds, (r) => `${r["age.cohort"]} | ${r.ethnicity}`)) {
  console.log(key, spend(rows));
}
