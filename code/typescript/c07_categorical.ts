import { ols, printFit, readCsv } from "./lib.ts";

const levels = ["Primary", "LowerSecond", "HigherSecond", "Univ"];
const prevend = readCsv("prevend.samp");

// One 0/1 indicator column per level, leaving out the reference level (Primary)
const X = prevend.map((r) => [1, ...levels.slice(1).map((_, i) => Number(Number(r.Education) === i + 1))]);
printFit(["(Intercept)", ...levels.slice(1)], ols(X, prevend.map((r) => Number(r.RFFT))));
