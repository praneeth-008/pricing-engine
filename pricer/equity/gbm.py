import random
import numpy as np
class GBM:
    def __init__(self,mu,sigma):
        self.mu = mu
        self.sigma = sigma
    def simulate(self,S0,T,n_steps):
        dt = T/n_steps
        prices = [S0]
        drift = (self.mu - 1/2*(self.sigma)**2)*dt
        S = S0
        for i in range(n_steps):
            z = random.gauss(0,1)   # Normal Distribtion
            shock = self.sigma*np.sqrt(dt)*z
            S_T = S*np.exp(drift+shock)
            S = S_T 
            prices.append(S)
        return prices 



    