import numpy as np

def leaky_relu(x: list | float, alpha: float = 0.01) -> np.ndarray:
    """
    Returns elementwise Leaky ReLU values as a NumPy array matching the input shape.
    """
    # Write code here
    z = np.array([x_i if x_i >= 0 else alpha * x_i for x_i in x], dtype = float)
    return z