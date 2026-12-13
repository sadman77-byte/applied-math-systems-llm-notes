# Embedding: Word -> Vector
# Phishing and Real email are close but not same
phishing_vec = [0.9, 0.1, 0.8]
real_vec = [0.8, 0.2, 0.7]
# Cosine distance
import numpy as np
dist = np.linalg.norm(np.array(phishing_vec) - np.array(real_vec))
print(f"Distance: {dist:.3f} - Close but different")
