import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    # Write code here
    values =np.array(v)
    n=values.size
    matrix=np.zeros((n,n),dtype= values.dtype)
    for i in range (n):
        matrix[i,i]=values[i]
    return matrix 
    
    pass