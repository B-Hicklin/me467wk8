import random
from collections import Counter
from MDP import reward, TERMINALS, GOAL, HAZARD, value_iteration, extract_policy
from Simulator import simulate_step

def run_episode(policy, start=(1, 1), max_steps=100):
    """Simulate one episode following the given policy.
    Returns:
        trajectory: list of states visited (including start)
        total_reward: sum of R(s) over all visited states
        outcome: "goal", "hazard", or "timeout"
    """
    state = start
    trajectory = [state]
    total_reward = reward(state)
    for step in range(max_steps):
        if state in TERMINALS:
            break
        action = policy[state]
        state = simulate_step(state, action)
        trajectory.append(state)
        total_reward += reward(state)
    if state == GOAL:
        outcome = "goal"
    elif state == HAZARD:
        outcome = "hazard"
    else:
        outcome = "timeout"
    return trajectory, total_reward, outcome

random.seed(42)
V, num_iters = value_iteration(gamma=0.99)
optimal_policy = extract_policy(V, gamma=0.99)
print(f"Looper: Value iteration converged in {num_iters} iterations.\n")
results = [run_episode(optimal_policy) for _ in range(1000)]
outcomes = [r[2] for r in results]
rewards = [r[1] for r in results]
goal_rate = outcomes.count("goal") / 1000
hazard_rate = outcomes.count("hazard") / 1000
avg_reward = sum(rewards) / 1000
print(f"Goal reached:  {goal_rate:.3f}")
print(f"Hazard hit:    {hazard_rate:.3f}")
print(f"Avg reward:    {avg_reward:.3f}")