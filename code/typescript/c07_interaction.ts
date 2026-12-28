import { ols, printFit, readCsv } from "./lib.ts";

const rows = readCsv("nhanes.samp.adult.500")
  .filter((r) => r.TotChol !== "") // drop missing cholesterol values
  .map((r) => ({ y: Number(r.TotChol), age: Number(r.Age), diabetes: Number(r.Diabetes === "Yes") }));

// The interaction is just another column: the product of the two predictors
const X = rows.map((r) => [1, r.age, r.diabetes, r.age * r.diabetes]);
printFit(["(Intercept)", "Age", "Diabetes", "Age:Diabetes"], ols(X, rows.map((r) => r.y)));
