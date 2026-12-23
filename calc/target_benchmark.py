"""Distinguish exceeding chance from exceeding a proposed hit rate."""

import json
from fractions import Fraction
from math import comb

# c-target-design and h-hidden-target-rate. Hypothetical assumptions only.
N = 109
CHANCE = Fraction(1, 10)
BENCHMARK = Fraction(1, 5)
SENSITIVITY = (Fraction(3, 20), BENCHMARK, Fraction(1, 4))
SIZE = Fraction(1, 20)  # One-sided, per site.
SITES = 2
JOINT_POWER = Fraction(9, 10)  # Additional design goal for replication.


def upper_tail(n, k, p):
    """Exact P(X >= k) using integer weights for the complementary tail."""
    a, b = p.numerator, p.denominator
    lower = sum(comb(n, i) * a**i * (b - a)**(n - i) for i in range(k))
    return 1 - Fraction(lower, b**n)


def cutoff(n, p, *, joint_null_only=False):
    """First inclusive threshold controlling size, possibly unattainable."""
    a, b = p.numerator, p.denominator
    remaining = b**n
    # Requiring only two simultaneous false positives to be rare is weaker.
    exponent = SITES if joint_null_only else 1
    allowed = SIZE.numerator * remaining**exponent // SIZE.denominator
    for i in range(n + 1):
        remaining -= comb(n, i) * a**i * (b - a)**(n - i)
        if remaining**exponent <= allowed:
            return i + 1


def joint_design(rate=BENCHMARK, *, joint_null_only=False):
    """Search every n. By default each site controls its own chance tail."""
    n = 1
    while True:
        k = cutoff(n, CHANCE, joint_null_only=joint_null_only)
        power = upper_tail(n, k, rate) ** SITES
        if power >= JOINT_POWER:
            return n, k, power
        n += 1


def results():
    k = cutoff(N, BENCHMARK)
    chance_cut = cutoff(N, CHANCE)
    n_joint, k_joint, power = joint_design()
    sensitivity = {}
    for rate in SENSITIVITY:
        n, hits, joint = joint_design(rate)
        other_n, other_hits, _ = joint_design(rate, joint_null_only=True)
        sensitivity[str(float(rate))] = {
            "per_site": n, "cutoff": hits, "joint_power": float(joint),
            "joint_null_only_per_site": other_n, "joint_null_only_cutoff": other_hits,
            "joint_null_only_single_site_size": float(upper_tail(other_n, other_hits, CHANCE)),
        }
    return {
        "sensitivity": sensitivity,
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
