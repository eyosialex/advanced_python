"""Step 6.1.3: Agglomerative (Bottom-Up) Hierarchical Clustering & Dendrogram.

Bottom-up hierarchical clustering starts with each point as its own cluster
and iteratively merges the two closest clusters using `average` linkage and
Euclidean distance until `n_clusters=2` remain (or all merge into 1 tree in
the dendrogram).
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import dendrogram, linkage
from sklearn.cluster import AgglomerativeClustering

# 1. Create a 1D student exam score dataset
students = ["A", "B", "C", "D"]
data = np.array([[2], [5], [9], [10]], dtype=float)

# 2. Fit Agglomerative Clustering with average linkage
model = AgglomerativeClustering(
    n_clusters=2,
    metric="euclidean",
    linkage="average",
)
labels = model.fit_predict(data)

# 3. Display cluster assignments
result = pd.DataFrame({
    "Student": students,
    "Score": data.flatten(),
    "Cluster": labels,
})
print("Agglomerative Clustering Results:")
print(result)

# 4. Plot 1D cluster assignments
plt.figure(figsize=(7, 3))
plt.scatter(x=data[:, 0], y=np.zeros(len(data)), c=labels, cmap="viridis", s=150)
for i, student in enumerate(students):
    plt.annotate(student, (data[i, 0], 0.015), ha="center")
plt.title("Agglomerative Clustering (K = 2)")
plt.xlabel("Exam Score")
plt.yticks([])
plt.tight_layout()
plt.show()

# 5. Build and plot the full merge hierarchy dendrogram
linked = linkage(data, method="average", metric="euclidean")
plt.figure(figsize=(8, 5))
dendrogram(linked, labels=students)
plt.title("Hierarchical Clustering Dendrogram (Average Linkage)")
plt.xlabel("Students")
plt.ylabel("Merge Distance")
plt.tight_layout()
plt.show()
