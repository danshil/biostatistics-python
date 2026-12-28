import { mean, sd, sum } from "./lib.ts";

const x = [1, 2, 3];
const y = [5, 4, 0];

const [mx, my, sx, sy] = [mean(x), mean(y), sd(x), sd(y)];
const products = x.map((xi, i) => ((xi - mx) / sx) * ((y[i] - my) / sy));
console.log(`r = ${(sum(products) / (x.length - 1)).toFixed(4)}`);
