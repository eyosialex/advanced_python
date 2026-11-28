"""Step 5.3.1: Logistic Regression & Regularization Penalties (L1, Elastic-Net, L2).

Classifies handwritten digits (`load_digits`) into small (<= 4) vs. large (> 4)
and compares how L1, Elastic-Net, and L2 regularization affect weight sparsity
and classification accuracy across inverse regularization strengths `C`.
"""

# Authors: The scikit-learn developers
# SPDX-License-Identifier: BSD-3-Clause

import matplotlib.pyplot as plt
import numpy as np
from sklearn import datasets
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

# 1. Load 8x8 digit images (1797 samples, 64 pixel features)
X, y = datasets.load_digits(return_X_y=True)
print("Sample 0 pixel vector:\n", X[0])

# Preview the first digit image
plt.imshow(X[0].reshape(8, 8), cmap="gray_r")
plt.title(f"Sample Digit (True label: {y[0]})")
plt.show()

# Standardize pixel intensities and convert problem to binary classification (digit > 4)
X = StandardScaler().fit_transform(X)
y = (y > 4).astype(int)

l1_ratio = 0.5  # Balance between L1 and L2 in Elastic-Net
fig, axes = plt.subplots(3, 3, figsize=(8, 8))

# 2. Compare L1, Elastic-Net, and L2 across C = 1, 0.1, 0.01 (smaller C = stronger penalty)
for i, (C, axes_row) in enumerate(zip((1, 0.1, 0.01), axes)):
    clf_l1 = LogisticRegression(C=C, l1_ratio=1, tol=0.01, solver="saga")
    clf_l2 = LogisticRegression(C=C, l1_ratio=0, tol=0.01, solver="saga")
    clf_en = LogisticRegression(C=C, l1_ratio=l1_ratio, tol=0.01, solver="saga")

    clf_l1.fit(X, y)
    clf_l2.fit(X, y)
    clf_en.fit(X, y)

    coef_l1 = clf_l1.coef_.ravel()
    coef_l2 = clf_l2.coef_.ravel()
    coef_en = clf_en.coef_.ravel()

    print(f"\nC = {C:.2f}")
    print(f"{'Sparsity (L1):':<35} {np.mean(coef_l1 == 0) * 100:.2f}%")
    print(f"{'Sparsity (Elastic-Net):':<35} {np.mean(coef_en == 0) * 100:.2f}%")
    print(f"{'Sparsity (L2):':<35} {np.mean(coef_l2 == 0) * 100:.2f}%")
    print(f"{'Accuracy (L1):':<35} {clf_l1.score(X, y):.2f}")
    print(f"{'Accuracy (Elastic-Net):':<35} {clf_en.score(X, y):.2f}")
    print(f"{'Accuracy (L2):':<35} {clf_l2.score(X, y):.2f}")

    if i == 0:
        axes_row[0].set_title("L1 Penalty")
        axes_row[1].set_title(f"Elastic-Net\nl1_ratio = {l1_ratio}")
        axes_row[2].set_title("L2 Penalty")

    # Visualize |weights| reshaped back to the 8x8 pixel grid
    for ax, coefs in zip(axes_row, [coef_l1, coef_en, coef_l2]):
        ax.imshow(
            np.abs(coefs.reshape(8, 8)),
            interpolation="nearest",
            cmap="binary",
            vmax=1,
            vmin=0,
        )
        ax.set_xticks(())
        ax.set_yticks(())

    axes_row[0].set_ylabel(f"C = {C}")

plt.suptitle("Logistic Regression Learned Pixel Weights by Penalty & C")
plt.tight_layout()
plt.show()
