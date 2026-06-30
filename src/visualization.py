import os
import numpy as np
import matplotlib.pyplot as plt

from model import gamble_value
from model import sure_value
from model import choice_prob


#################################################
# Figure 1
# Choice Probability under Different γ
#################################################

def plot_choice_probability():

    os.makedirs(
        "plots",
        exist_ok=True
    )

    probabilities = np.linspace(
        0.1,
        1.0,
        50
    )

    gamma_values = [
        0.8,
        1.0,
        1.2
    ]

    rho = 0.8
    lam = 5

    gamble = 10
    certain = 5

    plt.figure(
        figsize=(7,5)
    )

    for gamma in gamma_values:

        choice_probs = []

        for p in probabilities:

            EUg = gamble_value(
                p,
                gamble,
                gamma,
                rho
            )

            EUs = sure_value(
                certain,
                rho
            )

            prob = choice_prob(
                EUg,
                EUs,
                lam
            )

            choice_probs.append(
                prob
            )

        plt.plot(
            probabilities,
            choice_probs,
            linewidth=2,
            label=f"γ = {gamma}"
        )

    plt.xlabel(
        "Winning Probability",
        fontsize=12
    )

    plt.ylabel(
        "Probability of Choosing Gamble",
        fontsize=12
    )

    plt.title(
        "Choice Probability under Different Ambiguity Preferences",
        fontsize=13
    )

    plt.legend()

    plt.grid(
        alpha=0.3
    )

    plt.tight_layout()

    plt.savefig(
        "plots/figure1_choice_probability.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

#################################################
# Figure 2
# Parameter Recovery
#################################################

from recovery import parameter_recovery

def plot_parameter_recovery():

    os.makedirs(
        "plots",
        exist_ok=True
    )

    true_params, estimated_params = parameter_recovery()

    true_rho = true_params[:,0]
    true_gamma = true_params[:,1]

    est_rho = estimated_params[:,0]
    est_gamma = estimated_params[:,1]

    plt.figure(
        figsize=(10,5)
    )

    #############################
    # Risk parameter
    #############################

    plt.subplot(1,2,1)

    plt.scatter(
        true_rho,
        est_rho,
        alpha=0.7
    )

    xmin=min(true_rho)
    xmax=max(true_rho)

    plt.plot(
        [xmin,xmax],
        [xmin,xmax],
        "--"
    )

    plt.xlabel("True ρ")
    plt.ylabel("Estimated ρ")
    plt.title("Risk Parameter Recovery")


    #############################
    # Ambiguity parameter
    #############################

    plt.subplot(1,2,2)

    plt.scatter(
        true_gamma,
        est_gamma,
        alpha=0.7
    )

    xmin=min(true_gamma)
    xmax=max(true_gamma)

    plt.plot(
        [xmin,xmax],
        [xmin,xmax],
        "--"
    )

    plt.xlabel("True γ")
    plt.ylabel("Estimated γ")
    plt.title("Ambiguity Parameter Recovery")


    plt.tight_layout()

    plt.savefig(
        "plots/figure2_parameter_recovery.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


#################################################
# Figure 3
# Preference Space
#################################################

import os
import numpy as np
import matplotlib.pyplot as plt


def plot_preference_space(
    bootstrap_estimates
):

    os.makedirs(
        "plots",
        exist_ok=True
    )

    rho = bootstrap_estimates[:,0]
    gamma = bootstrap_estimates[:,1]

    plt.figure(
        figsize=(8,8)
    )

    plt.scatter(
        gamma,
        rho,
        alpha=0.6,
        s=45
    )

    # ambiguity neutral
    plt.axvline(
        1,
        color="black",
        linestyle="--"
    )

    # risk neutral
    plt.axhline(
        1,
        color="black",
        linestyle="--"
    )

    plt.xlabel(
        "Ambiguity Preference γ",
        fontsize=12
    )

    plt.ylabel(
        "Risk Preference ρ",
        fontsize=12
    )

    plt.title(
        "Preference Space",
        fontsize=14
    )

    plt.text(
        1.15,
        0.75,
        "Ambiguity Averse\nRisk Averse",
        fontsize=10
    )

    plt.text(
        0.55,
        0.75,
        "Ambiguity Seeking\nRisk Averse",
        fontsize=10
    )

    plt.text(
        1.15,
        1.15,
        "Ambiguity Averse\nRisk Seeking",
        fontsize=10
    )

    plt.text(
        0.55,
        1.15,
        "Ambiguity Seeking\nRisk Seeking",
        fontsize=10
    )

    plt.grid(alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        "plots/figure3_preference_space.png",
        dpi=300
    )

    plt.close()

#################################################
# Figure 4
# Bootstrap Distribution of Parameter Estimates
#################################################

def plot_bootstrap_estimates(bootstrap_estimates):

    os.makedirs(
        "plots",
        exist_ok=True
    )

    # bootstrap estimates
    rho = bootstrap_estimates[:,0]
    gamma = bootstrap_estimates[:,1]

    # mean estimate
    rho_mean = np.mean(rho)
    gamma_mean = np.mean(gamma)

    plt.figure(
        figsize=(8,8)
    )

    #################################################
    # bootstrap points
    #################################################

    plt.scatter(
        gamma,
        rho,
        s=45,
        alpha=0.65,
        color="steelblue",
        label="Bootstrap Estimates"
    )

    #################################################
    # mean estimate
    #################################################

    plt.scatter(
        gamma_mean,
        rho_mean,
        marker="*",
        s=250,
        color="red",
        label="Mean Estimate",
        zorder=5
    )

    #################################################
    # Neutral reference lines
    #################################################

    plt.axvline(
        1,
        color="black",
        linestyle="--",
        linewidth=1.5
    )

    plt.axhline(
        1,
        color="black",
        linestyle="--",
        linewidth=1.5
    )

    #################################################
    # Quadrant labels
    #################################################

    plt.text(
        0.45,
        1.75,
        "Ambiguity Seeking\nRisk Seeking",
        fontsize=10
    )

    plt.text(
        1.30,
        1.75,
        "Ambiguity Averse\nRisk Seeking",
        fontsize=10
    )

    plt.text(
        0.45,
        0.55,
        "Ambiguity Seeking\nRisk Averse",
        fontsize=10
    )

    plt.text(
        1.30,
        0.55,
        "Ambiguity Averse\nRisk Averse",
        fontsize=10
    )

    #################################################
    # Annotation
    #################################################

    plt.text(
        0.42,
        0.25,
        "Blue dots: Bootstrap estimates\nRed star: Mean estimate",
        fontsize=9,
        color="dimgray"
    )

    #################################################
    # Labels
    #################################################

    plt.xlabel(
        "Ambiguity Preference γ",
        fontsize=12
    )

    plt.ylabel(
        "Risk Preference ρ",
        fontsize=12
    )

    plt.title(
        "Bootstrap Distribution of Parameter Estimates",
        fontsize=14
    )

    plt.grid(
        alpha=0.3
    )

    plt.legend()

    plt.tight_layout()

    plt.savefig(
        "plots/figure4_bootstrap_estimates.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

if __name__ == "__main__":

    plot_choice_probability()
