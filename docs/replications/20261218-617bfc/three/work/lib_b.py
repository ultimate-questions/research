"""Method B: exact binomial probabilities WITHOUT binomial coefficients.

The distribution of the hit count is built by adding one Bernoulli trial at a
time (dynamic programming / repeated convolution), using fractions.Fraction.
This is written independently of lib_a so the two can be checked against each
other.
"""
from fractions import Fraction
from functools import lru_cache


@lru_cache(maxsize=None)
def _dist(n, a, b):
    """Integer vector v with P(X=k) = v[k] / b^n, built trial by trial."""
    if n == 0:
        return (1,)
    prev = _dist(n - 1, a, b)
    miss = b - a
    cur = [0] * (n + 1)
    for k, v in enumerate(prev):
        cur[k] += v * miss      # this trial is a miss
        cur[k + 1] += v * a     # this trial is a hit
    return tuple(cur)


def dist(n, p):
    import sys
    p = Fraction(p)
    # build iteratively to avoid deep recursion
    for m in range(0, n + 1, 200):
        _dist(m, p.numerator, p.denominator)
    v = _dist(n, p.numerator, p.denominator)
    d = p.denominator ** n
    return [Fraction(x, d) for x in v]


def _ensure(n, a, b):
    lim = 400
    m = 0
    while m < n:
        m = min(n, m + lim)
        _dist(m, a, b)


def sf(n, c, p):
    """P(X >= c), exact, by summing the DP distribution from the top."""
    p = Fraction(p)
    a, b = p.numerator, p.denominator
    _ensure(n, a, b)
    v = _dist(n, a, b)
    tot = 0
    for k in range(max(c, 0), n + 1):
        tot += v[k]
    return Fraction(tot, b ** n)


def cdf(n, x, p):
    p = Fraction(p)
    a, b = p.numerator, p.denominator
    _ensure(n, a, b)
    v = _dist(n, a, b)
    tot = 0
    for k in range(0, min(x, n) + 1):
        tot += v[k]
    return Fraction(tot, b ** n)


def min_cutoff(n, p0, alpha):
    """Smallest c with P(X >= c | p0) <= alpha, found by upward search on the cdf."""
    p0 = Fraction(p0)
    alpha = Fraction(alpha)
    a, b = p0.numerator, p0.denominator
    _ensure(n, a, b)
    v = _dist(n, a, b)
    d = b ** n
    below = 0  # P(X <= c-1) numerator
    for c in range(0, n + 2):
        # P(X >= c) = 1 - below/d
        if (d - below) * alpha.denominator <= alpha.numerator * d:
            return c
        if c <= n:
            below += v[c]
    return n + 1


def max_lower_cutoff(n, p1, alpha):
    """Largest d with P(X <= d | p1) <= alpha, by downward search from the sf."""
    p1 = Fraction(p1)
    alpha = Fraction(alpha)
    a, b = p1.numerator, p1.denominator
    _ensure(n, a, b)
    v = _dist(n, a, b)
    den = b ** n
    above = sum(v)  # P(X >= k) numerator, start at k = 0
    best = -1
    for k in range(0, n + 1):
        above -= v[k]           # now above = numerator of P(X >= k+1)
        if (den - above) * alpha.denominator <= alpha.numerator * den:
            best = k
        else:
            break
    return best


def dist_int(n, p):
    """Iterative, non-caching version of the trial-by-trial convolution.
    Returns (integer vector v, denominator d) with P(X=k) = v[k]/d."""
    p = Fraction(p)
    a, b = p.numerator, p.denominator
    miss = b - a
    cur = [1]
    for _ in range(n):
        nxt = [0] * (len(cur) + 1)
        for k, v in enumerate(cur):
            nxt[k] += v * miss
            nxt[k + 1] += v * a
        cur = nxt
    return cur, b ** n


def sf_iter(n, c, p):
    v, d = dist_int(n, p)
    return Fraction(sum(v[max(c, 0):]), d)
