from simulation import *
from mle import *
from visualization import *
from recovery import *
from bootstrap import *

data=simulate_subject()

result=estimate(data)

print(result.x)

plot_choice_probability()
plot_parameter_recovery()

boot = bootstrap_subject(data,estimate)
plot_preference_space(boot)
plot_bootstrap_estimates(boot)