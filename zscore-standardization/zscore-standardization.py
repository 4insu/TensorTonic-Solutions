import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    # Write code here
    z = np.asarray(X, dtype = float)
    mu = np.mean(z, axis = axis, keepdims = True)
    sgm = np.std(z, axis = axis, keepdims = True)
    safe_sgm = np.where(sgm > eps, sgm, 1.0)
    return np.where(sgm > eps, (z - mu) / safe_sgm, 0.0)