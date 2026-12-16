import math
S_0 = 100
mu = 0.10
sigma = 0.20 
T = 1
n_steps = 2
z = [1,-0.5]
prices = [S_0]
dt = T/n_steps
drift = (mu-(1/2*(sigma)**2))*dt

for i in z:
    shock = sigma*math.sqrt(dt)*i
    S_T = S_0*math.exp(drift+shock)
    S_0 = S_T 
    prices.append(S_0)

print(prices)