import numpy as np
import math

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    var_val=float(np.var(x, ddof=1))
    std_val=float(np.std(x, ddof=1))
    return{
        "variance":var_val,
        "standard_deviation":std_val
    }
    pass