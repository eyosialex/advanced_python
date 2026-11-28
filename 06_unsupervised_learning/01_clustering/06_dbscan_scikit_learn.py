
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import DBSCAN


# STEP 1: Create student exam score data

data = np.array([
    [2],
    [3],
    [4],
    [10],
    [11],
    [12],
    [30]
])


# STEP 2: Create the DBSCAN model

model = DBSCAN(
    eps=1.5,
    min_samples=3,
    metric="euclidean"
)


# STEP 3: Train the model and predict clusters

labels = model.fit_predict(data)


# STEP 4: Display the clustering results

result = pd.DataFrame({
    "Student": ["A", "B", "C", "D", "E", "F", "G"],
    "Score": data.flatten(),
    "Cluster": labels
})

print(result)


# STEP 5: Visualize the clusters

plt.scatter(
    data[:, 0],
    np.zeros(len(data)),
    c=labels,
    cmap="viridis",
    s=150
)

for i, student in enumerate(["A", "B", "C", "D", "E", "F", "G"]):
    plt.annotate(
        student,
        (data[i, 0], 0.02)
    )

plt.title("DBSCAN Clustering using Scikit-learn")
plt.xlabel("Exam Score")
plt.yticks([])
plt.show()
