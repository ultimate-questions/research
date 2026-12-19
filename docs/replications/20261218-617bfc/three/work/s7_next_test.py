#!/usr/bin/env python3
"""Tasks 6 and 7. How large a check must be to detect a violation, and what a
concurrent control arm of non-eligible participants can show.

(1) One-sample detection: number of control (or audit) trials needed to detect
    a no-effect hit rate h > 1/10 with a one-sided exact test, size <= 0.05,
    power >= 0.90.  Exact (lib_a == lib_b) for h >= 0.12; for smaller shifts
    the n is too large for the second exact method and floats are used
    (scipy's binomial tail versus direct log-gamma summation of the pmf).
(2) Two-arm comparison: eligible arm versus control arm, unconditional
    one-sided z-test on the difference of hit rates; exact enumeration of the
    rejection region with float binomial weights (numpy), cross-checked with
    exact rational enumeration for the smallest configuration.
"""
import math
import sys
from fractions import Fraction as F

import numpy as np
from scipy import stats

import lib_a as A
import lib_b as B
import rules as R
import scanlib
from rules import P0, P1, ALPHA, POWER

sys.setrecursionlimit(10000)


def fast_float_scan(p0, p1, level, power, nmax):
    ns = np.arange(2, nmax + 1)
    c = stats.binom.isf(level, ns, p0) + 1          # smallest c with P(X >= c) <= level
    pw = stats.binom.sf(c - 1, ns, p1)
    ok = pw >= power
    nf = int(ns[np.argmax(ok)])
    bad = ns[(ns > nf) & (~ok)]
    nstab = int(bad.max()) + 1 if len(bad) else nf
    return nf, int(c[nf - 2]), nstab, int(c[nstab - 2])


def own_tail(n, c, p):
    """P(X >= c) by direct summation of the pmf from log-gamma terms (written
    independently of scipy's incomplete-beta routine)."""
    lp, lq = math.log(p), math.log1p(-p)
    lg = math.lgamma
    base = lg(n + 1)
    return math.fsum(math.exp(base - lg(k + 1) - lg(n - k + 1) + k * lp + (n - k) * lq) for k in range(c, n + 1))


