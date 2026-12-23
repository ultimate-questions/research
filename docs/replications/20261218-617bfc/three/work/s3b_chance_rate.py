#!/usr/bin/env python3
"""Task 3 (second part). What if the no-effect hit rate is not exactly 1/10?

Covers non-uniform target use combined with response preferences, partial
leakage of the target, and fewer effective options.  Exact rationals;
lib_a == lib_b asserted for single-site numbers, evaluator A == evaluator B
for two-site numbers.
"""
import itertools
import sys
from fractions import Fraction as F

from scipy import stats
from scipy.optimize import brentq

import lib_a as A
import lib_b as B
import rules as R
import scanlib
from rules import P0, P1, ALPHA, POWER

sys.setrecursionlimit(10000)


def f(x, d=4):
    return f"{float(x):.{d}f}"


def sfx(n, c, p):
    a, b = A.sf(n, c, p), B.sf(n, c, p)
    assert a == b
    return a


def main():
    print("=" * 110)
    print("TASK 3b  THE CHANCE RATE IS NOT EXACTLY 1/10")
    print("=" * 110)

    # ------------------------------------------------------------------ 1. targets x responses
    print("\n1. Hit probability with no effect = sum_i P(target = i) * P(response = i)   (target independent of response)")
    # (a) uniform targets: any response distribution gives exactly 1/10
    for r in ([F(1, 10)] * 10, [F(1, 2), F(1, 2)] + [F(0)] * 8, [F(1)] + [F(0)] * 9,
              [F(k, 55) for k in range(1, 11)]):
        assert sum(r) == 1
        h = sum(F(1, 10) * ri for ri in r)
        assert h == F(1, 10)
    print("   (a) uniform targets: hit probability is exactly 1/10 for every response distribution (4 extreme cases checked exactly).")
    # brute-force check of the stronger statement: with independent uniform targets the hit
    # COUNT is Binomial(n, 1/k) whatever the (possibly dependent) responses are
    k, n = 3, 5
    for resp in ((0, 0, 0, 0, 0), (0, 1, 2, 0, 1), (2, 2, 2, 1, 1)):
        counts = [0] * (n + 1)
        for tg in itertools.product(range(k), repeat=n):
            counts[sum(1 for a_, b_ in zip(tg, resp) if a_ == b_)] += 1
        dist = [F(c_, k ** n) for c_ in counts]
        assert dist == A.pmf(n, F(1, k)) == B.dist(n, F(1, k))
    print("       Brute force (5 participants, 3 options, all 243 target vectors): the hit count is exactly Binomial(5, 1/3)")
    print("       for any fixed response vector, including everyone giving the same response.  So with independent uniform")
    print("       targets the test's size does not depend on response preferences or on dependence between responses.")
    # (b) one over-used target and a response preference for it
    print("   (b) one image is the target with probability a and is chosen with probability b (others uniform):")
    print("       hit rate h = a*b + (1-a)(1-b)/9.   Rows a, columns b.")
    As = [F(1, 10), F(3, 25), F(3, 20), F(1, 5), F(3, 10)]
    Bs = [F(1, 10), F(1, 5), F(3, 10), F(1, 2), F(1)]
    print("         a \\ b   " + "  ".join(f"{float(b):6.2f}" for b in Bs))
    for a in As:
        row = []
        for b in Bs:
            t = [a] + [(1 - a) / 9] * 9
            r = [b] + [(1 - b) / 9] * 9
            h = sum(x * y for x, y in zip(t, r))
            assert h == a * b + (1 - a) * (1 - b) / 9
            row.append(h)
        print(f"         {float(a):5.2f}   " + "  ".join(f"{float(h):6.4f}" for h in row))
    print("   (c) half the images over-used as targets by a factor (1+e), half under-used (1-e); responses likewise (1+g):")
    print("       h = (1 + e*g)/10.   e.g. " + ", ".join(
        f"e=g={float(e):.1f}: h={float((1 + e * e) / 10):.4f}" for e in (F(1, 5), F(3, 10), F(1, 2), F(7, 10))))
    for e in (F(1, 5), F(1, 2)):
        t = [(1 + e) / 10] * 5 + [(1 - e) / 10] * 5
        assert sum(x * y for x, y in zip(t, t)) == (1 + e * e) / 10
    print("   (d) upper bound: h <= max_i P(target = i); reached when every participant picks the most used image.")

    # ------------------------------------------------------------------ 2. leakage and effective options
    print("\n2. Mechanisms mapped to a no-effect hit rate")
    print("   leak fraction L (target known on a fraction L of trials, pure guess otherwise): h = L + (1-L)/10")
    for L in (F(1, 100), F(1, 50), F(1, 20), F(1, 10), F(1, 9)):
        print(f"      L = {float(L):.4f}  ->  h = {float(L + (1 - L) / 10):.4f}")
    assert F(1, 9) + (1 - F(1, 9)) / 10 == F(1, 5)
    print("      L = 1/9 reproduces the alternative 1/5 EXACTLY: one leaked trial in nine is indistinguishable from the effect.")
    print("   k effective options (decoys that can be ruled out by normal means): h = 1/k")
    for k in (10, 9, 8, 7, 6, 5):
        print(f"      k = {k:2d}  ->  h = {1/k:.4f}")
    print("      five effective options reproduce the alternative exactly.")
    print("   partial elimination: on a fraction L of trials m decoys can be ruled out: h = L/(10-m) + (1-L)/10")
    for L, m in ((F(1, 2), 2), (F(1, 2), 5), (F(1, 4), 5), (F(1, 1), 3)):
        print(f"      L = {float(L):.2f}, m = {m}  ->  h = {float(L / (10 - m) + (1 - L) / 10):.4f}")

    # ------------------------------------------------------------------ 3. actual size by true no-effect rate
    hs = [F(1, 10), F(21, 200), F(11, 100), F(1, 9), F(3, 25), F(1, 8), F(13, 100), F(1, 7), F(3, 20), F(1, 6), F(1, 5)]
    print("\n3. Actual probability of passing when there is NO effect but the no-effect hit rate is h (single site, exact)")
    print("   design     " + " ".join(f"{float(h):7.4f}" for h in hs))
    for n, c in ((109, 17), (121, 19), (R.K_N, R.K_C), (R.K_NS, R.K_CS)):
        print(f"   {n}/{c:<5d} " + " ".join(f(sfx(n, c, h)).rjust(7) for h in hs))
    print("   corresponding leak fraction L = (h - 0.1)/0.9:")
    print("              " + " ".join(f"{float((h - P0) / (1 - P0)):7.4f}" for h in hs))

    print("\n   No-effect hit rate at which the single-site false-pass probability reaches a given level (float root):")
    print("   design      size=0.10   size=0.25   size=0.50   (and the leak fraction L that produces it)")
    for n, c in ((109, 17), (121, 19), (R.K_N, R.K_C), (R.K_NS, R.K_CS)):
        cells = []
        for target in (0.10, 0.25, 0.50):
            h = brentq(lambda p: stats.binom.sf(c - 1, n, p) - target, 0.1, 0.5)
            cells.append(f"{h:.4f} (L={(h - 0.1) / 0.9:.4f})")
        print(f"   {n}/{c:<5d} " + "  ".join(cells))

    print("\n4. Two-site rules when the SAME bias is present at BOTH sites (a shared procedural flaw replicates);")
    print("   exact probability of 'replicated' with no real effect")
    rules = R.standard_rules()
    hs2 = [F(1, 10), F(11, 100), F(3, 25), F(1, 8), F(1, 7), F(3, 20), F(1, 6), F(1, 5)]
    print(f"{'id':5s} {'rule':44s} " + " ".join(f"{float(h):7.4f}" for h in hs2))
    for rid, desc, n1, n2, reg in rules:
        print(f"{rid:5s} {desc:44s} " + " ".join(f(R.prob(n1, n2, h, h, reg)).rjust(7) for h in hs2))

    # ------------------------------------------------------------------ 5. designing against a bounded bias
    print("\n5. Sample size if the test must hold size <= 0.05 against a no-effect rate as high as h_max")
    print("   (test 'rate <= h_max' against 1/5; single site, power 0.90; and per-site power 0.95 for the two-site rule)")
    print(f"   {'h_max':8s} {'power':6s} {'first n (c)':>14s} {'stable n (c)':>14s}   size / power at stable n    n relative to h_max = 0.10 (first, stable)")
    base = {}
    for hmax in (F(1, 10), F(21, 200), F(11, 100), F(3, 25), F(1, 8), F(1, 7)):
        for pw in (POWER, F(19, 20)):
            first, stable, fails, nmax = scanlib.upper_scan(hmax, P1, ALPHA, pw)
            if hmax == F(1, 10):
                base[pw] = (first[0], stable[0])
            print(f"   {float(hmax):<8.4f} {float(pw):<6.2f} {first[0]:8d} ({first[1]:3d}) {stable[0]:8d} ({stable[1]:3d})   {f(stable[2], 5)} / {f(stable[3], 5)}"
                  f"          {first[0] / base[pw][0]:.2f}, {stable[0] / base[pw][1]:.2f}")
    print("   (If leakage also adds to a real effect the alternative moves too; this table holds the alternative at 1/5.)")


if __name__ == "__main__":
    main()
