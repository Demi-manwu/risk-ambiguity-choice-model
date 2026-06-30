import numpy as np
from model import *

def simulate_subject(
    N=300,
    rho=0.8,
    gamma=1.2,
    lam=1
):

    data=[]

    for _ in range(N):

        x=np.random.uniform(5,25)
        c=np.random.uniform(2,15)

        p=np.random.uniform(
            0.1,
            0.9
        )

        EUg=gamble_value(
            p,x,gamma,rho
        )

        EUs=sure_value(c,rho)

        prob=choice_prob(
            EUg,EUs,lam
        )

        choice=np.random.rand()<prob

        data.append([x,c,p,int(choice)
        ])
        
        

    return data