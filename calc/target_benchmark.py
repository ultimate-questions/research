"""Distinguish exceeding chance from exceeding a proposed hit rate."""

import json
from fractions import Fraction
from math import comb

# c-target-design and h-hidden-target-rate. Hypothetical assumptions only.
N = 109
CHANCE = Fraction(1, 10)
BENCHMARK = Fraction(1, 5)
SIZE = Fraction(1, 20)  # One-sided, per site.
SITES = 2
JOINT_POWER = Fraction(9, 10)  # Additional design goal for replication.


def upper_tail(n, k, p):
    """Exact P(X >= k) using integer weights for the complementary tail."""
    a, b = p.numerator, p.denominator
    lower = sum(comb(n, i) * a**i * (b - a)**(n - i) for i in range(k))
    return 1 - Fraction(lower, b**n)


def cutoff(n, p):
    """First inclusive threshold controlling size, possibly unattainable."""
    a, b = p.numerator, p.denominator
    remaining = b**n
    allowed = SIZE.numerator * remaining // SIZE.denominator
    for i in range(n + 1):
        remaining -= comb(n, i) * a**i * (b - a)**(n - i)
        if remaining <= allowed:
            return i + 1


def joint_design():
    """Search every n. Each site must separately control its chance tail."""
    n = 1
    while True:
        k = cutoff(n, CHANCE)
        power = upper_tail(n, k, BENCHMARK) ** SITES
        if power >= JOINT_POWER:
            return n, k, power
        n += 1


def results():
    k = cutoff(N, BENCHMARK)
    chance_cut = cutoff(N, CHANCE)
    n_joint, k_joint, power = joint_design()
    return {
        "benchmark_cutoff": k,
        "benchmark_tail": float(upper_tail(N, k, BENCHMARK)),
        "previous_tail": float(upper_tail(N, k - 1, BENCHMARK)),
        "chance_cutoff": chance_cut,
        "one_at_chance_bound": float(upper_tail(N, chance_cut, CHANCE)),
        "both_at_chance": float(upper_tail(N, chance_cut, CHANCE) ** SITES),
        "joint_power_original": float(upper_tail(N, chance_cut, BENCHMARK) ** SITES),
        "joint_per_site": n_joint,
        "joint_cutoff": k_joint,
        "joint_power": float(power),
        "joint_chance_per_site": float(upper_tail(n_joint, k_joint, CHANCE)),
    }


if __name__ == "__main__":
    print(json.dumps(results()))