def main():
    print("=" * 110)
    print("TASKS 6-7  DETECTING VIOLATIONS; THE CONCURRENT CONTROL ARM")
    print("=" * 110)
    print("\n1. Trials needed to detect that the no-effect hit rate is h rather than 1/10")
    print("   (one-sided exact binomial test, size <= 0.05, power >= 0.90; applies equally to a control arm of")
    print("    non-eligible participants, to a leak audit, or to checking how often one image is used as target)")
    print(f"   {'h':>8s} {'leak fraction':>14s} {'first n (c)':>16s} {'stable n (c)':>16s}   method")
    for h in (F(21, 200), F(11, 100)):
        nmax = int(scanlib.hoeffding_bound(0.05, 0.10, float(h - P0))) + 2
        nf, cf, ns, cs = fast_float_scan(0.1, float(h), 0.05, 0.90, nmax)
        for n, c in ((nf, cf), (ns, cs)):
            s1, s2 = stats.binom.sf(c - 1, n, 0.1), own_tail(n, c, 0.1)
            p1, p2 = stats.binom.sf(c - 1, n, float(h)), own_tail(n, c, float(h))
            assert abs(s1 - s2) < 1e-8 and abs(p1 - p2) < 1e-8 and s1 <= 0.05 and p1 >= 0.90
        print(f"   {float(h):8.4f} {float((h - P0) / (1 - P0)):14.4f} {nf:10d} ({cf:4d}) {ns:9d} ({cs:4d})   float, two float methods agree (scan to {nmax})")
    for h in (F(3, 25), F(1, 8), F(1, 7), F(3, 20), F(1, 5)):
        first, stable, fails, nmax = scanlib.upper_scan(P0, h, ALPHA, POWER)
        print(f"   {float(h):8.4f} {float((h - P0) / (1 - P0)):14.4f} {first[0]:10d} ({first[1]:4d}) {stable[0]:9d} ({stable[1]:4d})   exact, lib_a == lib_b (scan to {nmax})")
    print("   Reading: the eligible trials themselves (147 per site) cannot reveal a no-effect rate of 0.12, which already")
    print("   quadruples the false-pass probability; a control arm of about 2,000 can.")

    print("\n2. Control arm available for free: enrolled participants who do NOT become eligible.")
    print("   With eligibility fraction f, each eligible trial comes with (1-f)/f non-eligible participants.")
    print(f"   {'f':>6s} {'controls per eligible trial':>28s} {'controls for 147 eligible':>26s} {'for 294 (two sites)':>20s}")
    for fr in (F(1, 2), F(3, 10), F(1, 5), F(1, 10), F(1, 20), F(1, 50)):
        k = (1 - fr) / fr
        print(f"   {float(fr):6.2f} {float(k):28.2f} {float(147 * k):26.0f} {float(294 * k):20.0f}")

    print("\n3. What the control arm shows under each explanation of a passing result")
    print("   P(control arm of size m 'passes' the same one-sided 0.05 test against 1/10), exact (lib_a == lib_b)")
    ms = (147, 294, 735, 1323, 2646)
    hs = (F(1, 10), F(3, 25), F(3, 20), F(1, 5))
    print(f"   {'control no-effect rate':>24s} " + " ".join(f"m={m}".rjust(9) for m in ms))
    for h in hs:
        vals = []
        for m in ms:
            c = A.min_cutoff(m, P0, ALPHA)
            a = A.sf(m, c, h)
            assert a == B.sf_iter(m, c, h)
            vals.append(float(a))
        print(f"   {float(h):24.3f} " + " ".join(f"{v:9.4f}" for v in vals))
    print("   (m = 1323 and 2646 are the controls that come with 147 and 294 eligible trials when f = 0.10.)")

    print("\n4. Two-arm comparison: eligible arm (n_e) versus control arm (m), one-sided test that the eligible hit rate")
    print("   exceeds the control hit rate (unconditional z-test with pooled variance, critical value 1.6449);")
    print("   probability of declaring 'eligible > control' under each explanation")
    zc = stats.norm.isf(0.05)

    def region(ne, m):
        xe = np.arange(ne + 1)[:, None]
        xc = np.arange(m + 1)[None, :]
        pe, pc = xe / ne, xc / m
        pp = (xe + xc) / (ne + m)
        se = np.sqrt(pp * (1 - pp) * (1 / ne + 1 / m))
        with np.errstate(divide='ignore', invalid='ignore'):
            z = np.where(se > 0, (pe - pc) / se, 0.0)
        return z >= zc

    def prob(ne, m, pe, pc, reg):
        return float(stats.binom.pmf(np.arange(ne + 1), ne, pe) @ reg @ stats.binom.pmf(np.arange(m + 1), m, pc))

    # exact rational cross-check on the smallest configuration
    ne, m = 147, 147
    reg = region(ne, m)
    ex = R.prob_B(ne, m, P1, P0, reg.tolist())
    assert abs(float(ex) - prob(ne, m, 0.2, 0.1, reg)) < 1e-9
    print(f"   {'n_e':>5s} {'m':>6s} | {'real effect':>12s} {'leak / bias':>12s} {'leak / bias':>12s} {'chance':>10s} | {'selection on':>13s}")
    print(f"   {'':>5s} {'':>6s} | {'(.20 vs .10)':>12s} {'(.20 vs .20)':>12s} {'(.15 vs .15)':>12s} {'(.10 vs .10)':>10s} | {'eligible only':>13s}")
    for ne, m in ((147, 147), (147, 735), (147, 1323), (294, 294), (294, 1470), (294, 2646)):
        reg = region(ne, m)
        vals = [prob(ne, m, a, b, reg) for a, b in ((0.2, 0.1), (0.2, 0.2), (0.15, 0.15), (0.1, 0.1))]
        print(f"   {ne:5d} {m:6d} | {vals[0]:12.4f} {vals[1]:12.4f} {vals[2]:12.4f} {vals[3]:10.4f} | {'= real effect':>13s}")
    print("   The last column is the limit of this control: an artifact that acts only on eligible trials (post hoc")
    print("   eligibility decisions, optional stopping, cueing only eligible participants) looks like a real effect here.")


if __name__ == "__main__":
    main()
