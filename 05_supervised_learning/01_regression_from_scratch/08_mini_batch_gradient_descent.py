"""Step 5.1.8: Mini-Batch Gradient Descent for Linear Regression.

Mini-Batch Gradient Descent balances Batch GD (stable, slower per step) and
SGD (noisy, fast per step) by computing gradients on small batches of size `B`:
    gradient = (2 / len(X_batch)) * X_batch.T @ (X_batch @ beta - y_batch)
"""

import numpy as np

rng = np.random.default_rng(42)

X = np.array([
    [1, 2, 7, 1],
    [1, 4, 8, 2],
    [1, 6, 7, 3],
    [1, 8, 9, 4],
], dtype=float)
y = np.array([60, 75, 85, 95], dtype=float)

n_samples, n_features = X.shape
epochs = 2000
batch_size = 2
learning_rate = 0.001
beta = np.zeros(n_features)

for _ in range(epochs):
    # Shuffle samples at the start of every epoch before slicing mini-batches
    perm = rng.permutation(n_samples)
    X_shuffled = X[perm]
    y_shuffled = y[perm]

    for start in range(0, n_samples, batch_size):
        end = min(start + batch_size, n_samples)
        X_batch = X_shuffled[start:end]
        y_batch = y_shuffled[start:end]

        y_pred_batch = X_batch @ beta
        error_batch = y_pred_batch - y_batch
        gradient = (2.0 / len(X_batch)) * (X_batch.T @ error_batch)
        beta = beta - learning_rate * gradient

final_pred = X @ beta
mse = np.mean((y - final_pred) ** 2)

print("Learned parameters (Mini-Batch GD):", beta)
print("Actual targets (y):                ", y)
print("Predicted values:                  ", final_pred)
print(f"Final Training MSE:                 {mse:.6f}")
