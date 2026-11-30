import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    state_values = {}
    std = np.std(np.array(x), ddof=1)
    state_values["variance"] = std**2.0
    state_values["standard_deviation"] = (std) 

    return state_values
 