"""Step 6.1.1: K-Means Clustering Basics with Scikit-Learn.

Demonstrates partitioning unlabeled 2D points into `K = 2` clusters:
- `init="k-means++"`: smart centroid initialization for faster, more reliable convergence
- `cluster_centers_`: coordinates of the learned cluster centroids
- `inertia_`: Within-Cluster Sum of Squares (WCSS) — total squared distance
  of every point to its assigned centroid
"""

import numpy as np
from sklearn.cluster import KMeans

# Unlabeled 2D points forming two natural groups
data = np.array([
    [1, 1],
    [2, 1],
    [1, 2],
    [8, 8],
    [9, 8],
    [8, 9],
], dtype=float)

# Fit K-Means with K=2 clusters
model = KMeans(
    n_clusters=2,
    init="k-means++",
    n_init=10,
    random_state=42,
)
labels = model.fit_predict(data)
centroids = model.cluster_centers_
wcss = model.inertia_

print("Cluster labels per point:", labels)
print("Cluster centroids:\n", centroids)
print(f"Within-Cluster Sum of Squares (WCSS / inertia): {wcss:.4f}")
