import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    result=[]
    for r in range(len(A[0])):
        row=[]
        for c in range(len(A)):
            row.append(A[c][r])
        result.append(row)
    return (result)
    pass
