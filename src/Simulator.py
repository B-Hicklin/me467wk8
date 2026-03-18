import random
from collections import Counter
from MDP import transitions


def simulate_step(state, action):
    """Sample a next state from T(s' | s, a)."""
    dist = transitions(state, action)
    states = list(dist.keys())
    probs = list(dist.values())
    return random.choices(states, weights=probs, k=1)[0]


random.seed(42)
counts = Counter()
for _ in range(10_000):
    counts[simulate_step((3, 1), "North")] += 1
print("Simulator: Empirical transition frequencies from (3,1), action North:")
for s, c in sorted(counts.items()):
    print(f"  {s}: {c/10_000:.3f}")

