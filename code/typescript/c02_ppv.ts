function predictiveValues(prevalence: number, sensitivity: number, specificity: number) {
  const truePos = sensitivity * prevalence;
  const falsePos = (1 - specificity) * (1 - prevalence);
  const trueNeg = specificity * (1 - prevalence);
  const falseNeg = (1 - sensitivity) * prevalence;
  return { ppv: truePos / (truePos + falsePos), npv: trueNeg / (trueNeg + falseNeg) };
}

const { ppv, npv } = predictiveValues(1 / 800, 0.98, 0.995);
console.log(`PPV = ${ppv.toFixed(3)}, NPV = ${npv.toFixed(6)}`);

// Same test, different populations: PPV depends heavily on prevalence
for (const prevalence of [0.001, 0.01, 0.1, 0.3]) {
  console.log(prevalence, predictiveValues(prevalence, 0.98, 0.995).ppv.toFixed(3));
}
