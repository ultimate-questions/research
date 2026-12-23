"""Chance of landing near the top of at least one of several named quantities.

Model: a universe's constants are set with no regard to any of K quantities
named in advance. Its rank on each quantity is then uniform, so it falls in
the top fraction f of one given quantity with probability f.
The union bound K*f holds whatever the dependence between the quantities.
1-(1-f)**K holds if the K ranks are independent.
Prints JSON.
"""
import json

NAMED = 6        # candidates listed in questions/q-purpose-optimal.md
TOP = 0.05       # "near the optimum" read as the top twentieth
FAMILY = 0.05    # chance of a false hit to be tolerated over all candidates


def independent(k, f):
    return 1.0 - (1.0 - f) ** k


def union(k, f):
    return min(1.0, k * f)


if __name__ == "__main__":
    half = next(k for k in range(1, 1000) if independent(k, TOP) >= 0.5)
    out = {
        "named": NAMED,
        "union_bound_named": round(union(NAMED, TOP), 4),
        "independent_named": round(independent(NAMED, TOP), 4),
        "top_fraction_needed": round(FAMILY / NAMED, 6),
        "one_part_in": round(NAMED / FAMILY, 1),
        "candidates_for_even_odds": half,
        "table_independent": {
            str(k): {str(f): round(independent(k, f), 4) for f in (0.05, 0.01, 0.001)}
            for k in (1, 2, 4, 6, 10, 20, 50)
        },
    }
    print(json.dumps(out, sort_keys=True))
