# implementation from maths using numpy 
import numpy as np
import pandas as pd

# STEP 1: Create student dataset

data = np.array([
    [2, 50, 60],
    [3, 60, 65],
    [4, 70, 70],
    [5, 80, 75],
    [6, 90, 80]
])

columns = [
    "Study_Hours",
    "Exam_Score",
    "Attendance"
]

df = pd.DataFrame(data, columns=columns)

print("Original Data:")
print(df)


# STEP 2: Calculate mean of each feature

mean = np.mean(data, axis=0)

print("\nMean:")
print(mean)


# STEP 3: Mean centering

centered_data = data - mean

print("\nCentered Data:")
print(centered_data)


# STEP 4: Calculate covariance matrix

cov_matrix = np.dot(
    centered_data.T,
    centered_data
) / (len(data) - 1)

print("\nCovariance Matrix:")
print(cov_matrix)


# STEP 5: Check using NumPy built-in function

print("\nNumPy Covariance Matrix:")
print(np.cov(data, rowvar=False))
eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)


# STEP 3: Display eigenvalues

print("Eigenvalues:")
print(eigenvalues)


# STEP 4: Display eigenvectors

print("\nEigenvectors:")
print(eigenvectors)


# STEP 5: Sot eigenvalues from largest to smallest

sorted_indices = np.argsort(eigenvalues)[::-1]

eigenvalues = eigenvalues[sorted_indices]
eigenvectors = eigenvectors[:, sorted_indices]


print("\nSorted Eigenvalues:")
print(eigenvalues)

print("\nSorted Eigenvectors:")
print(eigenvectors)

