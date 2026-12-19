"""Sample-size scans shared by several scripts.

upper_scan: for each n, best upper cutoff c (smallest c with P(X>=c|p0) <= level)
            and whether P(X>=c|p1) >= power.  Float scan with a 1e-9 margin
            check, then exact confirmation with lib_a and lib_b at the reported
            n and at the n just below each.
lower_scan: mirror image, for the lower-tail test of the alternative.
The scan runs to the Hoeffding bound, beyond which the requirement is
guaranteed, so 'stable' is proven and not merely observed.
"""
import math
from fractions import Fraction as F

import numpy as np
from scipy import stats

import lib_a as A
import lib_b as B


def hoeffding_bound(alpha, beta, delta):
    return ((math.sqrt(math.log(1 / alpha) / 2) + math.sqrt(math.log(1 / beta) / 2)) / delta) ** 2


def upper_scan(p0, p1, level, power, nmax=None):
    p0, p1, level, power = F(p0), F(p1), F(level), F(power)
    if nmax is None:
        nmax = int(hoeffding_bound(float(level), 1 - float(power), float(p1 - p0))) + 2
    ok, cut = {}, {}
    for n in range(2, nmax + 1):
        ks = np.arange(0, n + 2)
        sf0 = stats.binom.sf(ks - 1, n, float(p0))
        c = int(np.nonzero(sf0 <= float(level))[0][0])
        assert abs(sf0[c] - float(level)) > 1e-9 and (c == 0 or abs(sf0[c - 1] - float(level)) > 1e-9)
        pw = stats.binom.sf(c - 1, n, float(p1))
        assert abs(pw - float(power)) > 1e-9
        ok[n], cut[n] = pw >= float(power), c
    nf = min(n for n in ok if ok[n])
    fails = [n for n in ok if n > nf and not ok[n]]
    ns = max(fails) + 1 if fails else nf
    out = []
    for n in (nf, ns):
        c = cut[n]
        assert A.min_cutoff(n, p0, level) == c
        sA, pA = A.sf(n, c, p0), A.sf(n, c, p1)
        assert sA == B.sf_iter(n, c, p0) and pA == B.sf_iter(n, c, p1)
        assert sA <= level and pA >= power
        cc = A.min_cutoff(n - 1, p0, level)
        assert A.sf(n - 1, cc, p1) < power and B.sf_iter(n - 1, cc, p1) < power
        out.append((n, c, sA, pA))
    return out[0], out[1], fails, nmax


def lower_scan(p0, p1, level, power, nmax=None):
    """Lower-tail test of the alternative p1: reject 'rate >= p1' when X <= d,
    with P(X<=d|p1) <= level, and require P(X<=d|p0) >= power."""
    p0, p1, level, power = F(p0), F(p1), F(level), F(power)
    if nmax is None:
        nmax = int(hoeffding_bound(float(level), 1 - float(power), float(p1 - p0))) + 2
    ok, cut = {}, {}
    for n in range(2, nmax + 1):
        ks = np.arange(-1, n + 1)
        cdf1 = stats.binom.cdf(ks, n, float(p1))
        idx = np.nonzero(cdf1 <= float(level))[0]
        d = int(ks[idx[-1]])
        assert abs(cdf1[idx[-1]] - float(level)) > 1e-9
        if idx[-1] + 1 < len(ks):
            assert abs(cdf1[idx[-1] + 1] - float(level)) > 1e-9
        pw = stats.binom.cdf(d, n, float(p0)) if d >= 0 else 0.0
        assert abs(pw - float(power)) > 1e-9
        ok[n], cut[n] = pw >= float(power), d
    nf = min(n for n in ok if ok[n])
    fails = [n for n in ok if n > nf and not ok[n]]
    ns = max(fails) + 1 if fails else nf
    out = []
    for n in (nf, ns):
        d = cut[n]
        assert A.max_lower_cutoff(n, p1, level) == d == B.max_lower_cutoff(n, p1, level)
        sA, pA = A.cdf(n, d, p1), A.cdf(n, d, p0)
        vb1, db1 = B.dist_int(n, p1)
        vb0, db0 = B.dist_int(n, p0)
        assert sA == F(sum(vb1[:d + 1]), db1) and pA == F(sum(vb0[:d + 1]), db0)
        assert sA <= level and pA >= power
        dd = A.max_lower_cutoff(n - 1, p1, level)
        assert A.cdf(n - 1, dd, p0) < power
        out.append((n, d, sA, pA))
    return out[0], out[1], fails, nmax
