from pricer.equity.black_scholes import bs_price
from pricer.equity.gbm import GBM
from pricer.core.instruments import EuropeanOption
from pricer.methods.monte_carlo import MonteCarloEngine
import random

def test_bs_mc():
    random.seed(42)
    S, K, T, r, sigma = 100, 120, 2, 0.04, 0.2
    opt = EuropeanOption(K, T, "call")
    model = GBM(r, sigma)
    ms_price_check = (MonteCarloEngine(10000, 1).price(opt, model, S, r))
    ms_price , ms_SE  = ms_price_check
    bs_price_check = bs_price(S,K,T,r,sigma,"call")

    assert abs(ms_price - bs_price_check) < 3*ms_SE
