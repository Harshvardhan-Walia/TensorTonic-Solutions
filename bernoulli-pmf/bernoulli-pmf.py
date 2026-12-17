import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    d={}
    for i in x:
        if i == 1:
            d.setdefault('pmf',[]).append(p)
        else:
            d.setdefault('pmf',[]).append(1-p)
    d["mean"]=p
    d["variance"]=p-(p*p)
    return (d)