import numpy as np

from simulation import simulate_subject
from mle import estimate

def parameter_recovery():

    true_params=[]
    estimated_params=[]

    for _ in range(100):

        rho=np.random.uniform(0.5,1.5)
        gamma=np.random.uniform(0.5,1.5)
        lam=np.random.uniform(2,8)

        data=simulate_subject(
            rho=rho,
            gamma=gamma,
            lam=lam
        )

        result=estimate(data)

        rho_hat,gamma_hat,lam_hat=result.x

        true_params.append(
            [rho,gamma,lam]
        )

        estimated_params.append(
            [rho_hat,gamma_hat,lam_hat]
        )

    return (
        np.array(true_params),
        np.array(estimated_params)
    )