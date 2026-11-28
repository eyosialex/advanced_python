import numpy as num
import pandas as pd
import matplotlib.pyplot as plt
data=num.array(
    [
    [2],
    [3],
    [4],
    [10],
    [11],
    [12],
    [30]
    ]
)
episol=1.5
min_sample=3
def region_query(data, point_index, eps):

    # Calculate distance from the selected point
    # to every other point
    distances = num.linalg.norm(
        data - data[point_index],
        axis=1
    )

    # Return indices of points inside epsilon radius
    neighbors = num.where(distances <= eps)[0]

    return neighbors
def expand_cluster(data, labels, visited,
                   point_index, neighbors,
                   cluster_id, eps, min_samples):

    # Assign the starting point to this cluster
    labels[point_index] = cluster_id
    # Create a list of points that need examination
    seeds = list(neighbors)

    # Track which points are already in the seed list
    seeds_set = set(seeds)

    # Examine the neighboring points
    i = 0

    while i < len(seeds):

        current_point = seeds[i]

        # If this point has not been visited
        if not visited[current_point]:

            visited[current_point] = True

            # Find its neighbors
            current_neighbors = region_query(
                data,
                current_point,
                eps
            )

            # Is this point also a core point?
            if len(current_neighbors) >= min_samples:

                # Add its neighbors to the expansion list
                for neighbor in current_neighbors:

                    if neighbor not in seeds_set:
                        seeds.append(neighbor)
                        seeds_set.add(neighbor)

        # Assign unclassified points or previous noise
        # to the current cluster
        if labels[current_point] <= 0:    
            labels[current_point] = cluster_id
        i += 1
def dbscan(data, eps, min_samples):

    # Number of data points
    n = len(data)

    # Initially, every point has label 0 (unclassified)
    labels = num.zeros(n, dtype=int)

    # Initially, no point has been visited
    visited = num.zeros(n, dtype=bool)

    # Cluster IDs start from 1
    cluster_id = 0

    # Examine every data point
    for point_index in range(n):

        # Skip points that have already been visited
        if visited[point_index]:
            continue

        # Mark this point as visited
        visited[point_index] = True

        # Find its neighborhood
        neighbors = region_query(
            data,
            point_index,
            eps
        )

        # Check whether it is a core point
        if len(neighbors) < min_samples:

            # Temporarily mark it as noise
            labels[point_index] = -1

        else:

            # A new cluster has been discovered
            cluster_id += 1

            # Expand the cluster
            expand_cluster(
                data,
                labels,
                visited,
                point_index,
                neighbors,
                cluster_id,
                eps,
                min_samples
            )

    return labels
labels = dbscan(data, episol, min_sample)


# STEP 6: Display results

result = pd.DataFrame({
    "Student": ["A", "B", "C", "D", "E", "F", "G"],
    "Score": data.flatten(),
    "Cluster": labels
})

print(result)


# STEP 7: Visualize the results

plt.scatter(
    data[:, 0],
    num.zeros(len(data)),
    c=labels,
    cmap="viridis",
    s=150
)

for i, student in enumerate(["A", "B", "C", "D", "E", "F", "G"]):

    plt.annotate(
        student,
        (data[i, 0], 0.02)
    )

plt.title("DBSCAN Implemented from Scratch")
plt.xlabel("Exam Score")
plt.yticks([])
plt.show()
