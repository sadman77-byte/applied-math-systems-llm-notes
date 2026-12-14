import numpy as np

# --- Vector ---
v1 = np.array([2, 3])
v2 = np.array([4, 1])

# Dot Product: v1 . v2 = 2*4 + 3*1 = 11
dot = np.dot(v1, v2)

# Norm: ||v1|| = sqrt(2^2 + 3^2) = sqrt(13)
norm = np.linalg.norm(v1)

# --- Matrix ---
A = np.array([[1, 2],
              [3, 4]])
B = np.array([[5, 6],
              [7, 8]])

# Matrix Multiplication: A @ B
C = A @ B

# Matrix * Vector: A @ v1
Av = A @ v1

print("Dot:", dot)
print("Norm:", norm)
print("A @ B:\n", C)
print("A @ v1:", Av)
