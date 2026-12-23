import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
    X=np.asarray(matrix, dtype=float)
    if X.ndim!=2 or X.size==0:
        raise ValueError ("Input must be a non_empty 2Dmatrix.")
    if axis not in (None,0,1):
        raise ValueError("axis must be None,0,1.")

    if norm_type=='l2':
        norms=np.sqrt(np.sum(X**2,axis=axis,keepdims=True))
    elif norm_type=='l1':
        norms=np.sum(np.abs(X),axis=axis, keepdims=True)
    elif norm_type=='max':
        norms=np.max(np.abs(X),axis=axis,keepdims=True)
    else:
        raise ValueError("norm_Type must be 'l2','l1',or 'max'.")
    safe_norms=np.where(norms==0,1.0,norms)
    return X/safe_norms
    
    pass