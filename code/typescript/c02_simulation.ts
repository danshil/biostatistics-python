const n = 1_000_000;
let positives = 0;
let truePositives = 0;

for (let i = 0; i < n; i++) {
  const cancer = Math.random() < 0.0035;
  // P(positive) is 0.89 with cancer and 0.07 without
  if (Math.random() < (cancer ? 0.89 : 0.07)) {
    positives++;
    if (cancer) truePositives++;
  }
}
console.log(`P(cancer | positive) is about ${(truePositives / positives).toFixed(3)}`);
