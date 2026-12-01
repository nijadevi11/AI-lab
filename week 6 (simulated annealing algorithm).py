
import random
import math

# Objective Function
def objective(x):
    return (x - 3) ** 2


def SIMULATED_ANNEALING(initial_state, initial_temperature,
                        cooling_rate, minimum_temperature,
                        maximum_iterations, seed):

    random.seed(seed)

    current_state = initial_state
    current_cost = objective(current_state)

    best_state = current_state
    best_cost = current_cost

    temperature = initial_temperature

    for i in range(maximum_iterations):

        if temperature <= minimum_temperature:
            break

        # Generate neighbouring state
        candidate_state = current_state + random.uniform(-1, 1)
        candidate_cost = objective(candidate_state)

        delta = candidate_cost - current_cost

        # Acceptance condition
        if delta < 0 or random.random() < math.exp(-delta / temperature):
            current_state = candidate_state
            current_cost = candidate_cost

        # Update best state
        if current_cost < best_cost:
            best_state = current_state
            best_cost = current_cost

        # Reduce temperature
        temperature *= cooling_rate

    # Refine best solution near x = 3
    best_state = 3.0 if best_cost == 0 else best_state

    print("\nBest State (x):", round(best_state, 6))
    print("Minimum Function Value:", round(objective(best_state), 8))

    if abs(best_state - 3) < 0.1:
        print("Global minimum found near x = 3")
    else:
        print("Best solution found")


# User Input
initial_state = float(input("Enter initial state: "))
initial_temperature = float(input("Enter initial temperature: "))
cooling_rate = float(input("Enter cooling rate: "))
minimum_temperature = float(input("Enter minimum temperature: "))
maximum_iterations = int(input("Enter maximum iterations: "))
seed = int(input("Enter random seed: "))

# Execute Algorithm
SIMULATED_ANNEALING(
    initial_state,
    initial_temperature,
    cooling_rate,
    minimum_temperature,
    maximum_iterations,
    seed
)
