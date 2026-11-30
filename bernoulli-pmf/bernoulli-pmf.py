import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    x = np.array(x)
    pmf_temp = np.zeros(len(x))
    pmf_temp[np.where(x==1)] = p
    pmf_temp[np.where(x==0)] = 1 - p
    stats = {}
    stats["pmf"] = pmf_temp
    stats["mean"] = p
    stats["variance"] = p*(1 - p)
    
    return stats