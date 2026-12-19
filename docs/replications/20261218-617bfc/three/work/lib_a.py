"""Method A: exact binomial probabilities from integer binomial coefficients.

P(X = k) = C(n,k) a^k (b-a)^(n-k) / b^n   for p = a/b.
Everything is an int or a fractions.Fraction; no floating point.
"""
from fractions import Fraction
from functools import lru_cache
from math import comb


@lru_cache(maxsize=None)
def _weights(n, a, b):
    return tuple(comb(n, k) * a ** k * (b - a) ** (n - k) for k in range(n + 1))


def weights(n, p):
    """Integer weights w[k] and common denominator d, with P(X=k) = w[k]/d."""
    p = Fraction(p)
    return _weights(n, p.numerator, p.denominator), p.denominator ** n


def pmf(n, p):
    w, d = weights(n, p)
    return [Fraction(x, d) for x in w]


@lru_cache(maxsize=None)
def _tails(n, a, b):
    w = _weights(n, a, b)
    t = [0] * (n + 2)
    for k in range(n, -1, -1):
        t[k] = t[k + 1] + w[k]
    return tuple(t)


def sf(n, c, p):
    """P(X >= c) for X ~ Binomial(n, p), exact."""
    p = Fraction(p)
    if c <= 0:
        return Fraction(1)
    if c > n:
        return Fraction(0)
    return Fraction(_tails(n, p.numerator, p.denominator)[c], p.denominator ** n)


def cdf(n, x, p):
    """P(X <= x), exact."""
    return 1 - sf(n, x + 1, p)


def min_cutoff(n, p0, alpha):
    """Smallest c with P(X >= c | p0) <= alpha (c may be n+1: never reject)."""
    p0 = Fraction(p0)
    alpha = Fraction(alpha)
    t = _tails(n, p0.numerator, p0.denominator)
    d = p0.denominator ** n
    c = n + 1
    while c > 0 and t[c - 1] * alpha.denominator <= alpha.numerator * d:
        c -= 1
    return c


def max_lower_cutoff(n, p1, alpha):
    """Largest d with P(X <= d | p1) <= alpha (d may be -1: never reject)."""
    p1 = Fraction(p1)
    alpha = Fraction(alpha)
    w, den = weights(n, p1)
    acc = 0
    d = -1
    for k in range(n + 1):
        acc += w[k]
        if acc * alpha.denominator <= alpha.numerator * den:
            d = k
        else:
            break
    return d
