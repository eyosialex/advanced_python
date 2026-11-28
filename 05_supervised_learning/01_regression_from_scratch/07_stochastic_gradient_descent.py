"""Step 5.1.7: Stochastic Gradient Descent (SGD) for Linear Regression.

Unlike Batch Gradient Descent (which sums over all n samples per update),
SGD updates `beta` after EACH individual sample (xi, yi):
    y_pred_i = xi @ beta
    error_i  = y_pred_i - yi
    gradient = 2 * xi * error_i
"""

import numpy as np

rng = np.random.default_rng(42)

# Design matrix (leading column of 1s is the intercept term)
X = np.array([
    [1, 2, 7, 1],
    [1, 4, 8, 2],
    [1, 6, 7, 3],
    [1, 8, 9, 4],
], dtype=float)
y = np.array([60, 75, 85, 95], dtype=float)

n_samples, n_features = X.shape
epochs = 1000
learning_rate = 0.001
beta = np.zeros(n_features)

for _ in range(epochs):
    # Shuffle sample order each epoch to prevent cyclic bias in updates
    indices = rng.permutation(n_samples)
    for j in indices:
        xi = X[j]
        yi = y[j]

        y_pred_i = float(xi @ beta)
        error_i = y_pred_i - yi
        gradient = 2.0 * xi * error_i
        beta = beta - learning_rate * gradient

final_pred = X @ beta
mse = np.mean((y - final_pred) ** 2)

print("Learned parameters (SGD):", beta)
print("Actual targets (y):      ", y)
print("Predicted values:        ", final_pred)
print(f"Final Training MSE:       {mse:.6f}")
