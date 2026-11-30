import numpy as np

def pca_projection(X: list, k: int) -> list:
    """
    Returns the centered data projected onto the top components.
    """
    # Write code here
    X = np.array(X)

    X_centered = X - np.mean(X, axis=0)

    C = X_centered.T @ X_centered / (X.shape[0] - 1)

    eigenvalues, eigenvectors = np.linalg.eigh(C)

    indexes = np.argsort(eigenvalues)[::-1]

    eigenvectors_ordered = eigenvectors.T[indexes].T

    W_matrix = eigenvectors_ordered[:,:k]
    print(eigenvalues[indexes])
    print(eigenvectors_ordered)
    print(W_matrix)

    return X_centered @ W_matrix

    