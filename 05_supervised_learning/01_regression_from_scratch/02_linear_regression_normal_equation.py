"""Step 5.1.2: Simple Linear Regression via the Normal Equation.

Fits a 1-feature linear model `y_hat = beta_0 + beta_1 * x` using the exact
analytical solution:
    beta = (X^T @ X)^(-1) @ X^T @ y
"""

import numpy as np

# 1. Training data following y = 20 + 10 * x
x = np.array([1, 2, 3, 4, 5], dtype=float)
y = np.array([30, 40, 50, 60, 70], dtype=float)

# 2. Build the design matrix X = [1, x]
X = np.column_stack((np.ones(len(x)), x))
print("Design matrix X:\n", X)

# 3. Solve the Normal Equation directly via matrix inversion
beta = np.linalg.inv(X.T @ X) @ X.T @ y
print(f"\nLearned parameters -> intercept: {beta[0]:.4f}, slope: {beta[1]:.4f}")

# 4. Predict and evaluate fit quality
y_pred = X @ beta
errors = y - y_pred
sse = np.sum(errors ** 2)
mse = np.mean(errors ** 2)
sst = np.sum((y - np.mean(y)) ** 2)
r_squared = 1.0 - (sse / sst)

print("Predictions:", y_pred)
print("Residuals:  ", errors)
print(f"SSE: {sse:.6e} | MSE: {mse:.6e} | R^2: {r_squared:.6f}")
