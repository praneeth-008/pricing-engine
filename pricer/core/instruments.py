class EuropeanOption:
    def __init__(self,K,T,kind):
        self.K = K
        self.T = T
        self.kind = kind
    def payoff(self,S_T):
        if self.kind == "call":
            payoff = max(S_T-self.K,0)
        elif self.kind == "put":
            payoff = max(self.K-S_T,0)
        return payoff


