"""How large a negative control must be to bound a false-positive rate.

A negative control runs a method where no response is possible and counts
positives. This script gives the exact one-sided 95% upper bound on the rate
when no positive is seen, and the number of null recordings needed to tell a
nominal 5% rate from a higher one. Standard library only. No arguments.
"""
import json
from math import log, ceil

CONF = 0.95                 # one-sided confidence for the upper bound
ALPHA = 0.05                # one-sided level of the test that the rate exceeds nominal
POWER = 0.90
NOMINAL = 0.05
# r-cruse2012-nofollow-control: 0 positives among 6 healthy people told not to follow
CONTROL_N = 6
# c-covert-chance-budget: rate per test at which chance alone gives the 53 positives
# at the four multi-paradigm sites, every listed paradigm once
BREAK_EVEN = 0.076013
ALTERNATIVES = (0.10, BREAK_EVEN)


def upper_bound_zero(n):
    """Exact one-sided upper confidence limit for a rate when 0 of n are positive."""
    return 1.0 - (1.0 - CONF) ** (1.0 / n)


def n_for_bound(bound):
    """Smallest n for which 0 positives bounds the rate below `bound`."""
    return ceil(log(1.0 - CONF) / log(1.0 - bound))


def pmf(n, p):
    """Binomial(n, p) probabilities for 0..n by recurrence."""
    probs = [(1.0 - p) ** n]
    for k in range(1, n + 1):
        probs.append(probs[-1] * (n - k + 1) / k * p / (1.0 - p))
    return probs


def n_to_separate(p1, n_max=3000):
    """Smallest n with a cutoff c such that P(X>=c | nominal) <= ALPHA and P(X>=c | p1) >= POWER.

    Like any exact binomial design this is a saw-tooth: a larger n can fail
    where a smaller one passed. Only the first n is reported.
    """
    for n in range(10, n_max + 1):
        f0, f1 = pmf(n, NOMINAL), pmf(n, p1)
        upper0, c = 1.0, 0
        while upper0 > ALPHA:          # smallest cutoff that keeps the level
            upper0 -= f0[c]
            c += 1
        if sum(f1[c:]) >= POWER:
            return n, c
    return None, None


out = {
    "upper_bound_zero_of_6": round(upper_bound_zero(CONTROL_N), 6),
    "n_zero_positives_bound_0.06": n_for_bound(0.06),
    "n_zero_positives_bound_0.03": n_for_bound(0.03),
}
for p1 in ALTERNATIVES:
    n, c = n_to_separate(p1)
    tag = "%.3f" % p1
    out["n_separate_0.05_from_%s" % tag] = n
    out["cutoff_separate_0.05_from_%s" % tag] = c
print(json.dumps(out, sort_keys=True))
