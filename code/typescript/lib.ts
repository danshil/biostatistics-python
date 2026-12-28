import { readFileSync } from "node:fs";
import jStat from "jstat";

export const sum = (x: number[]) => x.reduce((a, b) => a + b, 0);
export const mean = (x: number[]) => sum(x) / x.length;
export const variance = (x: number[]) => {
  const m = mean(x);
  return sum(x.map((v) => (v - m) ** 2)) / (x.length - 1);
};
export const sd = (x: number[]) => Math.sqrt(variance(x));

/** Two-sided p-value for a t-statistic. */
export const tTwoSided = (t: number, df: number) =>
  2 * jStat.studentt.cdf(-Math.abs(t), df);

/** Split one CSV line, keeping commas inside "quoted fields". */
const splitLine = (line: string) =>
  [...line.matchAll(/(?:^|,)(?:"([^"]*)"|([^,]*))/g)].map((m) => m[1] ?? m[2]);

/** Read a dataset from ../data as one object per row. */
export function readCsv(name: string): Record<string, string>[] {
  const text = readFileSync(new URL(`../data/${name}.csv`, import.meta.url), "utf8");
  const [head, ...rows] = text.trim().split(/\r?\n/).map(splitLine);
  return rows.map((r) => Object.fromEntries(head.map((h, i) => [h, r[i]])));
}

/** Invert a square matrix by Gauss-Jordan elimination. */
function invert(m: number[][]): number[][] {
  const n = m.length;
  const a = m.map((row, i) => [...row, ...row.map((_, j) => (i === j ? 1 : 0))]);
  for (let c = 0; c < n; c++) {
    let p = c;
    for (let r = c + 1; r < n; r++) if (Math.abs(a[r][c]) > Math.abs(a[p][c])) p = r;
    [a[c], a[p]] = [a[p], a[c]];
    const d = a[c][c];
    a[c] = a[c].map((v) => v / d);
    for (let r = 0; r < n; r++) {
      if (r === c) continue;
      const f = a[r][c];
      a[r] = a[r].map((v, j) => v - f * a[c][j]);
    }
  }
  return a.map((row) => row.slice(n));
}

/** Least squares: b = (X'X)^-1 X'y. Each row of X starts with 1 for the intercept. */
export function ols(X: number[][], y: number[]) {
  const k = X[0].length;
  const idx = [...Array(k).keys()];
  const XtXinv = invert(idx.map((i) => idx.map((j) => sum(X.map((r) => r[i] * r[j])))));
  const Xty = idx.map((i) => sum(X.map((r, n) => r[i] * y[n])));
  const b = XtXinv.map((row) => sum(row.map((v, j) => v * Xty[j])));
  const predict = (x: number[]) => sum(x.map((v, j) => v * b[j]));
  const rss = sum(X.map((r, n) => (y[n] - predict(r)) ** 2));
  const tss = variance(y) * (y.length - 1);
  const df = y.length - k;
  const mse = rss / df;
  const se = idx.map((j) => Math.sqrt(mse * XtXinv[j][j]));
  const t = b.map((v, j) => v / se[j]);
  return {
    b, se, t, df, mse, XtXinv, predict,
    p: t.map((v) => tTwoSided(v, df)),
    r2: 1 - rss / tss,
    adjR2: 1 - mse / variance(y),
  };
}

export function printFit(names: string[], fit: ReturnType<typeof ols>) {
  names.forEach((name, j) =>
    console.log(name.padEnd(14), fit.b[j].toFixed(4), fit.se[j].toFixed(4),
      fit.t[j].toFixed(2), fit.p[j].toFixed(4)));
}
