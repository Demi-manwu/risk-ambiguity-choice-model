import numpy as np

def bootstrap_subject(
    data,
    estimate_function,
    B=100
):

    estimates=[]

    n=len(data)

    for _ in range(B):

        idx=np.random.choice(
            n,
            size=n,
            replace=True
        )

        sample=[
            data[i]
            for i in idx
        ]

        result=estimate_function(
            sample
        )
        
        rho_hat, gamma_hat, lam_hat = result.x

        estimates.append([rho_hat,gamma_hat,lam_hat])

    return np.array(estimates)