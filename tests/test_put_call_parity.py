from pricer.equity.black_scholes import bs_price
import numpy as np

def test_put_call_parity():
    S, K, T, r, sigma = 100, 120, 2, 0.04, 0.2
    C = bs_price(S, K, T, r, sigma,"call")
    P = bs_price(S, K, T, r, sigma,"put")
    lhs = C-P          
    rhs = S - K*np.exp(-r*T)         
    assert abs(lhs - rhs) < 1e-8
