fail = {"avoidance": 36, "consumption": 5}
total = {"avoidance": 263, "consumption": 267}

risk = {group: fail[group] / total[group] for group in fail}
print(f"RR = {risk['avoidance'] / risk['consumption']:.2f}")
