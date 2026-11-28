"""Step 5.2.4: Lasso Regularization Path (`lasso_path`).

Computes the exact Lasso coefficient trajectories across decreasing values of
regularization strength `alpha` (`[5.0, 1.0, 0.5]`). As `alpha` shrinks, more
coefficients become non-zero.
"""

import numpy as np
from sklearn.linear_model import lasso_path

X = np.array([[1, 2, 3.1], [2.3, 5.4, 4.3]]).T  # Shape: (3 samples, 2 features)
y = np.array([1, 2, 3.1])

alphas = [5.0, 1.0, 0.5]
alphas_out, coef_path, _ = lasso_path(X, y, alphas=alphas)

print("Alphas tested:", alphas_out)
print("Coefficient path (rows=features, cols=alphas):\n", coef_path)
