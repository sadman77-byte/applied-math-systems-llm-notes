# L = λ * W
# SOC: λ=100 alerts/hour, W=10 min = 0.166 hour
lam = 100
W = 10/60
L = lam * W
print(f"Need Analysts: {L:.1f} -> 17 people")
