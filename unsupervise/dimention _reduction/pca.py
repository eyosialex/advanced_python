
import numpy as np

# STEP 1: Create the student dataset
# Columns: Study hours, Exam score, Attendance

data = np.array([
    [2, 50, 60],
    [3, 60, 65],
    [4, 70, 70],
    [5, 80, 75],
    [6, 90, 80]
])

print("Original Data:")
print(data)

# STEP 2: Calculate the mean of each feature
mean = np.mean(data, axis=0)

# STEP 3: Mean center the data
centered_data = data - mean

print("\nCentered Data:")
print(centered_data)

# STEP 4: Calculate the covariance matrix
cov_matrix = np.cov(centered_data, rowvar=False)

print("\nCovariance Matrix:")
print(cov_matrix)

# STEP 5: Calculate eigenvalues and eigenvectors
eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)

# STEP 6: Sort eigenvalues from largest to smallest
indices = np.argsort(eigenvalues)[::-1]

eigenvalues = eigenvalues[indices]
eigenvectors = eigenvectors[:, indices]

print("\nSorted Eigenvalues:")
print(eigenvalues)

print("\nSorted Eigenvectors:")
print(eigenvectors)

# STEP 7: Calculate explained variance ratio
explained_variance = eigenvalues / np.sum(eigenvalues)

print("\nExplained Variance:")
print(explained_variance)

# STEP 8: Select the first 2 principal components
selected_vectors = eigenvectors[:, :2]

print("\nSelected Eigenvectors:")
print(selected_vectors)

# STEP 9: Transform the original data
pca_data = centered_data @ selected_vectors

print("\nTransformed Data:")
print(pca_data)

# STEP 10: Display the new dataset shape
print("\nOriginal Shape:", data.shape)
print("New Shape:", pca_data.shape)
