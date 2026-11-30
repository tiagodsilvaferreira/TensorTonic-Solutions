import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    # Write code here

    X = np.array(X)

    sample_mean = np.mean(X, axis=axis, keepdims=True)
    sample_std = np.std(X, axis=axis, keepdims=True, ddof=0)

    sample_std[np.where(sample_std<eps)] = 1.0

    return (X - sample_mean)/sample_std
    