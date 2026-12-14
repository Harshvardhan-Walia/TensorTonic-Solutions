import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    result=0
    for i, j in zip(x,y):
        r=i*j
        result+=r
    return result