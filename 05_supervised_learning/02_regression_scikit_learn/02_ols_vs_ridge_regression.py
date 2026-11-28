"""Step 5.2.2: OLS vs. Ridge Regression — Variance Reduction Demonstration.

Compares Ordinary Least Squares (`LinearRegression`) against Ridge Regression
(`Ridge(alpha=0.1)`) on a tiny noisy dataset:
- Gray lines show fits on 6 noisy perturbations of the training data.
- Notice how OLS slopes vary widely (high variance), whereas Ridge stays
  much more stable (lower variance due to L2 coefficient shrinkage).
"""

import matplotlib.pyplot as plt
import numpy as np
from sklearn import linear_model

X_train = np.c_[0.5, 1].T
y_train = [0.5, 1]
X_test = np.c_[0, 2].T

rng = np.random.default_rng(0)

models = {
    "Ordinary Least Squares (OLS)": linear_model.LinearRegression(),
    "Ridge Regression (alpha=0.1)": linear_model.Ridge(alpha=0.1),
}

for name, model in models.items():
    fig, ax = plt.subplots(figsize=(5, 3.5))

    # Fit on 6 slightly perturbed noisy training sets to visualize model variance
    for _ in range(6):
        noisy_X = 0.1 * rng.normal(size=(2, 1)) + X_train
        model.fit(noisy_X, y_train)
        ax.plot(X_test, model.predict(X_test), color="gray", alpha=0.8)
        ax.scatter(noisy_X, y_train, s=12, c="gray", marker="o", zorder=10)

    # Fit on the clean training data (blue reference line)
    model.fit(X_train, y_train)
    ax.plot(X_test, model.predict(X_test), linewidth=2, color="blue", label="Clean fit")
    ax.scatter(X_train, y_train, s=50, c="red", marker="+", zorder=10, label="Clean data")

    ax.set_title(name)
    ax.set_xlim(0, 2)
    ax.set_ylim(0, 1.6)
    ax.set_xlabel("X")
    ax.set_ylabel("y")
    ax.legend()
    fig.tight_layout()

plt.show()
