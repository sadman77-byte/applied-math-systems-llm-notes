import numpy as np
logits = np.array([2.0, 1.0, 0.1])
exp = np.exp(logits)
softmax = exp / np.sum(exp)
print(f"Softmax: {softmax}")
print(f"First word prob: {softmax[0]*100:.1f}%")
# Loss = -log(prob of correct)
loss = -np.log(softmax[0])
print(f"Loss: {loss:.3f}")
