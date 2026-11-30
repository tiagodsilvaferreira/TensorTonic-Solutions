import math

def poisson_pmf_cdf(lam: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    possible_events = np.arange(0, k + 1)

    pmf = np.exp(-lam)*lam**k/math.factorial(k)

    cdf = 0

    for i in range(k + 1):

        cdf += np.exp(-lam)*lam**i/math.factorial(i)

    stats = {"pmf": pmf, "cdf": cdf}

    return stats