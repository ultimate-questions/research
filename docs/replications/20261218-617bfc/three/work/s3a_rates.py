#!/usr/bin/env python3
"""Task 3 (first part). Other true hit rates and unequal rates at the two sites.

Exact rationals.  Single-site numbers: lib_a == lib_b asserted.
Two-site numbers: rules.prob (evaluator A == evaluator B asserted).
Sample-size searches for other alternatives: float scan with a margin check,
then exact confirmation (lib_a and lib_b) at and around the reported n.
"""
import math
import sys
from fractions import Fraction as F

import numpy as np
from scipy import stats

import lib_a as A
import lib_b as B
import rules as R
from rules import P0, ALPHA, POWER

sys.setrecursionlimit(10000)


def f(x, d=4):
    return f"{float(x):.{d}f}"


def hoeffding_bound(alpha, beta, delta):
    return ((math.sqrt(math.log(1 / alpha) / 2) + math.sqrt(math.log(1 / beta) / 2)) / delta) ** 2


def float_scan(p1, site_level, site_power, nmax):
    """For each n: best cutoff at per-site level and whether per-site power >= site_power.
    Float (scipy), with a check that no decision is within 1e-9 of its threshold."""
    ok = {}
    cut = {}
    for n in range(2, nmax + 1):
        ks = np.arange(0, n + 2)
        sf0 = stats.binom.sf(ks - 1, n, float(P0))
        idx = np.nonzero(sf0 <= site_level)[0]
        c = int(idx[0])
        assert abs(sf0[c] - site_level) > 1e-9 and (c == 0 or abs(sf0[c - 1] - site_level) > 1e-9)
        pw = stats.binom.sf(c - 1, n, float(p1))
        assert abs(pw - site_power) > 1e-9, (n, pw)
        ok[n] = pw >= site_power
        cut[n] = c
    nf = min(n for n in ok if ok[n])
    fails = [n for n in ok if n > nf and not ok[n]]
    ns = max(fails) + 1 if fails else nf
    return nf, cut[nf], ns, cut[ns], fails


def exact_confirm(n, c, p1, level, power_ok):
    """exact confirmation of cutoff, size and the power condition with both libraries."""
    assert A.min_cutoff(n, P0, level) == c
    sA, pA = A.sf(n, c, P0), A.sf(n, c, p1)
    sB, pB = B.sf_iter(n, c, P0), B.sf_iter(n, c, p1)
    assert sA == sB and pA == pB
    assert sA <= level and power_ok(pA)
    return sA, pA


