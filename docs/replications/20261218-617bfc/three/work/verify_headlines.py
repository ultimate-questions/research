#!/usr/bin/env python3
"""Independent re-computation of every headline number.

Column 'exact A'  : integer binomial coefficients (lib_a), exact rational.
Column 'exact B'  : trial-by-trial convolution (lib_b), exact rational.
Column 'float'    : scipy's regularised incomplete beta function.
Column 'MC'       : seeded Monte Carlo, 2,000,000 simulated sites per rate.
A and B must be identical; float must agree to 1e-10; MC within 4.5 standard errors.
"""
import sys
from fractions import Fraction as F

import numpy as np
from scipy import stats

import lib_a as A
import lib_b as B
import rules as R

sys.setrecursionlimit(10000)
P0, P1 = F(1, 10), F(1, 5)
REPS = 2_000_000
rng = np.random.default_rng(31415926)
_mc = {}


def mc_sites(n, p):
    key = (n, p)
    if key not in _mc:
        _mc[key] = rng.binomial(n, float(p), size=(2, REPS))
    return _mc[key]


def check(label, exactA, exactB, flt, mc):
    assert exactA == exactB, label
    assert abs(float(exactA) - flt) < 1e-10, (label, float(exactA), flt)
    se = (float(exactA) * (1 - float(exactA)) / REPS) ** 0.5
    assert abs(mc - float(exactA)) <= 4.5 * se + 1e-12, (label, mc, float(exactA), se)
    print(f"  {label:58s} {float(exactA):.8f}  {float(exactB):.8f}  {flt:.8f}  {mc:.5f}")


def main():
    print("Independent verification of headline numbers")
    print(f"  {'quantity':58s} {'exact A':>10s}  {'exact B':>10s}  {'float':>10s}  {'MC':>7s}")
    single = [(109, 17), (121, 19), (R.K_N, R.K_C), (R.K_NS, R.K_CS), (R.B_N, R.B_C), (R.D_N, R.D_C)]
    for n, c in single:
        for p, nm in ((P0, "size "), (P1, "power")):
            x = mc_sites(n, p)
            check(f"one site n={n}, c={c}: {nm}", A.sf(n, c, p), B.sf(n, c, p), stats.binom.sf(c - 1, n, float(p)), (x[0] >= c).mean())
    # both must pass / either passes
    for n, c, tag in ((109, 17, "A1"), (R.B_N, R.B_C, "B"), (R.K_N, R.K_C, "C=K"), (R.K_NS, R.K_CS, "K'")):
        for p, nm in ((P0, "joint size "), (P1, "joint power")):
            x = mc_sites(n, p)
            a, b, fl = A.sf(n, c, p) ** 2, B.sf(n, c, p) ** 2, stats.binom.sf(c - 1, n, float(p)) ** 2
            check(f"{tag}: both pass, n={n}, c={c}: {nm}", a, b, fl, ((x[0] >= c) & (x[1] >= c)).mean())
    for n, c, tag in ((109, 17, "A2"), (R.D_N, R.D_C, "D")):
        for p, nm in ((P0, "joint size "), (P1, "joint power")):
            x = mc_sites(n, p)
            a, b = 1 - (1 - A.sf(n, c, p)) ** 2, 1 - (1 - B.sf(n, c, p)) ** 2
            fl = 1 - (1 - stats.binom.sf(c - 1, n, float(p))) ** 2
            check(f"{tag}: either passes, n={n}, c={c}: {nm}", a, b, fl, ((x[0] >= c) | (x[1] >= c)).mean())
    # pooled
    for n, C, tag in ((R.E_N, R.E_C, "E"), (R.E_NS, R.E_CS, "E'"), (R.E2_N, R.E2_C, "E2")):
        for p, nm in ((P0, "size "), (P1, "power")):
            x = mc_sites(n, p)
            check(f"{tag}: pooled, {n}/site, total >= {C}: {nm}", A.sf(2 * n, C, p), B.sf(2 * n, C, p),
                  stats.binom.sf(C - 1, 2 * n, float(p)), (x[0] + x[1] >= C).mean())
    # one site at chance, the other at the alternative (recommended rule and pooled rule)
    n, c = R.K_NS, R.K_CS
    x0, x1 = mc_sites(n, P0)[0], mc_sites(n, P1)[1]
    check("K': both pass, site rates (1/10, 1/5)", A.sf(n, c, P0) * A.sf(n, c, P1), B.sf(n, c, P0) * B.sf(n, c, P1),
          stats.binom.sf(c - 1, n, 0.1) * stats.binom.sf(c - 1, n, 0.2), ((x0 >= c) & (x1 >= c)).mean())
    n, C = R.E_N, R.E_C
    x0, x1 = mc_sites(n, P0)[0], mc_sites(n, P1)[1]
    reg = R.region_pooled(n, n, C)
    a, b = R.prob_A(n, n, P0, P1, reg), R.prob_B(n, n, P0, P1, reg)
    fl = float(stats.binom.pmf(np.arange(n + 1), n, 0.1) @ np.array(reg, float) @ stats.binom.pmf(np.arange(n + 1), n, 0.2))
    check("E: pooled 55/site, site rates (1/10, 1/5)", a, b, fl, (x0 + x1 >= C).mean())
    # lower-tail test of the alternative
    for n, d in ((112, 15), (124, 17), (R.K_N, R.K_C - 1), (R.K_NS, R.K_CS - 1)):
        x = mc_sites(n, P1) if (n, P1) in _mc else mc_sites(n, P1)
        check(f"lower-tail n={n}, d={d}: P(X<=d | 1/5)", A.cdf(n, d, P1), B.cdf(n, d, P1), stats.binom.cdf(d, n, 0.2), (x[0] <= d).mean())
        x = mc_sites(n, P0)
        check(f"lower-tail n={n}, d={d}: P(X<=d | 1/10)", A.cdf(n, d, P0), B.cdf(n, d, P0), stats.binom.cdf(d, n, 0.1), (x[0] <= d).mean())
    print("All headline numbers agree across the four methods.")


if __name__ == "__main__":
    main()
