"""Step 5.1.11: Elastic Net Regression (L1 + L2) via Proximal Gradient Descent.

Objective minimized:
    J(beta) = MSE(beta) + lambda1 * ||beta[1:]||_1 + lambda2 * ||beta[1:]||_2^2

Combines:
- L2 penalty (Ridge): smooth shrinkage and stability with correlated features
- L1 penalty (Lasso): sparsity via soft-thresholding on non-intercept weights
"""

import numpy as np

# 1. Generate synthetic data with one irrelevant feature (true_beta[2] = 0.0)
rng = np.random.default_rng(42)
n = 200

X_features = rng.normal(size=(n, 3))
true_beta = np.array([3.0, -2.0, 0.0])
y = 5 + X_features @ true_beta + rng.normal(0, 0.5, n)

# 2. Standardize features and center target y
mu = X_features.mean(axis=0)
sigma = X_features.std(axis=0)
X_scaled = (X_features - mu) / sigma

y_mean = y.mean()
y_centered = y - y_mean

# 3. Prepend intercept column
X = np.column_stack((np.ones(n), X_scaled))

# 4. Regularization strengths and L2 mask (skip intercept)
lambda1 = 0.1  # L1 strength
lambda2 = 0.1  # L2 strength

D = np.eye(X.shape[1])
D[0, 0] = 0.0

beta = np.zeros(X.shape[1])
learning_rate = 0.05
epochs = 5000

# 5. Proximal Gradient Descent (MSE + L2 step, then L1 soft-thresholding)
for _ in range(epochs):
    predictions = X @ beta
    error = predictions - y_centered

    # Gradient of smooth part: MSE + L2 penalty
    gradient = (2.0 / n) * (X.T @ error) + 2.0 * lambda2 * (D @ beta)
    u = beta - learning_rate * gradient

    # Proximal step for L1 penalty (skip intercept beta[0])
    beta[0] = u[0]
    beta[1:] = np.sign(u[1:]) * np.maximum(np.abs(u[1:]) - learning_rate * lambda1, 0.0)

# 6. Recover original-scale parameters and evaluate
intercept = y_mean + beta[0] - np.dot(mu / sigma, beta[1:])
beta_original = beta[1:] / sigma

y_pred = intercept + X_features @ beta_original
mse = np.mean((y - y_pred) ** 2)

print("True formula:          y = 5 + 3*x1 - 2*x2 + 0*x3")
print(f"Learned intercept:     {intercept:.4f}")
print("Learned coefficients: ", np.round(beta_original, 4))
print(f"Training MSE:          {mse:.4f}")
