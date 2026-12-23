"""Balanced source classification from exact-match flags. No identity labels."""
import json
from fractions import Fraction
from math import comb

N = 150  # r-park-items
RETEST = Fraction("0.7953")  # r-park-retest
INTERVIEW = Fraction("0.6944")  # r-park-interview
COMBINED = Fraction("0.7277")  # r-park-combined


def best_accuracy(left, right):
    """Each tuple gives the mass on counts 0 through n for one source."""
    assert sum(left) == sum(right) == 1
    return sum(max(a, b) for a, b in zip(left, right, strict=True)) / 2


def counts(rate, n, model):
    mean = n * rate
    if model == "together":  # identical flags on every item
        mass = [1 - rate] + [0] * (n - 1) + [rate]
    elif model == "adjacent":  # concentrate counts on integers around the mean
        mass = [0] * (n + 1)
        lower = int(mean)
        remainder = mean - lower
        mass[lower] = 1 - remainder
        if remainder:
            mass[lower + 1] = remainder
    elif model == "iid":
        mass = [comb(n, k) * rate**k * (1 - rate)**(n - k) for k in range(n + 1)]
    else:
        raise ValueError(model)
    assert sum(k * m for k, m in enumerate(mass)) == mean
    return mass


def compare(other):
    single = (1 + abs(RETEST - other)) / 2
    result = {"one_flag": float(single)}
    for model in ("together", "adjacent", "iid"):
        human, sim = (counts(rate, N, model) for rate in (RETEST, other))
        score = best_accuracy(human, sim)
        assert single <= score <= 1
        if model == "adjacent":
            result["retest_counts"] = [k for k, p in enumerate(human) if p]
            result["simulation_counts"] = [k for k, p in enumerate(sim) if p]
        result[model] = float(score)
    return result


if __name__ == "__main__":
    print(json.dumps({f"{label}_{key}": value
                      for label, rate in (("interview", INTERVIEW), ("combined", COMBINED))
                      for key, value in compare(rate).items()}, sort_keys=True))
