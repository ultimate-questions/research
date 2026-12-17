"""Exact design sensitivity for a hypothetical concealed-image replication."""

import json
from fractions import Fraction

# Design choices only. No patient data or fitted likelihoods.
# h-hidden-target-rate specifies the proposed effect and reference population.
IMAGES = 10
CHANCE = Fraction(1, IMAGES)
EFFECT = Fraction(1, 5)
SIZE = Fraction(1, 20)
POWER = Fraction(9, 10)
SENSITIVITY = (Fraction(3, 20), EFFECT, Fraction(1, 4))


def cdf(n, p):
    """Exact P(X <= i) for i = 0,...,n by the binomial recurrence."""
    mass = (1 - p) ** n
    total = mass
    yield total
    for i in range(1, n + 1):
        mass = mass * (n + 1 - i) * p / (i * (1 - p))
        total += mass
        yield total


def design():
    n = 1
    while True:
        # With a monotone hit threshold, the lowest admissible cutoff
        # maximizes power. Test every n since discrete power can decrease.
        null = list(cdf(n, CHANCE))
        floor = list(cdf(n, EFFECT))
        k = next(i + 1 for i, cumulative in enumerate(null) if 1 - cumulative <= SIZE)
        if 1 - floor[k - 1] >= POWER:
            low = max(i for i, cumulative in enumerate(floor) if cumulative <= SIZE)
            return {
                "per_site": n,
                "high_cutoff": k,
                "low_cutoff": low,
                "chance_high": float(1 - null[k - 1]),
                "effect_low": float(floor[low]),
                "chance_any_hit": float(1 - null[0]),
                **{f"both_high_at_{int(100*p)}": float((1 - list(cdf(n, p))[k - 1]) ** 2)
                   for p in SENSITIVITY},
            }
        n += 1


if __name__ == "__main__":
    print(json.dumps(design()))
