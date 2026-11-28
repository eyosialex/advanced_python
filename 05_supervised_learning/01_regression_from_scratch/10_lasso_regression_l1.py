"""Step 5.1.10: Lasso Regression (L1 Regularization) via Coordinate Descent.

Objective minimized:
    J(beta) = (1 / (2n)) * ||y - X @ beta||_2^2 + alpha * ||beta||_1

Key concepts demonstrated:
- Standardizing features and centering `y` so the intercept is fitted cleanly
- Coordinate Descent: updating one weight `beta[j]` at a time
- Soft-thresholding operator: shrinks small coefficients to EXACT zero,
  performing automatic feature selection (here `x3` is pure noise)
"""

import numpy as np

# 1. Create synthetic dataset where x3 is irrelevant noise
rng = np.random.default_rng(42)
n = 300

x1 = rng.normal(size=n)
x2 = rng.normal(size=n)
x3 = rng.normal(size=n)  # Irrelevant feature (true coefficient = 0)

y = 4 + 3 * x1 - 2 * x2 + rng.normal(0, 0.5, n)

# 2. Standardize features and center target y
X_features = np.column_stack((x1, x2, x3))
mu = X_features.mean(axis=0)
sigma = X_features.std(axis=0)
X_scaled = (X_features - mu) / sigma

y_mean = y.mean()
y_centered = y - y_mean

# 3. Coordinate Descent with soft-thresholding
alpha = 0.1
epochs = 5000
n_samples, n_features = X_scaled.shape
beta = np.zeros(n_features)

for _ in range(epochs):
    for j in range(n_features):
        predictions = X_scaled @ beta

        # Partial residual excluding feature j's current contribution
        residual_without_j = y_centered - predictions + X_scaled[:, j] * beta[j]

        rho = np.dot(X_scaled[:, j], residual_without_j) / n_samples
        z = np.dot(X_scaled[:, j], X_scaled[:, j]) / n_samples

        # Soft-thresholding update (L1 shrinkage)
        if rho > alpha:
            beta[j] = (rho - alpha) / z
        elif rho < -alpha:
            beta[j] = (rho + alpha) / z
        else:
            beta[j] = 0.0

# 4. Recover original-scale intercept & coefficients and evaluate
intercept = y_mean - np.dot(mu / sigma, beta)
beta_original = beta / sigma

y_pred = intercept + X_features @ beta_original
mse = np.mean((y - y_pred) ** 2)

print("True formula:          y = 4 + 3*x1 - 2*x2 + 0*x3")
print(f"Learned intercept:     {intercept:.4f}")
print("Learned coefficients: ", np.round(beta_original, 4))
print(f"Training MSE:          {mse:.4f}")
print("Zeroed coefficients:  ", int(np.sum(beta == 0)))
