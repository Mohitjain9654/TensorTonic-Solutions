import numpy as np

def sigmoid(x):
    """
    Vectorized sigmoid function.
    """
    x = np.array(x)
    a = 1 + np.exp(-x)
    s = 1/a
    return s