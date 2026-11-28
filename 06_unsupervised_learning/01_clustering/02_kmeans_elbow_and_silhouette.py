"""Step 6.1.2: Choosing K in K-Means — Elbow Method & Silhouette Analysis.

Evaluates K-Means across `K = 2..7` on a 9-point dataset with 3 natural groups:
- **Elbow Method (WCSS / inertia)**: look for the "bend" where adding more
  clusters stops giving a large drop in within-cluster squared distance.
- **Silhouette Score** (range [-1, +1]): measures how similar points are to
  their own cluster vs. the nearest neighboring cluster (higher is better;
  valid for `2 <= K <= n_samples - 1`).
"""

import matplotlib.pyplot as plt
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# 9 points forming 3 distinct clusters around (1.3, 1.3), (5.3, 5.3), and (10.3, 10.3)
data = np.array([
    [1, 1], [2, 1], [1, 2],
    [5, 5], [6, 5], [5, 6],
    [10, 10], [11, 10], [10, 11],
], dtype=float)

wcss = []
silhouette_scores = []

# Note: silhouette_score requires 2 <= K <= n_samples - 1
k_values = range(2, len(data) - 1)

for k in k_values:
    model = KMeans(
        n_clusters=k,
        init="k-means++",
        n_init=10,
        random_state=42,
    )
    labels = model.fit_predict(data)
    score = silhouette_score(data, labels)

    wcss.append(model.inertia_)
    silhouette_scores.append(score)

    print(f"K = {k} | WCSS = {model.inertia_:8.4f} | Silhouette Score = {score:.4f}")

best_k = list(k_values)[int(np.argmax(silhouette_scores))]
print(f"\nBest K by Silhouette Score: K = {best_k}")

# Plot Elbow curve and Silhouette scores side by side
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

axes[0].plot(list(k_values), wcss, marker="o")
axes[0].set_title("Elbow Method (Lower WCSS, Look for Bend)")
axes[0].set_xlabel("Number of Clusters (K)")
axes[0].set_ylabel("WCSS (Inertia)")
axes[0].grid(True)

axes[1].plot(list(k_values), silhouette_scores, marker="o")
axes[1].set_title("Silhouette Analysis (Higher is Better)")
axes[1].set_xlabel("Number of Clusters (K)")
axes[1].set_ylabel("Silhouette Score")
axes[1].grid(True)

plt.tight_layout()
plt.show()
