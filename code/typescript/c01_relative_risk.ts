const groups = {
  avoidance: { fail: 36, total: 263 },
  consumption: { fail: 5, total: 267 },
};

const risk = (g: { fail: number; total: number }) => g.fail / g.total;
console.log(`RR = ${(risk(groups.avoidance) / risk(groups.consumption)).toFixed(2)}`);
