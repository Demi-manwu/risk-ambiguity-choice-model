# Behavioral Risk-Ambiguity Model

Simulation and estimation of human decision-making under risk and ambiguity using a utility-based softmax choice model.

---

# Overview

This project implements the behavioral decision model proposed in

> Hsu, M., Bhatt, M., Adolphs, R., Tranel, D., & Camerer, C. F. (2005).
> *Neural Systems Responding to Degrees of Uncertainty in Human Decision-Making.*
> Science, 310(5754), 1680–1683.

The objective is to simulate decision-making under risk and ambiguity and estimate individual preference parameters using Maximum Likelihood Estimation (MLE).

Unlike the original paper, this project focuses on the computational modeling and behavioral estimation components rather than the fMRI analysis.

---

# Model

For each trial, the subject chooses between

- a risky gamble
- a certain payoff

The model defines the subjective value of each option.

### Gamble

```text
EU_g = (p^γ) × (x^ρ)
```

where

- `p` = probability of winning
- `x` = gamble payoff

### Certain Payoff

```text
EU_s = c^ρ
```

where

- `c` = certain payoff

### Choice Probability

Choices are generated using a Softmax decision rule.

```text
                     exp(λEU_g)
P(gamble) = -------------------------------
            exp(λEU_g) + exp(λEU_s)
```

where

- **ρ** : risk preference parameter
- **γ** : ambiguity preference parameter
- **λ** : choice consistency (inverse temperature)

Larger values of λ produce more deterministic choices, whereas smaller values produce noisier, more stochastic decisions.

---

# Parameter Estimation

Parameters are estimated using Maximum Likelihood Estimation (MLE).

The likelihood assumes binary choices:

- Gamble = 1
- Certain payoff = 0

Optimization is performed using

```
scipy.optimize.minimize
```

with the L-BFGS-B algorithm.

---

# Project Structure

```
risk-ambiguity-choice-model
│
├── README.md
├── LICENSE
│
├── src
│   ├── model.py
│   ├── simulation.py
│   ├── mle.py
│   ├── recovery.py
│   ├── bootstrap.py
│   ├── visualization.py
│   └── main.py
│
└── plots
    ├── figure1_choice_probability.png
    ├── figure2_parameter_recovery.png
    ├── figure3_preference_space.png
    └── figure4_bootstrap_estimates.png
```

---

# Results

## Figure 1. Choice Probability

Illustrates how ambiguity preference (γ) influences the probability of choosing the risky gamble.

![](plots/figure1_choice_probability.png)

---

## Figure 2. Parameter Recovery

Compares true parameters used for simulation with parameters recovered by Maximum Likelihood Estimation.

![](plots/figure2_parameter_recovery.png)

---

## Figure 3. Preference Space

Visualizes estimated risk and ambiguity preferences relative to the neutral point (ρ = 1, γ = 1).

![](plots/figure3_preference_space.png)

---

## Figure 4. Bootstrap Estimates

Bootstrap resampling demonstrates the stability of estimated behavioral parameters.

![](plots/figure4_bootstrap_estimates.png)

---

# Requirements

- Python 3.11+
- NumPy
- SciPy
- Matplotlib

Install dependencies

```bash
pip install numpy scipy matplotlib
```

---

# Reference

Hsu, M., Bhatt, M., Adolphs, R., Tranel, D., & Camerer, C. F. (2005).

*Neural Systems Responding to Degrees of Uncertainty in Human Decision-Making.*

Science, 310(5754), 1680–1683.