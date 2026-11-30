import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    # Write code here

    
    matrix = np.array(matrix)

    eigvalues = np.linalg.eigvals(matrix).real

    return np.sort(eigvalues)

    