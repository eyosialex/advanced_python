"""Step 5.3.2: K-Nearest Neighbors (KNN) Classifier Implemented from Scratch.

Algorithm steps:
1. Compute the Euclidean distance from the query point to every training sample
2. Sort distances in ascending order and pick the `k` closest neighbors
3. Return the majority class label among those `k` neighbors
"""

from collections import Counter
import numpy as np


def euclidean_distance(point1, point2) -> float:
    """Compute Euclidean (L2) distance between two feature vectors."""
    return float(np.sqrt(np.sum((np.array(point1) - np.array(point2)) ** 2)))


def knn_predict(training_data, training_labels, test_point, k: int):
    """Predict the class label of `test_point` using k-nearest neighbors."""
    distances = []
    for sample, label in zip(training_data, training_labels):
        dist = euclidean_distance(test_point, sample)
        distances.append((dist, label))

    # Sort by distance and take the k closest neighbors
    distances.sort(key=lambda item: item[0])
    k_nearest = distances[:k]
    k_nearest_labels = [label for _, label in k_nearest]

    print(f"Closest {k} neighbors (distance, label): {[(round(d, 3), lbl) for d, lbl in k_nearest]}")
    return Counter(k_nearest_labels).most_common(1)[0][0]


if __name__ == "__main__":
    training_data = [[1, 2], [2, 3], [3, 4], [6, 7], [7, 8]]
    training_labels = ["A", "A", "A", "B", "B"]
    test_point = [4, 5]
    k = 3

    prediction = knn_predict(training_data, training_labels, test_point, k)
    print(f"Test point {test_point} (k={k}) -> Predicted class: {prediction}")
