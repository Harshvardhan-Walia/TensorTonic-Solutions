import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    dp=0
    A=0
    B=0
    # Write code here
    for i,j in zip(a,b):
        dp=dp+(i*j)
        A+=((i)**2)
        B+=((j)**2)
    A=np.sqrt(A)
    B=np.sqrt(B)
    c=A*B
    if c==0:
        return(0.0)
    result=dp/c
    return float(result)