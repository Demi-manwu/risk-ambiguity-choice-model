import numpy as np

def utility(x, rho):
    return x**rho

def gamble_value(p, x, gamma, rho):
    return (p**gamma) * utility(x, rho)

def sure_value(c, rho):
    return utility(c, rho)

def choice_prob(EUg, EUs, lam):
    return 1 / (1 + np.exp(-lam*(EUg-EUs)))