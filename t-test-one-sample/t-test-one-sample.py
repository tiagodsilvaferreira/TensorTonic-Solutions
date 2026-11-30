import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    x = np.array(x)
    sample_std = np.sqrt(np.sum((x - np.mean(x))**2.0)/(x.shape[0]  -1))

    if sample_std==0:
        if np.mean(x) == mu0:
            return 0
        else:
            return np.inf
    else:
        t_value = float((np.mean(x) - mu0)/(sample_std/np.sqrt(x.shape[0])))

        return t_value
 

    