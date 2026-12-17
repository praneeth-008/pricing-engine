import numpy as np

class MonteCarloEngine:
    def __init__(self,n_paths,n_steps):
        self.n_paths = n_paths 
        self.n_steps = n_steps
    def price(self,option,model,S0,r):
        total = 0
        for i  in range(self.n_paths):
            path = model.simulate(S0,option.T,self.n_steps)
            S_T = path[-1]
            payoff = option.payoff(S_T)
            total += payoff
        option_price = total/self.n_paths
        option_price_today = np.exp(-r*option.T)*option_price
        return option_price_today
        


from pricer.equity.gbm import GBM
from pricer.core.instruments import EuropeanOption
opt = EuropeanOption(120, 2, "call")
model = GBM(0.04, 0.2)
print(MonteCarloEngine(10000, 1).price(opt, model, 100, 0.04))