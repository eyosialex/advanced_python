"""Step 6.1.4: Divisive (Top-Down) Hierarchical Clustering Demonstration.

Top-down (divisive) clustering works in the opposite direction of
agglomerative clustering:
1. Start with ALL data points in a single root cluster
2. Repeatedly pick the cluster with the highest internal variance (SSE) and
   split it into two sub-clusters using 2-Means until `target_clusters` exist
"""

import matplotlib.pyplot as plt
import numpy as np
from sklearn.cluster import KMeans


def divisive_clustering(data: np.ndarray, target_clusters: int = 2) -> list[np.ndarray]:
    """Split `data` top-down into `target_clusters` groups using 2-Means."""
    clusters = [data]

    while len(clusters) < target_clusters:
        # Choose the cluster with the largest sum of squared deviations to split next
        variances = [
            np.sum((c - c.mean(axis=0)) ** 2) if len(c) > 1 else 0.0
            for c in clusters
        ]
        split_idx = int(np.argmax(variances))
        cluster_to_split = clusters.pop(split_idx)

        if len(cluster_to_split) < 2:
            clusters.append(cluster_to_split)
            break

        kmeans = KMeans(n_clusters=2, random_state=42, n_init=10)
        labels = kmeans.fit_predict(cluster_to_split)

        clusters.append(cluster_to_split[labels == 0])
        clusters.append(cluster_to_split[labels == 1])

    return clusters


if __name__ == "__main__":
    data = np.array([[2], [3], [4], [9], [10], [11]], dtype=float)
    target_k = 2
    final_clusters = divisive_clustering(data, target_clusters=target_k)

    for idx, cluster in enumerate(final_clusters, start=1):
        print(f"Cluster {idx}: {cluster.flatten()}")

    plt.figure(figsize=(7, 3))
    for idx, cluster in enumerate(final_clusters, start=1):
        plt.scatter(cluster[:, 0], np.zeros(len(cluster)), s=120, label=f"Cluster {idx}")

    plt.title("Top-Down (Divisive) Clustering Demonstration")
    plt.xlabel("Exam Score")
    plt.yticks([])
    plt.legend()
    plt.tight_layout()
    plt.show()
