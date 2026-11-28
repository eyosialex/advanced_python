"""Step 6.2.2: Principal Component Analysis (PCA) Step-by-Step from Scratch.

Walks through all 5 core steps of PCA using NumPy:
1. Mean-center every feature (`X_c = X - mu`)
2. Compute the sample covariance matrix (`C = np.cov(X_c, rowvar=False)`)
3. Compute eigenvalues & eigenvectors (`np.linalg.eigh(C)`)
4. Sort eigenvectors from largest eigenvalue to smallest
5. Project `X_c` onto the top `k=2` principal components (`Z = X_c @ V_k`)
   and verify how much total variance is retained
"""

import numpy as np

# 1. Student dataset (Columns: Study hours, Exam score, Attendance)
data = np.array([
    [2, 50, 60],
    [3, 60, 65],
    [4, 70, 70],
    [5, 80, 75],
    [6, 90, 80],
], dtype=float)

print("Original Data (5 samples x 3 features):\n", data)

# 2. Compute feature means and mean-center the dataset
mean = np.mean(data, axis=0)
centered_data = data - mean
print("\nCentered Data (X - mu):\n", centered_data)

# 3. Sample covariance matrix (rowvar=False -> columns are features)
cov_matrix = np.cov(centered_data, rowvar=False)
print("\nCovariance Matrix:\n", cov_matrix)

# 4. Eigendecomposition of the symmetric covariance matrix
eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)

# Sort eigenvalues & corresponding eigenvectors in descending order
indices = np.argsort(eigenvalues)[::-1]
eigenvalues = eigenvalues[indices]
eigenvectors = eigenvectors[:, indices]

print("\nSorted Eigenvalues (variance along each principal axis):", eigenvalues)
print("\nSorted Eigenvectors (columns = principal directions):\n", eigenvectors)

# 5. Explained variance ratio per component
explained_variance = eigenvalues / np.sum(eigenvalues)
print("\nExplained Variance Ratio:", np.round(explained_variance, 6))

# 6. Project from 3D down to 2D using the top 2 principal components
k = 2
selected_vectors = eigenvectors[:, :k]
pca_data = centered_data @ selected_vectors

print(f"\nSelected Top {k} Eigenvectors:\n", selected_vectors)
print(f"\nTransformed {k}D PCA Data:\n", pca_data)

# 7. Verify variance retained & shape reduction
retained_ratio = np.sum(explained_variance[:k])
print(f"\nOriginal Shape: {data.shape} -> Reduced Shape: {pca_data.shape}")
print(f"Total Variance Retained with {k} components: {retained_ratio:.2%}")
