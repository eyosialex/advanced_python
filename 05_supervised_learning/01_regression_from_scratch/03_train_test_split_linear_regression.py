"""Step 5.1.3: Train/Test Split, Feature Scaling, and Gradient Descent Linear Regression.

Demonstrates an end-to-end supervised regression workflow from scratch:
1. Generate synthetic house price data: `price = 30 + 15 * house_size + 2 * room_no`
2. Shuffle and split into 80% training and 20% testing sets
3. Standardize features using ONLY training mean & std (to avoid data leakage)
4. Optimize parameters `beta` with Batch Gradient Descent
5. Evaluate generalization on the unseen test set via Train vs. Test MSE
"""

import numpy as np

# 1. Create reproducible synthetic dataset
rng = np.random.default_rng(42)
n_samples = 100
house_size = rng.uniform(30, 300, n_samples)
room_no = rng.integers(1, 6, n_samples)

price = 30 + 15 * house_size + 2 * room_no
y = price.reshape(-1, 1)

# Design matrix: [1, house_size, room_no]
X = np.column_stack((np.ones(n_samples), house_size, room_no))

# 2. Random 80/20 train-test split
indices = rng.permutation(n_samples)
train_size = int(0.8 * n_samples)
test_size = n_samples - train_size

train_idx = indices[:train_size]
test_idx = indices[train_size:]

X_train, y_train = X[train_idx].copy(), y[train_idx].copy()
X_test, y_test = X[test_idx].copy(), y[test_idx].copy()

# 3. Standardize feature columns (skip column 0, which is the intercept)
# Important: fit mean/std on X_train only, then apply the same transform to X_test.
mu = X_train[:, 1:].mean(axis=0)
sigma = X_train[:, 1:].std(axis=0)
sigma[sigma == 0] = 1.0

X_train[:, 1:] = (X_train[:, 1:] - mu) / sigma
X_test[:, 1:] = (X_test[:, 1:] - mu) / sigma

# 4. Train with Batch Gradient Descent
learning_rate = 0.05
epochs = 1000
beta = np.zeros((X_train.shape[1], 1))

for _ in range(epochs):
    y_pred_train = X_train @ beta
    error = y_pred_train - y_train
    gradient = (2.0 / len(y_train)) * (X_train.T @ error)
    beta -= learning_rate * gradient

# 5. Evaluate on training and unseen test sets
train_pred = X_train @ beta
test_pred = X_test @ beta

train_mse = np.mean((train_pred - y_train) ** 2)
test_mse = np.mean((test_pred - y_test) ** 2)

print(f"Train size: {train_size}, Test size: {test_size}")
print("\nMatrix shapes:")
print("  X_train:", X_train.shape, "| y_train:", y_train.shape)
print("  X_test: ", X_test.shape,  "| y_test: ", y_test.shape)
print("  beta:   ", beta.shape)

# Convert scaled parameters back to original feature units for verification
orig_weights = beta[1:, 0] / sigma
orig_intercept = beta[0, 0] - np.dot(mu / sigma, beta[1:, 0])
print("\nLearned parameters (standardized space):", beta.ravel())
print(
    f"Recovered original-scale formula: "
    f"price = {orig_intercept:.2f} + {orig_weights[0]:.2f}*size + {orig_weights[1]:.2f}*rooms"
)
print(f"\nTraining MSE: {train_mse:.6e}")
print(f"Testing MSE:  {test_mse:.6e}")