def main():
    print("=" * 110)
    print("TASK 3a  OTHER TRUE RATES, AND UNEQUAL RATES AT THE TWO SITES")
    print("=" * 110)

    # ------------------------------------------------------------------ 1. power curve of the fixed designs
    rates = [F(1, 10), F(1, 8), F(3, 20), F(7, 40), F(1, 5), F(1, 4), F(3, 10)]
    print("\n1. Probability that ONE site passes, by true hit rate (designs fixed as derived for 1/5)")
    print("   design (n/c)   " + "  ".join(f"p={float(p):.3f}" for p in rates))
    for n, c in ((109, 17), (121, 19), (R.K_N, R.K_C), (R.K_NS, R.K_CS)):
        vals = []
        for p in rates:
            a, b = A.sf(n, c, p), B.sf(n, c, p)
            assert a == b
            vals.append(a)
        print(f"   {n:4d}/{c:<3d}       " + "  ".join(f(v).rjust(7) for v in vals))

    # ------------------------------------------------------------------ 2. sample size if the alternative were different
    print("\n2. Sample size needed if the alternative of interest were 0.15, 0.20 or 0.25 (chance 1/10, exact)")
    print("   'first' = smallest n meeting the requirement; 'stable' = smallest n from which it is met at every larger n")
    print(f"   {'alternative':11s} {'requirement':52s} {'first n (c)':>13s} {'stable n (c)':>14s}  size / power at stable n")
    found = {}
    for p1 in (F(3, 20), F(1, 5), F(1, 4)):
        delta = float(p1 - P0)
        for label, lvl, lvl_f, pw_f, cond, hbeta in (
            ("single site: size <= .05, power >= .90", ALPHA, 0.05, 0.90, lambda x: x >= POWER, 0.10),
            ("two sites, both pass, each <= .05, joint power >= .90", ALPHA, 0.05, math.sqrt(0.9), lambda x: x * x >= POWER, 1 - math.sqrt(0.9)),
            ("two sites, both pass, each <= .05 and power >= .95", ALPHA, 0.05, 0.95, lambda x: x >= F(19, 20), 0.05),
        ):
            nmax = int(hoeffding_bound(0.05, hbeta, delta)) + 2
            nf, cf, ns, cs, fails = float_scan(p1, lvl_f, pw_f, nmax)
            exact_confirm(nf, cf, p1, lvl, cond)
            sA, pA = exact_confirm(ns, cs, p1, lvl, cond)
            # exact: n just below 'first' and just below 'stable' must fail (best cutoff)
            for nn in (nf - 1, ns - 1):
                cc = A.min_cutoff(nn, P0, lvl)
                assert not cond(A.sf(nn, cc, p1)), nn
                assert not cond(B.sf_iter(nn, cc, p1)), nn
            found[(p1, label)] = (nf, ns)
            print(f"   {float(p1):<11.2f} {label:52s} {nf:6d} ({cf:3d}) {ns:8d} ({cs:3d})   {f(sA, 5)} / {f(pA, 5)}   [scan to {nmax}, Hoeffding-complete]")
    print("   Pooled two-site analysis needs the single-site n in total (half per site, rounded up to an even total).")
    l1, l3 = "single site: size <= .05, power >= .90", "two sites, both pass, each <= .05 and power >= .95"
    a15, a20 = found[(F(3, 20), l1)], found[(F(1, 5), l1)]
    k15, k20 = found[(F(3, 20), l3)], found[(F(1, 5), l3)]
    print(f"   Ratio of the 0.15 requirement to the 0.20 requirement: {a15[0]/a20[0]:.2f} (single, first), {a15[1]/a20[1]:.2f} (single, stable),"
          f" {k15[1]/k20[1]:.2f} (two-site rule, stable).")

    # ------------------------------------------------------------------ 3 & 4. two-site rules at other rates
    rules = R.standard_rules()
    q15, q20, q25, q30 = F(3, 20), F(1, 5), F(1, 4), F(3, 10)
    print("\n3. Every two-site rule when BOTH sites share the true rate (exact probability of 'replicated')")
    print(f"{'id':5s} {'rule':44s} {'p=0.15':>8s} {'p=0.20':>8s} {'p=0.25':>8s}")
    for rid, desc, n1, n2, reg in rules:
        v = [R.prob(n1, n2, p, p, reg) for p in (q15, q20, q25)]
        print(f"{rid:5s} {desc:44s} " + " ".join(f(x).rjust(8) for x in v))

    print("\n4. Unequal true rates at the two sites (site 1, site 2); exact probability of 'replicated'")
    combos = [(q15, q25), (q25, q15), (q15, q20), (q20, q15), (q20, q25), (q25, q20), (P0, q30), (q30, P0)]
    print(f"{'id':5s} {'rule':44s} " + " ".join(f"({float(a):.2f},{float(b):.2f})".rjust(11) for a, b in combos))
    for rid, desc, n1, n2, reg in rules:
        v = [R.prob(n1, n2, a, b, reg) for a, b in combos]
        print(f"{rid:5s} {desc:44s} " + " ".join(f(x).rjust(11) for x in v))
    print("   Note: (0.15, 0.25) and (0.10, 0.30) have the same average rate, 0.20, as the design alternative.")


if __name__ == "__main__":
    main()
