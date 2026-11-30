import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here

    X = np.array(X)

    mu = np.mean(X, axis=0)

    X_centered = X - mu

    N = np.shape(X)[0]

    cov = X_centered.T @ X_centered / (N - 1) 
    
    return cov