import { tTwoSided } from "./lib.ts";

type Summary = { mean: number; sd: number; n: number };

function welch(a: Summary, b: Summary) {
  const [va, vb] = [a.sd ** 2 / a.n, b.sd ** 2 / b.n];
  const t = (a.mean - b.mean) / Math.sqrt(va + vb);
  // The exact degrees of freedom, rather than min(n1 - 1, n2 - 1)
  const df = (va + vb) ** 2 / (va ** 2 / (a.n - 1) + vb ** 2 / (b.n - 1));
  return { t, df, p: tTwoSided(t, df) };
}

const { t, df, p } = welch({ mean: 7.18, sd: 1.6, n: 100 }, { mean: 6.78, sd: 1.43, n: 50 });
console.log(`t = ${t.toFixed(2)}, df = ${df.toFixed(1)}, p = ${p.toFixed(3)}`);
