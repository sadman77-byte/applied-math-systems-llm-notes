# ICU 217: Prior 1%, Sensitivity 99%, False Positive 5%
prior = 0.01
sens = 0.99
fp = 0.05
# P(Disease|Positive) = P(Pos|Dis)*P(Dis) / P(Pos)
p_pos = sens*prior + fp*(1-prior)
posterior = (sens*prior) / p_pos
print(f"Posterior: {posterior*100:.1f}%")
# Result: 16.7% - Not 99%! This is Bayes.
