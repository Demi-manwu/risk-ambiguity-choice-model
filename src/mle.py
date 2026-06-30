from scipy.optimize import minimize
import numpy as np
from model import *

def neg_log_likelihood(
    params,
    data
):

    rho,gamma,lam=params

    ll=0

    for x,c,p,choice in data:

        EUg=gamble_value(
            p,x,gamma,rho
        )

        EUs=sure_value(c,rho)

        prob=choice_prob(
            EUg,EUs,lam
        )

        prob=np.clip(
            prob,
            1e-10,
            1-1e-10
        )

        ll+=(
            choice*np.log(prob)
            +(1-choice)
            *np.log(1-prob)
        )

    return -ll


def estimate(data):

    init=[0.8,1.0,1]

    bounds=[
        (0.1,2),
        (0.1,5),
        (0.1,20)
    ]

    result=minimize(
        neg_log_likelihood,
        init,
        args=(data,),
        method="L-BFGS-B",
        bounds=bounds
    )

    return result