// jstat ships without types; this declares just the parts used here.
declare module "jstat" {
  type Dist<P extends number[]> = {
    pdf(x: number, ...params: P): number;
    cdf(x: number, ...params: P): number;
    inv(p: number, ...params: P): number;
  };
  const jStat: {
    normal: Dist<[mean: number, sd: number]>;
    studentt: Dist<[df: number]>;
    chisquare: Dist<[df: number]>;
    centralF: Dist<[df1: number, df2: number]>;
    binomial: Dist<[n: number, p: number]>;
    poisson: Dist<[rate: number]>;
    hypgeom: Dist<[population: number, successes: number, draws: number]>;
    negbin: Dist<[r: number, p: number]>;
    combination(n: number, k: number): number;
  };
  export default jStat;
}
