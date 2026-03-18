import random
from collections import Counter
# Grid dimensions
WIDTH, HEIGHT = 4, 3
# Terminal states and their rewards
GOAL = (4, 3)
HAZARD = (4, 2)
TERMINALS = {GOAL: +1.0, HAZARD: -1.0}
# Living reward for non-terminal states
LIVING_REWARD = -0.04
# Wall position
WALL = (2, 2)
# All valid states: every grid cell except the wall
STATES = [
    (x, y)
    for x in range(1, WIDTH + 1)
    for y in range(1, HEIGHT + 1)
    if (x, y) != WALL
]
# Actions and their (dx, dy) displacements
ACTIONS = {
    "North": (0, 1),
    "South": (0, -1),
    "East": (1, 0),
    "West": (-1, 0),
}
ARROWS = {"North": "\u2191", "South": "\u2193", "East": "\u2192", "West": "\u2190"}
def reward(state):
    """R(s): immediate reward for being in state s."""
    if state in TERMINALS:
        return TERMINALS[state]
    return LIVING_REWARD
def get_perpendicular(action):
    """Return the two actions perpendicular to the given action."""
    if action in ("North", "South"):
        return ["West", "East"]
    else:
        return ["North", "South"]
def attempt_move(state, action):
    """Return the state that results from attempting to move in the
    given direction. If the move would leave the grid or hit a wall,
    return the original state."""
    dx, dy = ACTIONS[action]
    nx, ny = state[0] + dx, state[1] + dy
    if 1 <= nx <= WIDTH and 1 <= ny <= HEIGHT and (nx, ny) != WALL:
        return (nx, ny)
    return state
def transitions(state, action):
    """T(s' | s, a): return a dict {s': probability}."""
    if state in TERMINALS:
        return {}
    outcomes = {}
    intended = attempt_move(state, action)
    outcomes[intended] = outcomes.get(intended, 0) + 0.8
    for perp in get_perpendicular(action):
        drifted = attempt_move(state, perp)
        outcomes[drifted] = outcomes.get(drifted, 0) + 0.1
    return outcomes
def value_iteration(gamma=0.99, epsilon=1e-6):
    """Run value iteration and return the converged value function
    and the number of iterations."""
    V = {s: 0.0 for s in STATES}
    iteration = 0
    while True:
        V_new = {}
        delta = 0
        for s in STATES:
            if s in TERMINALS:
                V_new[s] = reward(s)
                continue
            best_value = float("-inf")
            for a in ACTIONS:
                expected = sum(
                    prob * V[s_next]
                    for s_next, prob in transitions(s, a).items()
                )
                best_value = max(best_value, expected)
            V_new[s] = reward(s) + gamma * best_value
            delta = max(delta, abs(V_new[s] - V[s]))
        V = V_new
        iteration += 1
        if delta < epsilon:
            break
    return V, iteration
def extract_policy(V, gamma=0.99):
    """Compute the optimal policy from a converged value function."""
    policy = {}
    for s in STATES:
        if s in TERMINALS:
            policy[s] = None
            continue
        best_action = None
        best_value = float("-inf")
        for a in ACTIONS:
            expected = sum(
                prob * V[s_next]
                for s_next, prob in transitions(s, a).items()
            )
            value = reward(s) + gamma * expected
            if value > best_value:
                best_value = value
                best_action = a
        policy[s] = best_action
    return policy