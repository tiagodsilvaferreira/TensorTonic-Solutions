import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    X = np.array(X)

    X_centered = X - np.mean(X, axis=0)

    N = X_centered.shape[0]

    cov = X_centered.T@X_centered / (N - 1)

    sigma_values = np.sqrt(cov.diagonal())

    return cov/np.outer(sigma_values, sigma_values)