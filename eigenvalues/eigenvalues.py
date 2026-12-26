
import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    
    # Step 1: Calculate eigenvalues
    eigenvalues = np.linalg.eigvals(matrix)

    # Step 2: Extract real values
    eigenvalues = eigenvalues.real

    # Step 3: Sort eigenvalues
    result = np.sort(eigenvalues)

    return result
