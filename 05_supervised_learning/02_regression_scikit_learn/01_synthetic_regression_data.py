"""Step 5.2.1: Generating Synthetic Regression Datasets for Regularization Tests.

Uses `sklearn.datasets.make_regression` to generate a controlled dataset where:
- `n_samples=100` observations
- `n_features=10` total features
- `n_informative=8` features actually contribute to `y` (2 features have true weight 0)
- `coef=True` returns the ground-truth weight vector `w` for model comparison
"""

from sklearn.datasets import make_regression

X, y, true_weights = make_regression(
    n_samples=100,
    n_features=10,
    n_informative=8,
    coef=True,
    random_state=1,
)

print("Feature matrix shape:", X.shape)
print("Target vector shape: ", y.shape)
print("\nTrue coefficients (notice 2 zeros for non-informative features):")
print(true_weights)
