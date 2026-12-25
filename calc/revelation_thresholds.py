"""Counts that the rule of q-anomalies-revelation needs before any case is scored.

Two arms of n scored statements each. k statements pass all gates in one arm and c
in the comparison arm. The one-sided exact test of Fisher gives the probability of
k or more passing in the first arm when the k + c passing statements fall on the
two arms by chance alone. No input comes from a source.
"""
import json
from fractions import Fraction
from math import comb


def tail(n, k, c):
    """P(first arm holds k or more of the k + c passing statements), n per arm."""
    m = k + c
    total = comb(2 * n, m)
    return Fraction(sum(comb(n, j) * comb(n, m - j) for j in range(k, min(n, m) + 1)), total)


def least(n, c, level):
    """Smallest k with tail at or below level, or None if no k up to n reaches it."""
    for k in range(c, n + 1):
        if tail(n, k, c) <= level:
            return k
    return None


P01, P05 = Fraction(1, 100), Fraction(1, 20)
out = {
    "n30_c0_p01": least(30, 0, P01),
    "n30_c0_p05": least(30, 0, P05),
    "n30_c1_p01": least(30, 1, P01),
    "n30_c1_p05": least(30, 1, P05),
    "n30_c2_p01": least(30, 2, P01),
    "tail_n30_k7_c0": float(tail(30, 7, 0)),
    "tail_n30_k6_c0": float(tail(30, 6, 0)),
    "tail_n30_k5_c0": float(tail(30, 5, 0)),
    "tail_n30_k4_c0": float(tail(30, 4, 0)),
    # the count needed with no passing comparison statement, over a range of arm sizes
    "c0_p01_n_from_10_to_300": sorted({least(n, 0, P01) for n in range(10, 301)}),
    "c0_p01_largest_n_needing_6": max(n for n in range(10, 301) if least(n, 0, P01) == 6),
    "c0_p01_n10": least(10, 0, P01),
}
print(json.dumps(out, sort_keys=True))
