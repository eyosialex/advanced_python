"""Step 5.1.6: Batch Gradient Descent for Multiple Linear Regression.

Batch Gradient Descent computes the MSE gradient using ALL `n` training
examples at every iteration:
    gradient = (2 / n) * X^T @ (X @ beta - y)
"""

import numpy as np

# Design matrix (already includes leading 1s column for the intercept)
X = np.array([
    [1, 2, 7, 1],
    [1, 4, 8, 2],
    [1, 6, 7, 3],
    [1, 8, 9, 4],
], dtype=float)
y = np.array([60, 75, 85, 95], dtype=float)

beta = np.zeros(X.shape[1])
learning_rate = 0.001
epochs = 10000
n = len(X)

# Perform full-batch parameter updates
for _ in range(epochs):
    y_pred = X @ beta
    error = y_pred - y
    gradient = (2.0 / n) * (X.T @ error)
    beta = beta - learning_rate * gradient

final_pred = X @ beta
mse = np.mean((y - final_pred) ** 2)

print("Learned parameters (beta):", beta)
print("Actual targets (y):       ", y)
print("Predicted values:         ", final_pred)
print(f"Final Training MSE:        {mse:.6f}")
