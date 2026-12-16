import math

# --- Given Values ---
x = [1, -1]              # Input
W = [0.5, -0.5]          # Weights
b = 0.0                  # Bias
y = 0                    # Target (ebar 0)
eta = 0.1                # Learning rate

def sigmoid(z):
    return 1 / (1 + math.exp(-z))

# --- 1. Forward Pass ---
z = W[0]*x[0] + W[1]*x[1] + b
y_hat = sigmoid(z)
print(f"Forward: z = {z:.4f}, y_hat = {y_hat:.4f}")

# --- 2. Loss: Binary Cross-Entropy ---
# L = -[ y*ln(y_hat) + (1-y)*ln(1-y_hat) ]
# y=0 hole: L = -ln(1-y_hat)
L = -(y * math.log(y_hat) + (1 - y) * math.log(1 - y_hat))
print(f"Loss (BCE): L = {L:.4f}")

# --- 3. Backward Pass ---
# For BCE + Sigmoid: delta = y_hat - y
delta = y_hat - y
grad_W = [delta * x[0], delta * x[1]]
grad_b = delta
print(f"Backward: delta = {delta:.4f}")
print(f"Gradient dL/dW = {grad_W}")

# --- 4. Update: One step of Gradient Descent ---
W_new = [W[0] - eta * grad_W[0], W[1] - eta * grad_W[1]]
b_new = b - eta * grad_b
print(f"Update: W_new = {W_new}")
print(f"Update: b_new = {b_new:.4f}")

# --- Check: Loss ki komlo? ---
z_new = W_new[0]*x[0] + W_new[1]*x[1] + b_new
y_hat_new = sigmoid(z_new)
L_new = -(y * math.log(y_hat_new) + (1 - y) * math.log(1 - y_hat_new))
print(f"After 1 step: y_hat_new = {y_hat_new:.4f}, L_new = {L_new:.4f}")
