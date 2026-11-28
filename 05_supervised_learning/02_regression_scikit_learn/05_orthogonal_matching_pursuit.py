"""Step 5.2.5: Sparse Signal Recovery with Orthogonal Matching Pursuit (OMP).

Demonstrates greedy sparse linear modeling (`OrthogonalMatchingPursuit` and
`OrthogonalMatchingPursuitCV`) to recover a sparse 512-dimensional signal `w`
(only 17 non-zero coefficients) from 100 measurements `y = X @ w`.
"""

# Authors: The scikit-learn developers
# SPDX-License-Identifier: BSD-3-Clause

import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import make_sparse_coded_signal
from sklearn.linear_model import OrthogonalMatchingPursuit, OrthogonalMatchingPursuitCV

n_components, n_features = 512, 100
n_nonzero_coefs = 17

# 1. Generate sparse coded signal: y = X @ w with ||w||_0 = 17
y, X, w = make_sparse_coded_signal(
    n_samples=1,
    n_components=n_components,
    n_features=n_features,
    n_nonzero_coefs=n_nonzero_coefs,
    random_state=0,
)
X = X.T
(idx,) = w.nonzero()

# 2. Add Gaussian measurement noise (reproducible RNG)
rng = np.random.default_rng(0)
y_noisy = y + 0.05 * rng.standard_normal(len(y))

# 3. Plot true sparse signal and three OMP reconstructions
plt.figure(figsize=(8, 8))

plt.subplot(4, 1, 1)
plt.xlim(0, n_components)
plt.title("True Sparse Signal (17 non-zero weights)")
plt.stem(idx, w[idx])

# Noise-free recovery with known sparsity level
omp = OrthogonalMatchingPursuit(n_nonzero_coefs=n_nonzero_coefs)
omp.fit(X, y)
coef = omp.coef_
(idx_r,) = coef.nonzero()
plt.subplot(4, 1, 2)
plt.xlim(0, n_components)
plt.title("Recovered Signal (Noise-Free Measurements)")
plt.stem(idx_r, coef[idx_r])

# Noisy recovery with fixed sparsity
omp.fit(X, y_noisy)
coef = omp.coef_
(idx_r,) = coef.nonzero()
plt.subplot(4, 1, 3)
plt.xlim(0, n_components)
plt.title("Recovered Signal (Noisy Measurements, Fixed Sparsity)")
plt.stem(idx_r, coef[idx_r])

# Noisy recovery with sparsity automatically chosen via Cross-Validation
omp_cv = OrthogonalMatchingPursuitCV()
omp_cv.fit(X, y_noisy)
coef = omp_cv.coef_
(idx_r,) = coef.nonzero()
plt.subplot(4, 1, 4)
plt.xlim(0, n_components)
plt.title(f"Recovered Signal (Noisy + CV, chosen nonzero={omp_cv.n_nonzero_coefs_})")
plt.stem(idx_r, coef[idx_r])

plt.subplots_adjust(0.06, 0.04, 0.94, 0.90, 0.20, 0.45)
plt.suptitle("Sparse Signal Recovery with Orthogonal Matching Pursuit", fontsize=14)
plt.show()
