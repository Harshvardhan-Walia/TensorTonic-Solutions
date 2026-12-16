from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here 
    d={}
    sum=0
    l=len(x)
    for n in x:
        sum=sum+n
    mode= (Counter(x))
    t=max(mode.values())
    for i,j in mode.items():
        if j==t:
            d["mode"]=i
            break
    x.sort()

    d["mean"]= sum/l
    if l%2==0:
        l=(l//2)
        d["median"]=(x[l]+x[l-1])/2
    else:
        l=l//2
        d["median"]=x[l]
    return(d)