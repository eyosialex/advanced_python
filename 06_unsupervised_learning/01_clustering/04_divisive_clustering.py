import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans

# Step 1: Create student exam score data
data = np.array([
    [2],
    [3],
    [4],
    [9],
    [10],
    [11]
])

# Step 2: Start with all students in one cluster
clusters = [data]

# Step 3: Split the cluster into two groups
kmeans = KMeans(
    n_clusters=2,
    random_state=42,
    n_init=10
)

labels = kmeans.fit_predict(data)

# Step 4: Store the two new clusters
cluster_1 = data[labels == 0]
cluster_2 = data[labels == 1]

print("Cluster 1:", cluster_1.flatten())
print("Cluster 2:", cluster_2.flatten())

# Step 5: Visualize the two clusters
plt.scatter(
    cluster_1[:, 0],
    np.zeros(len(cluster_1)),
    label="Cluster 1"
)

plt.scatter(
    cluster_2[:, 0],
    np.zeros(len(cluster_2)),
    label="Cluster 2"
)

plt.title("Top-Down Clustering Demonstration")
plt.xlabel("Exam Score")
plt.yticks([])
plt.legend()
plt.show()