import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    arr = np.array(A, dtype=float)
    
    # 1. Check: 2D, square aur non-empty
    if arr.ndim != 2 or arr.shape[0] != arr.shape[1] or arr.size == 0:
        return None
    
    n = arr.shape[0]
    # Augmented matrix [A | I]
    aug = np.hstack([arr, np.eye(n)])
    
    for col in range(n):
        # Partial pivoting: column mein max abs value wali row dhoondho
        pivot_row = col + np.argmax(np.abs(aug[col:, col]))
        
        # Agar pivot almost 0 hai, toh matrix singular hai
        if abs(aug[pivot_row, col]) < 1e-10:
            return None
        
        # Rows swap karo
        aug[[col, pivot_row]] = aug[[pivot_row, col]]
        
        # Pivot ko 1 banao
        aug[col] = aug[col] / aug[col, col]
        
        # Is column ke baaki saare elements ko 0 banao
        for row in range(n):
            if row != col:
                aug[row] -= aug[row, col] * aug[col]
                
    # Right half [I | A^-1] return karo
    return aug[:, n:]