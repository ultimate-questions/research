"""Counts that the rule of q-anomalies-revelation needs before any case is scored.

Two arms of scored statements, n in each unless said otherwise. k statements pass all
gates in one arm and c in the comparison arm. The one-sided exact test of Fisher gives the probability of
k or more passing in the first arm when the k + c passing statements fall on the
two arms by chance alone. No input comes from a source.
"""
import json
from fractions import Fraction
from math import ceil, comb, log


def tail(n, k, c, n2=None):
    """P(first arm holds k or more of the k + c passing statements). The first arm has n
    statements and the comparison arm n2, which is n when not given."""
    n2 = n if n2 is None else n2
    m = k + c
    total = comb(n + n2, m)
    return Fraction(sum(comb(n, j) * comb(n2, m - j) for j in range(k, min(n, m) + 1)), total)


def least(n, c, level, n2=None):
    """Smallest k with tail at or below level, or None if no k up to n reaches it."""
    for k in range(c, n + 1):
        if tail(n, k, c, n2) <= level:
            return k
    return None


def power(n, k, rate):
    """P(k or more of n statements pass) when each passes with probability rate."""
    return float(sum(comb(n, j) * rate ** j * (1 - rate) ** (n - j) for j in range(k, n + 1)))


def class_size(chances, level=0.01, conf=0.05):
    """Smallest reference class with no member come true whose one-sided upper bound
    1 - conf**(1/m) on the frequency, times the number of chances, is at or below level.
    The bound is at or below level/chances when m >= log(conf) / log(1 - level/chances)."""
    return ceil(log(conf) / log(1 - level / chances))


def joint(n, level, rate, rate2):
    """P(the exact test reaches level) when each of n statements passes at rate in the
    first arm and at rate2 in the comparison arm."""
    total = Fraction(0)
    for c in range(n + 1):
        need = least(n, c, level)
        if need is None:
            continue
        pc = comb(n, c) * rate2 ** c * (1 - rate2) ** (n - c)
        total += pc * sum(comb(n, j) * rate ** j * (1 - rate) ** (n - j) for j in range(need, n + 1))
    return float(total)


P01, P05 = Fraction(1, 100), Fraction(1, 20)
out = {
    "n30_c0_p01": least(30, 0, P01),
    "n30_c0_p05": least(30, 0, P05),
    "n40_c0_p01": least(40, 0, P01),
    "n20_c0_p01": least(20, 0, P01),
    # 7 of 30 in the first arm and none of 30 in the comparison arm, each arm with its own rate
    "power_rates_0p20_vs_0p033": joint(30, P01, Fraction(1, 5), Fraction(1, 30)),
    "power_rates_0p30_vs_0p10": joint(30, P01, Fraction(3, 10), Fraction(1, 10)),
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
    # unequal arms: 30 definite verdicts against 10, and 10 against 30
    "n30_vs_10_c0_p01": least(30, 0, P01, 10),
    "n10_vs_30_c0_p01": least(10, 0, P01, 30),
    # chance of reaching 7 of 30 when each statement passes at a given true rate
    "power_n30_k7_rate_0p05": power(30, 7, Fraction(1, 20)),
    "power_n30_k7_rate_0p10": power(30, 7, Fraction(1, 10)),
    "power_n30_k7_rate_0p20": power(30, 7, Fraction(1, 5)),
    "power_n30_k7_rate_0p30": power(30, 7, Fraction(3, 10)),
    # a single survivor: size of a reference class with no member come true
    "class_size_chances_1": class_size(1),
    "class_size_chances_10": class_size(10),
    "class_size_chances_100": class_size(100),
}
print(json.dumps(out, sort_keys=True))
