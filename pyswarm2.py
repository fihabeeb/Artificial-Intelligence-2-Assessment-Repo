from pyswarm import pso
import math

values = []

# Define the objective function
def objective_function(x):
    util = 0
    for i in range (len(x)):
        util = util + x[i] * math.sin(math.sqrt(abs(x[i])))
    return (418.9829 * len(x) - util) + 55



# Define the bounds for the variables (assuming -5 to 5 for each variable)
lb = [-500] * 20  # lower bounds (10 variables)
ub = [500] * 20   # upper bounds (10 variables)


# Use pso to minimize the objective function
for a in range(50):
    best_position, best_value = pso(objective_function, lb, ub,swarmsize=250, maxiter= 50)
    values.append(best_value)


# Print the result
avg = 0
for x in values:
    avg += x
avg /= len(values)
print("Best value:", avg)
