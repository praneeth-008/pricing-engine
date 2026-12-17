import numpy as np
from scipy.stats import norm
def bs_price(S,K,T,r,sigma,kind):
    d2 = (np.log(S/K)+(r-1/2*(sigma)**2)*T)/(sigma*np.sqrt(T))
    d1 = d2 + sigma*np.sqrt(T)
    if kind == "call":
        C = S*norm.cdf(d1) - K*np.exp(-r*T)*norm.cdf(d2)
        return C
    if kind == "put":
        P = K*np.exp(-r*T)*norm.cdf(-d2) - S*norm.cdf(-d1)  
        return P
print(bs_price(100, 120, 2, 0.04, 0.2, "call"))
print(bs_price(100, 120, 2, 0.04, 0.2, "put"))

