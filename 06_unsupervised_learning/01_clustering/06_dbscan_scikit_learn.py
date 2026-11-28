"""Step 6.1.6: DBSCAN Clustering with Scikit-Learn.

Applies `sklearn.cluster.DBSCAN` to the same 1D student score dataset used in
`05_dbscan_from_scratch.py` so you can compare the scratch implementation directly
against Scikit-Learn. Cluster `-1` marks noise/outlier points (Student G, score=30).
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import DBSCAN

# 1. Create student exam score data
students = ["A", "B", "C", "D", "E", "F", "G"]
data = np.array([[2], [3], [4], [10], [11], [12], [30]], dtype=float)

# 2. Configure and run DBSCAN
model = DBSCAN(eps=1.5, min_samples=3, metric="euclidean")
labels = model.fit_predict(data)

# 3. Display cluster assignments (-1 indicates noise)
result = pd.DataFrame({
    "Student": students,
    "Score": data.flatten(),
    "Cluster": labels,
})
print("DBSCAN (Scikit-Learn) Results:")
print(result)

# 4. Visualize clusters
plt.figure(figsize=(7, 3))
plt.scatter(data[:, 0], np.zeros(len(data)), c=labels, cmap="viridis", s=150)
for i, student in enumerate(students):
    plt.annotate(student, (data[i, 0], 0.015), ha="center")
plt.title("DBSCAN Clustering using Scikit-Learn (-1 = Noise)")
plt.xlabel("Exam Score")
plt.yticks([])
plt.tight_layout()
plt.show()
