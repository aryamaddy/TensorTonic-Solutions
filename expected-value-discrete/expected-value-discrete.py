import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    x=np.asarray(x,dtype=float)
    p=np.asarray(p,dtype=float)
    expected_val=np.dot(x,p)
    return float(expected_val)
    
    pass