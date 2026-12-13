# Attention Weight Change = Poison Detection
# Normal: Attention on Link = 0.2
# Attacked: Attention on Link = 0.9 - Sudden jump
normal = 0.2
attacked = 0.9
change = attacked - normal
print(f"Attention Change: {change}")
if change > 0.5:
    print("Alert: Model Poisoned!")
