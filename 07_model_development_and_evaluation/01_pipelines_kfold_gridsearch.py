"""Step 7.1: End-to-End ML Model Development — Pipelines, K-Fold CV, GridSearch & Learning Curves.

Demonstrates production-grade Scikit-Learn model development best practices:
1. Train/test split to keep a strictly unseen evaluation set
2. `make_pipeline(StandardScaler(), Ridge())` so scaling happens inside each CV fold
   with zero data leakage
3. `KFold` + `GridSearchCV` to tune regularization strength `ridge__alpha`
4. Evaluating the best tuned pipeline on the held-out test set
5. Plotting a `learning_curve` (Training MSE vs. Validation MSE across dataset sizes)
   to diagnose bias (underfitting) vs. variance (overfitting)
"""

import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import GridSearchCV, KFold, learning_curve, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# 1. Generate synthetic house price dataset with Gaussian noise
rng = np.random.default_rng(42)
n = 100
house_size = rng.uniform(100, 1000, n)
room_no = rng.integers(1, 6, n)
X = np.column_stack((house_size, room_no))

noise = rng.normal(0, 20, n)
y = 15 + 50 * room_no + 10 * house_size + noise

# 2. Hold out 20% of data as an unseen test set
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. Build a leak-free Pipeline and hyperparameter grid
pipeline = make_pipeline(StandardScaler(), Ridge())
param_grid = {"ridge__alpha": [0.001, 0.01, 0.1, 1, 10, 100]}

cv = KFold(n_splits=5, shuffle=True, random_state=42)

search = GridSearchCV(
    estimator=pipeline,
    param_grid=param_grid,
    scoring="neg_mean_squared_error",
    cv=cv,
)

# 4. Run GridSearchCV and inspect results across alpha candidates
search.fit(X_train, y_train)
print("Best alpha:", search.best_params_["ridge__alpha"])
print(f"Best 5-Fold CV MSE: {-search.best_score_:.2f}\n")

print("Grid Search CV Results:")
for alpha, neg_mse in zip(
    search.cv_results_["param_ridge__alpha"],
    search.cv_results_["mean_test_score"],
):
    print(f"  alpha={alpha:<6} -> CV MSE={-neg_mse:.2f}")

# 5. Evaluate the winning model on the held-out test set
best_model = search.best_estimator_
test_pred = best_model.predict(X_test)
test_mse = mean_squared_error(y_test, test_pred)
print(f"\nHeld-Out Test MSE: {test_mse:.2f}")

# 6. Compute and plot the Learning Curve for the best tuned pipeline
train_sizes, train_scores, val_scores = learning_curve(
    best_model,
    X_train,
    y_train,
    train_sizes=np.linspace(0.2, 1.0, 5),
    cv=cv,
    scoring="neg_mean_squared_error",
)

train_mse = -train_scores.mean(axis=1)
val_mse = -val_scores.mean(axis=1)

print("\nTraining Size | Training MSE | Validation MSE")
for size, tr_err, val_err in zip(train_sizes, train_mse, val_mse):
    print(f"{size:13d} | {tr_err:12.2f} | {val_err:14.2f}")

plt.figure(figsize=(8, 5))
plt.plot(train_sizes, train_mse, marker="o", label="Training MSE")
plt.plot(train_sizes, val_mse, marker="o", label="Validation MSE")
plt.xlabel("Number of Training Examples")
plt.ylabel("Mean Squared Error")
plt.title("Ridge Regression Learning Curve (Best Pipeline)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
