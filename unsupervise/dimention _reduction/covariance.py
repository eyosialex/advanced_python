"""Covariance and principal component analysis implemented with NumPy.

For n observations and p features, the main calculation is:

1. Mean:                  mu_j = sum_i(x_ij) / n
2. Center:                X_c = X - mu
3. Covariance:            C = X_c.T @ X_c / (n - 1)
4. Eigen decomposition:   C v_k = lambda_k v_k
5. Projection:            Z = X_c @ V
"""

import numpy as np


DATA = np.array([
    [2, 50, 60],
    [3, 60, 65],
    [4, 70, 70],
    [5, 80, 75],
    [6, 90, 80],
], dtype=float)

COLUMNS = ["Study_Hours", "Exam_Score", "Attendance"]


def calculate_mean(data):
    """Calculate the mean of every column."""
    return np.sum(data, axis=0) / data.shape[0]


def center_data(data, mean):
    """Subtract the mean of every column from the data."""
    return data - mean


def calculate_covariance(centered_data):
    """Calculate the sample covariance matrix using X_c.T @ X_c / (n - 1)."""
    sample_count = centered_data.shape[0]
    if sample_count < 2:
        raise ValueError("Covariance requires at least two observations.")
    return (centered_data.T @ centered_data) / (sample_count - 1)


def decompose_covariance(covariance_matrix):
    """Find eigenvalues and eigenvectors, sorted from largest to smallest."""
    eigenvalues, eigenvectors = np.linalg.eigh(covariance_matrix)

    descending_indices = np.argsort(eigenvalues)[::-1]
    eigenvalues = eigenvalues[descending_indices]
    eigenvectors = eigenvectors[:, descending_indices]

    return eigenvalues, eigenvectors


def calculate_explained_variance(eigenvalues):
    """Calculate each component's share of total covariance variance."""
    total_variance = np.sum(eigenvalues)
    if total_variance == 0:
        raise ValueError("Explained variance is undefined for a zero-variance dataset.")
    return eigenvalues / total_variance


def project_data(centered_data, eigenvectors, component_count):
    """Project centered data onto the requested number of principal components."""
    if component_count < 1 or component_count > eigenvectors.shape[1]:
        raise ValueError(
            f"component_count must be between 1 and {eigenvectors.shape[1]}."
        )
    selected_vectors = eigenvectors[:, :component_count]
    transformed_data = centered_data @ selected_vectors
    return selected_vectors, transformed_data


if __name__ == "__main__":
    np.set_printoptions(precision=4, suppress=True)

    print("Student Dataset:")
    print(DATA)

    mean = calculate_mean(DATA)
    print("\nMean Formula: mu[j] = sum(data[:, j]) / n")
    print("Means:")
    print(dict(zip(COLUMNS, mean)))

    centered_data = center_data(DATA, mean)
    print("\nCentered Data Formula: X_centered = X - mu")
    print(centered_data)

    cov_matrix = calculate_covariance(centered_data)
    print("\nCovariance Formula: C = X_centered.T @ X_centered / (n - 1)")
    print(cov_matrix)

    numpy_cov_matrix = np.cov(DATA, rowvar=False)
    print("\nNumPy Covariance Check:")
    print(numpy_cov_matrix)
    print("Manual and NumPy covariance matrices match:",
          np.allclose(cov_matrix, numpy_cov_matrix))

    print("\nSymmetry Check: C == C.T")
    print(np.allclose(cov_matrix, cov_matrix.T))

    eigenvalues, eigenvectors = decompose_covariance(cov_matrix)
    print("\nEigenvalue Equation: C @ v = lambda * v")
    print("Eigenvalues:")
    print(eigenvalues)
    print("\nEigenvectors (columns are principal directions):")
    print(eigenvectors)

    print("\nEigenvalue/Eigenvector Reconstruction Check:")
    print("C @ V equals lambda * V:",
          np.allclose(
              cov_matrix @ eigenvectors,
              eigenvectors * eigenvalues,
          ))

    explained_variance = calculate_explained_variance(eigenvalues)
    cumulative_variance = np.cumsum(explained_variance)
    print("\nExplained Variance Formula: lambda[k] / sum(lambda)")
    print("Explained variance:")
    print(explained_variance)
    print("Cumulative explained variance:")
    print(cumulative_variance)

    component_count = 2
    selected_vectors, transformed_data = project_data(
        centered_data,
        eigenvectors,
        component_count,
    )
    print(f"\nProjection Formula: Z = X_centered @ V_selected ({component_count} components)")
    print("Selected eigenvectors:")
    print(selected_vectors)
    print("\nTransformed Data:")
    print(transformed_data)

    total_variance = np.sum(eigenvalues)
    retained_variance = np.sum(eigenvalues[:component_count])
    print(
        "\nRetained variance:",
        f"{retained_variance:.4f}",
        f"({cumulative_variance[component_count - 1]:.2%})",
    )
    print("Total variance:", f"{total_variance:.4f}")

