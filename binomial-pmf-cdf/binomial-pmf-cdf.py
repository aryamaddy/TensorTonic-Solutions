import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    p=float(p)
    probs = [math.comb(n,i)*(p**i)*((1.0-p)**(n-i))for i in range(k+1)]
    pmf=float(probs[-1])
    cdf=float(sum(probs))
    return{
        "pmf":pmf,
        "cdf":cdf
    }    





    
    pass