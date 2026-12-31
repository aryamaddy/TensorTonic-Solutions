import numpy as np

def minmax_scale(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns a floating-point NumPy array matching the shape of X.
    """
    # Write code here
    X=np.array(X,dtype=float)
    mini=np.min(X,axis=axis,keepdims=True)
    maxi=np.max(X,axis=axis,keepdims=True)
    # X_new=(X-mini)/(maxi-mini)
    # return X_new
    span=maxi-mini
    X_new=np.divide(X-mini,
                    span,
                   out=np.zeros_like(X),
                   where=span>eps)
    return X_new
    