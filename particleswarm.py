from pyswarm import pso

values = []
# Define the objective function
def objective_function(x):
    utility = 0
    temp = 0

    for i in range(1,len(x)):

        temp = ( (2*(x[i]*x[i])) - x[i-1])

        temp = temp * temp

        utility = utility +  (i * temp)

    temp = x[0] - 1

    temp = temp * temp

    utility = utility + temp

    return utility


# Define the bounds for the variables (assuming -5 to 5 for each variable)
lb = [-10] * 20  # lower bounds (10 variables)
ub = [10] * 20   # upper bounds (10 variables)

# Use pso to minimize the objective function
for a in range(1):
    best_position, best_value = pso(objective_function, lb, ub,swarmsize=200, maxiter= 250)
    values.append(best_value)


# Print the result
avg = 0
for x in values:
    avg += x
avg /= len(values)
print("Best value:", avg)
