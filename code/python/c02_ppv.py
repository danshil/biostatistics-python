def predictive_values(prevalence, sensitivity, specificity):
    true_pos = sensitivity * prevalence
    false_pos = (1 - specificity) * (1 - prevalence)
    true_neg = specificity * (1 - prevalence)
    false_neg = (1 - sensitivity) * prevalence
    return true_pos / (true_pos + false_pos), true_neg / (true_neg + false_neg)

ppv, npv = predictive_values(1 / 800, 0.98, 0.995)
print(f"PPV = {ppv:.3f}, NPV = {npv:.6f}")

# Same test, different populations: PPV depends heavily on prevalence
for prevalence in (0.001, 0.01, 0.1, 0.3):
    print(prevalence, round(predictive_values(prevalence, 0.98, 0.995)[0], 3))
