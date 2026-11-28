"""Step 5.1.9: Ridge Regression (L2 Regularization) from Scratch.

Objective minimized:
    J(beta) = (1 / n) * ||X @ beta - y||_2^2 + lambda * ||beta[1:]||_2^2

Note:
- Matrix `D` is the identity matrix with `D[0, 0] = 0` so the intercept `beta[0]`
  is NOT penalized (standard practice in Ridge regression).
- Gradient:
    grad = (2 / n) * X^T @ (X @ beta - y) + 2 * lambda * (D @ beta)
"""

import numpy as np

# 1. Sample dataset with 2 features
x1 = np.array([1, 2, 3, 4, 5], dtype=float)
x2 = np.array([2, 1, 4, 3, 5], dtype=float)
y = np.array([5, 7, 10, 11, 14], dtype=float).reshape(-1, 1)

X = np.column_stack((np.ones(len(y)), x1, x2))
n, p = X.shape

# 2. Penalty mask D (do not shrink the intercept beta[0])
D = np.eye(p)
D[0, 0] = 0.0

# 3. Hyperparameters and optimization
beta = np.zeros((p, 1))
learning_rate = 0.001
epochs = 3000
lambda_reg = 0.1

for _ in range(epochs):
    y_pred = X @ beta
    error = y_pred - y
    gradient = (2.0 / n) * (X.T @ error) + 2.0 * lambda_reg * (D @ beta)
    beta = beta - learning_rate * gradient

# 4. Evaluate MSE, L2 penalty, and total regularized objective
final_pred = X @ beta
mse = np.mean((final_pred - y) ** 2)
l2_penalty = lambda_reg * float((beta.T @ D @ beta).item())
total_loss = mse + l2_penalty

print("Learned parameters (Ridge):\n", beta)
print(f"MSE:          {mse:.6f}")
print(f"L2 Penalty:   {l2_penalty:.6f}")
print(f"Total Loss:   {total_loss:.6f}")
