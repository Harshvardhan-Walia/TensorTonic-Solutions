import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    d={}
    sum=0
    m=np.mean(x)
    l=len(x)
    for i in x:
        sum=sum+(i-m)**2
    mean=(1/(l-1))*sum
    d["variance"]=float(mean)
    d["standard_deviation"]=float(np.sqrt(mean))
    return (d)
