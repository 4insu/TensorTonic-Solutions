import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    a = np.asarray(x, dtype = float)
    n = len(a)
    ac = a - np.mean(a, axis = 0)
    var = (ac.T @ ac) / (n - 1)
    std = np.sqrt(var)
    return {"variance": float(var), "standard_deviation": float(std)}