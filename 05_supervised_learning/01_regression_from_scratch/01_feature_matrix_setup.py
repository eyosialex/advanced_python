"""Step 5.1.1: Feature Matrix Setup & Normal Equation (Pseudoinverse).

Topics covered:
- Constructing a multi-feature matrix `X` (n observations x p features)
- Adding a leading column of 1s (design matrix) to represent the intercept `beta_0`
- Solving for parameters via Moore-Penrose pseudoinverse:
      beta = pinv(X^T @ X) @ X^T @ y
- Evaluating predictions using SSE, MSE, RMSE, and R^2
"""

import numpy as np

# 1. Raw feature matrix (4 observations, 3 features) and target vector y
X_raw = np.array([
    [2, 7, 1],
    [4, 8, 2],
    [6, 7, 3],
    [8, 9, 4],
], dtype=float)
y = np.array([60, 75, 85, 95], dtype=float)

print("Raw features (X_raw):\n", X_raw)
print("Target (y):", y)
print("Shape (observations, features):", X_raw.shape)

# 2. Prepend a column of 1s for the intercept term (bias)
X = np.column_stack((np.ones(len(X_raw)), X_raw))
print("\nDesign matrix X (with intercept column):\n", X)

# 3. Closed-form least-squares solution using pseudoinverse (safe even if X^T X is singular)
beta = np.linalg.pinv(X.T @ X) @ X.T @ y
print("\nLearned parameters (beta = [intercept, w1, w2, w3]):\n", beta)

# 4. Generate predictions and compute evaluation metrics
y_pred = X @ beta
errors = y - y_pred

sse = np.sum(errors ** 2)
mse = np.mean(errors ** 2)
rmse = np.sqrt(mse)
sst = np.sum((y - np.mean(y)) ** 2)
r_squared = 1.0 - (sse / sst)

print("\nPredictions:", y_pred)
print(f"SSE:  {sse:.6f}")
print(f"MSE:  {mse:.6f}")
print(f"RMSE: {rmse:.6f}")
print(f"R^2:  {r_squared:.6f}")
