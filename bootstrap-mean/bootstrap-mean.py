import numpy as np

def bootstrap_mean(x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0) -> dict:
    """
    Returns a dictionary with bootstrap_mean, lower, and upper.
    """
    x = np.array(x)
    alpha = (1 - ci)/2.0

    rng = np.random.default_rng(seed=seed)
    index_matrix = rng.integers(0, x.size, size=(n_bootstrap, x.size))

    bootstrap_mean_array = np.sort(np.mean(x[index_matrix], axis=1))

    stats = {"bootstrap_mean" : np.mean(bootstrap_mean_array),
             "lower": bootstrap_mean_array[int(alpha*n_bootstrap)],
             "upper": bootstrap_mean_array[int((1 - alpha)*n_bootstrap)]} 

    return stats