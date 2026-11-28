"""Step 5.1.5: Gradient Descent with Loss Tracking & Convergence Visualization.

Records the Mean Squared Error (MSE) after every epoch of gradient descent and
plots the loss curve so we can verify smooth optimization convergence.
"""

import matplotlib.pyplot as plt
import numpy as np

# 1. Sample 1D regression data
x_raw = np.array([1, 2, 3, 4], dtype=float)
y = np.array([2, 3, 5, 4], dtype=float)

# Add intercept column of 1s
X = np.column_stack((np.ones(len(x_raw)), x_raw))
n = len(y)

# 2. Hyperparameters and initialization
epochs = 1000
learning_rate = 0.001
beta = np.zeros(X.shape[1])
loss_history = []

# 3. Gradient descent loop tracking MSE each epoch
for _ in range(epochs):
    y_pred = X @ beta
    error = y_pred - y
    gradient = (2.0 / n) * (X.T @ error)
    beta = beta - learning_rate * gradient

    updated_pred = X @ beta
    mse = np.mean((y - updated_pred) ** 2)
    loss_history.append(mse)

print("Learned parameters [intercept, slope]:", beta)
print("Final predictions:", X @ beta)
print(f"Initial MSE: {loss_history[0]:.4f} -> Final MSE: {loss_history[-1]:.4f}")

# 4. Plot training loss over epochs
plt.figure(figsize=(8, 4))
plt.plot(range(1, epochs + 1), loss_history)
plt.xlabel("Epoch")
plt.ylabel("Mean Squared Error (Loss)")
plt.title("Gradient Descent Convergence Curve")
plt.grid(True)
plt.tight_layout()
plt.show()
