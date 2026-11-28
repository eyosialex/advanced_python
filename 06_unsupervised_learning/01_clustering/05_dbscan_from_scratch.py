"""Step 6.1.5: DBSCAN (Density-Based Spatial Clustering) Implemented from Scratch.

Key DBSCAN definitions:
- `eps`: neighborhood radius around a point
- `min_samples`: minimum number of points inside `eps` (including itself) to form a dense core
- **Core point**: has >= `min_samples` neighbors within `eps`
- **Border point**: within `eps` of a core point, but has < `min_samples` neighbors
- **Noise / Outlier (`-1`)**: neither core nor reachable from any core point
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def region_query(data: np.ndarray, point_index: int, eps: float) -> np.ndarray:
    """Return indices of all points within Euclidean distance `eps` of `point_index`."""
    distances = np.linalg.norm(data - data[point_index], axis=1)
    return np.where(distances <= eps)[0]


def expand_cluster(
    data: np.ndarray,
    labels: np.ndarray,
    visited: np.ndarray,
    point_index: int,
    neighbors: np.ndarray,
    cluster_id: int,
    eps: float,
    min_samples: int,
) -> None:
    """Grow a density-connected cluster starting from a core point."""
    labels[point_index] = cluster_id
    seeds = list(neighbors)
    seeds_set = set(seeds)

    i = 0
    while i < len(seeds):
        current_point = seeds[i]

        if not visited[current_point]:
            visited[current_point] = True
            current_neighbors = region_query(data, current_point, eps)

            # If `current_point` is also a core point, merge its neighborhood into seeds
            if len(current_neighbors) >= min_samples:
                for neighbor in current_neighbors:
                    if neighbor not in seeds_set:
                        seeds.append(neighbor)
                        seeds_set.add(neighbor)

        # Assign unclassified (0) or previously noise-marked (-1) border points
        if labels[current_point] <= 0:
            labels[current_point] = cluster_id

        i += 1


def dbscan(data: np.ndarray, eps: float, min_samples: int) -> np.ndarray:
    """Cluster `data` using DBSCAN; returns cluster IDs (1..k) and -1 for noise."""
    n = len(data)
    labels = np.zeros(n, dtype=int)     # 0 = unclassified, -1 = noise, >=1 = cluster ID
    visited = np.zeros(n, dtype=bool)
    cluster_id = 0

    for point_index in range(n):
        if visited[point_index]:
            continue

        visited[point_index] = True
        neighbors = region_query(data, point_index, eps)

        if len(neighbors) < min_samples:
            labels[point_index] = -1  # Mark tentatively as noise (may become border point later)
        else:
            cluster_id += 1
            expand_cluster(
                data,
                labels,
                visited,
                point_index,
                neighbors,
                cluster_id,
                eps,
                min_samples,
            )

    return labels


if __name__ == "__main__":
    students = ["A", "B", "C", "D", "E", "F", "G"]
    data = np.array([[2], [3], [4], [10], [11], [12], [30]], dtype=float)

    eps = 1.5
    min_samples = 3
    labels = dbscan(data, eps, min_samples)

    result = pd.DataFrame({
        "Student": students,
        "Score": data.flatten(),
        "Cluster": labels,  # -1 indicates outlier/noise (Student G at score 30)
    })
    print("DBSCAN (From Scratch) Results:")
    print(result)

    plt.figure(figsize=(7, 3))
    plt.scatter(data[:, 0], np.zeros(len(data)), c=labels, cmap="viridis", s=150)
    for i, student in enumerate(students):
        plt.annotate(student, (data[i, 0], 0.015), ha="center")
    plt.title("DBSCAN Implemented from Scratch (-1 = Noise)")
    plt.xlabel("Exam Score")
    plt.yticks([])
    plt.tight_layout()
    plt.show()
