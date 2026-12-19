#!/usr/bin/env python3
"""Task 4. Evidence, separately from power.  No prior probabilities anywhere.

For each count near the cutoff: exact p-values against 1/10 (upper tail) and
against 1/5 (lower tail), exact Clopper-Pearson limits, and the likelihood
ratio LR = L(1/5)/L(1/10) = 2^x (8/9)^(n-x).

Checks: tails lib_a == lib_b (exact).  LR: exact rational computed two ways
(closed form, and ratio of the two exact binomial probabilities).
Clopper-Pearson: scipy beta quantiles versus bisection on the exact rational
binomial tail (agreement asserted to 1e-8).
"""
import math
import sys
from fractions import Fraction as F
from math import comb

import numpy as np
from scipy import stats

import lib_a as A
import lib_b as B
import rules as R
import scanlib
from rules import P0, P1, ALPHA, POWER

sys.setrecursionlimit(10000)


def f(x, d=4):
    return f"{float(x):.{d}f}"


def lr(n, x):
    """exact likelihood ratio L(1/5)/L(1/10) at x hits in n trials (two ways, asserted equal)."""
    closed = F(2) ** x * F(8, 9) ** (n - x)
    w1, d1 = A.weights(n, P1)
    w0, d0 = A.weights(n, P0)
    ratio = F(w1[x], d1) / F(w0[x], d0)
    assert closed == ratio
    return closed


def tail_ge(n, x, a, b):
    """exact P(X >= x) for p = a/b as a Fraction (no caching)."""
    return F(sum(comb(n, k) * a ** k * (b - a) ** (n - k) for k in range(x, n + 1)), b ** n)


def bisect_p(fn, target, increasing, iters=36):
    """dyadic bisection for p in (0,1) with fn(p) == target; fn monotone."""
    lo, hi = 0, 1 << iters
    den = 1 << iters
    for _ in range(iters):
        mid = (lo + hi) // 2
        v = fn(mid, den)
        if (v < target) == increasing:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2 / den


def cp_limits(n, x, level):
    """one-sided Clopper-Pearson limits at tail probability `level`:
    lower L solves P(X >= x | L) = level; upper U solves P(X <= x | U) = level."""
    lv = float(level)
    lo_s = stats.beta.ppf(lv, x, n - x + 1) if x > 0 else 0.0
    up_s = stats.beta.ppf(1 - lv, x + 1, n - x) if x < n else 1.0
    lo_b = bisect_p(lambda a, b: tail_ge(n, x, a, b), F(level), True) if x > 0 else 0.0
    up_b = bisect_p(lambda a, b: 1 - tail_ge(n, x + 1, a, b), F(level), False) if x < n else 1.0
    assert abs(lo_s - lo_b) < 1e-8 and abs(up_s - up_b) < 1e-8, (n, x, lo_s, lo_b, up_s, up_b)
    return lo_s, up_s


def main():
    print("=" * 118)
    print("TASK 4  EVIDENCE AT AND NEAR THE CUTOFF")
    print("=" * 118)
    lnr = math.log(9 / 8) / math.log(9 / 4)
    print(f"\nLikelihood ratio LR = L(1/5)/L(1/10) = 2^x (8/9)^(n-x).  LR > 1 exactly when x/n > ln(9/8)/ln(9/4) = {lnr:.6f}.")
    print("Each extra hit multiplies LR by 9/4 = 2.25.")
    print(f"Four extra hits multiply LR by (9/4)^4 = {float(F(9, 4) ** 4):.2f}.")

    # ------------------------------------------------------------------ 1. counts near the cutoff
    for n, c, label in ((109, 17, "single site, smallest n"), (121, 19, "single site, stable n"),
                        (R.K_N, R.K_C, "per site, two-site rule, smallest n"), (R.K_NS, R.K_CS, "per site, two-site rule, stable n")):
        d = A.max_lower_cutoff(n, P1, ALPHA)
        assert d == B.max_lower_cutoff(n, P1, ALPHA)
        print(f"\n--- n = {n}, pass when X >= {c}  ({label}); lower-tail test rejects 1/5 when X <= {d}")
        print(f"   {'x':>3s} {'x/n':>7s} {'P(X>=x|.1)':>11s} {'P(X<=x|.2)':>11s} {'LR(.2:.1)':>10s}   {'95% CI (two-sided)':>20s} {'95% lower':>10s} {'95% upper':>10s}   verdicts")
        for x in range(c - 4, c + 5):
            pu_a, pu_b = A.sf(n, x, P0), B.sf(n, x, P0)
            pl_a, pl_b = A.cdf(n, x, P1), B.cdf(n, x, P1)
            assert pu_a == pu_b and pl_a == pl_b
            L = lr(n, x)
            lo2, up2 = cp_limits(n, x, F(1, 40))
            lo1, up1 = cp_limits(n, x, F(1, 20))
            v = []
            v.append("PASS" if x >= c else "fail")
            v.append("LR favours 1/5" if L > 1 else "LR favours chance")
            if x <= d:
                v.append("rejects 1/5")
            flag = ""
            if x >= c and L < 1:
                flag = "  <== passes but favours chance"
            if x < c and L > 1:
                flag = "  <== fails but favours 1/5"
            # duality checks: pass <=> one-sided lower limit above 1/10 ; rejects 1/5 <=> one-sided upper limit below 1/5
            assert (x >= c) == (lo1 > 0.1) and (x <= d) == (up1 < 0.2)
            print(f"   {x:3d} {x/n:7.4f} {float(pu_a):11.5f} {float(pl_a):11.5f} {float(L):10.3f}   [{lo2:.4f}, {up2:.4f}]   {lo1:10.4f} {up1:10.4f}   {'; '.join(v)}{flag}")

    # ------------------------------------------------------------------ 2. where a pass can favour chance
    print("\n--- Where does a bare pass (X = cutoff) favour chance over 1/5?  (exact integer comparison)")
    bad = []
    for n in range(2, 801):
        c = A.min_cutoff(n, P0, ALPHA)
        assert c == B.min_cutoff(n, P0, ALPHA)
        if c <= n and 2 ** c * 8 ** (n - c) < 9 ** (n - c):
            bad.append(n)
    good_after = [n for n in range(bad[0], 801) if n not in bad]
    print(f"   Scan n = 2..800 of the exact 0.05 test: smallest n at which the cutoff count has LR < 1: {bad[0]};")
    print(f"   n above that where the cutoff count still has LR >= 1: {good_after};  so from n = {max(good_after) + 1 if good_after else bad[0]} on, every bare pass favours chance.")
    # beyond the scan: Hoeffding gives cutoff/n < 0.1 + sqrt(ln(20)/(2n)) + 1/n, which is below the LR = 1 fraction for n >= 800
    bound800 = 0.1 + math.sqrt(math.log(20) / (2 * 800)) + 1 / 800
    assert bound800 < lnr
    print(f"   (For n >= 800 this is guaranteed: Hoeffding bounds the cutoff fraction by {bound800:.5f} < {lnr:.5f}, and the bound falls with n.)")
    print("   Minimum-evidence passing outcomes of each two-site rule (LR for 'both sites 1/5' against 'both sites 1/10'):")
    print(f"   {'id':5s} {'rule':44s} {'weakest passing outcome':>26s} {'total/N':>10s} {'joint LR':>10s}")
    for rid, desc, n1, n2, reg in R.standard_rules():
        best = None
        for x1 in range(n1 + 1):
            for x2 in range(n2 + 1):
                if reg[x1][x2]:
                    if best is None or x1 + x2 < best[0]:
                        best = (x1 + x2, x1, x2)
                    break
        tot, x1, x2 = best
        L = lr(n1, x1) * lr(n2, x2)
        assert L == lr(n1 + n2, tot)
        print(f"   {rid:5s} {desc:44s} {f'({x1}, {x2})':>26s} {f'{tot}/{n1+n2}':>10s} {float(L):10.3g}{'   <== passes but favours chance' if L < 1 else ''}")
    print("   Pooling the two recommended sites (2 x 147 = 294) and testing the total at 0.05:")
    N = 2 * R.K_NS
    cN = A.min_cutoff(N, P0, ALPHA)
    dN = A.max_lower_cutoff(N, P1, ALPHA)
    assert cN == B.min_cutoff(N, P0, ALPHA) and dN == B.max_lower_cutoff(N, P1, ALPHA)
    both = [x for x in range(cN, dN + 1)]
    lt1 = [x for x in range(cN, N + 1) if lr(N, x) < 1]
    print(f"     pooled cutoff {cN}; lower-tail test rejects 1/5 at totals <= {dN}; totals {both[0]}..{both[-1]} reject BOTH chance and 1/5;")
    print(f"     totals {lt1[0]}..{lt1[-1]} pass the pooled test while LR < 1 (LR at {cN}: {float(lr(N, cN)):.4f}).")
    print(f"     The two-site rule's weakest pass (22, 22) = 44/294 has pooled p-value {float(A.sf(N, 44, P0)):.5f} and LR {float(lr(N, 44)):.3f}.")
    print(f"     Odds in favour of chance (1/LR): pooled total {cN}/{N}: {float(1 / lr(N, cN)):.1f} to 1;"
          f" reading B's weakest pass (10, 10) of 75 each: {float(1 / (lr(75, 10) ** 2)):.2f} to 1.")

    # ------------------------------------------------------------------ 3. lower-tail test of the alternative
    print("\n--- Lower-tail test of the alternative: reject 'hit rate >= 1/5' when X <= d, with P(X <= d | 1/5) <= 0.05")
    print("    Requirement for a null result to count against the alternative: P(X <= d | 1/10) >= power.")
    for pw in (POWER, F(19, 20)):
        first, stable, fails, nmax = scanlib.lower_scan(P0, P1, ALPHA, pw)
        print(f"    power {float(pw):.2f}: smallest n = {first[0]} (d = {first[1]}; size {f(first[2], 5)}, power {f(first[3], 5)});"
              f" always met from n = {stable[0]} (d = {stable[1]}; size {f(stable[2], 5)}, power {f(stable[3], 5)})")
        print(f"               failures above the smallest: {fails}  [scan to {nmax}, Hoeffding-complete]")

    print("\n--- Three-zone reading of a single site: X >= c rejects chance; X <= d rejects 1/5; in between inconclusive")
    print(f"   {'n':>4s} {'c':>3s} {'d':>3s} {'inconclusive counts':>20s} | under 1/10: {'rej chance':>10s} {'inconcl.':>9s} {'rej 1/5':>8s} | under 1/5: {'rej chance':>10s} {'inconcl.':>9s} {'rej 1/5':>8s}")
    for n in (109, 121, 128, R.K_N, R.K_NS, 160):
        c = A.min_cutoff(n, P0, ALPHA)
        d = A.max_lower_cutoff(n, P1, ALPHA)
        assert c == B.min_cutoff(n, P0, ALPHA) and d == B.max_lower_cutoff(n, P1, ALPHA)
        row = []
        for p in (P0, P1):
            up, lowt = A.sf(n, c, p), A.cdf(n, min(d, c - 1), p)
            mid = 1 - up - lowt if d < c - 1 else F(0)
            row.append((up, mid, lowt))
        zone = f"{d+1}..{c-1}" if d < c - 1 else ("none" if d == c - 1 else f"overlap {c}..{d}")
        print(f"   {n:4d} {c:3d} {d:3d} {zone:>20s} |             {f(row[0][0]):>10s} {f(row[0][1]):>9s} {f(row[0][2]):>8s} |"
              f"            {f(row[1][0]):>10s} {f(row[1][1]):>9s} {f(row[1][2]):>8s}")

    print("\n--- Sample size for the design to separate the two rates in BOTH directions (single site, exact)")
    # (i) both one-sided tests each have size <= .05 and power >= .90 at the same n
    def both_ok(n, pw):
        c = A.min_cutoff(n, P0, ALPHA)
        d = A.max_lower_cutoff(n, P1, ALPHA)
        return A.sf(n, c, P1) >= pw and d >= 0 and A.cdf(n, d, P0) >= pw
    for pw, tag in ((POWER, "each test has power >= 0.90 (an inconclusive zone may remain)"),
                    (F(19, 20), "each test has power >= 0.95")):
        oks = {n: both_ok(n, pw) for n in range(2, 701)}
        nf = min(n for n in oks if oks[n])
        fails = [n for n in oks if n > nf and not oks[n]]
        ns = max(fails) + 1 if fails else nf
        for n in (nf, ns):
            c, d = B.min_cutoff(n, P0, ALPHA), B.max_lower_cutoff(n, P1, ALPHA)
            assert B.sf(n, c, P1) >= pw and B.cdf(n, d, P0) >= pw
        print(f"   {tag}: smallest n = {nf}; always from n = {ns}; failures between: {fails}")
    # (ii) no inconclusive zone: one cutoff with size <= .05 and type II <= .05
    def nozone(n):
        c = A.min_cutoff(n, P0, ALPHA)
        return A.cdf(n, c - 1, P1) <= ALPHA
    oks = {n: nozone(n) for n in range(2, 701)}
    nf = min(n for n in oks if oks[n])
    fails = [n for n in oks if n > nf and not oks[n]]
    ns = max(fails) + 1
    print(f"   one cutoff, every outcome rejects one of the two rates at 0.05 (no inconclusive zone): smallest n = {nf}; always from n = {ns};")
    print(f"      failures between: {fails}   [Hoeffding bound {scanlib.hoeffding_bound(0.05, 0.05, 0.1):.1f} < 700]")
    assert (nf, ns) == (R.K_N, R.K_NS)

    # ------------------------------------------------------------------ 4. likelihood-based planning
    print("\n--- Likelihood-based planning (no priors): probability that the data give strong evidence, by direction")
    print("    'strong for 1/5' = LR >= k; 'strong for chance' = LR <= 1/k; otherwise weak.  P(misleading) <= 1/k always.")
    for k in (8, 32):
        print(f"    k = {k}")
        print(f"    {'n':>5s} | true rate 1/5: {'strong right':>12s} {'weak':>8s} {'misleading':>11s} | true rate 1/10: {'strong right':>12s} {'weak':>8s} {'misleading':>11s}")

        def zones(n):
            # smallest x with LR >= k ; largest x with LR <= 1/k   (exact integer comparisons)
            hi = next(x for x in range(n + 2) if x > n or 2 ** x * 8 ** (n - x) >= k * 9 ** (n - x))
            lo_list = [x for x in range(n + 1) if k * 2 ** x * 8 ** (n - x) <= 9 ** (n - x)]
            lo = max(lo_list) if lo_list else -1
            out = []
            for p in (P1, P0):
                s_hi, s_lo = A.sf(n, hi, p), A.cdf(n, lo, p)
                assert s_hi == B.sf(n, hi, p) and s_lo == B.cdf(n, lo, p)
                out.append((s_hi, s_lo))
            return hi, lo, out

        for n in (109, 121, R.K_N, R.K_NS, 220, 294):
            hi, lo, out = zones(n)
            (a_hi, a_lo), (c_hi, c_lo) = out
            assert c_hi <= F(1, k) and a_lo <= F(1, k)
            print(f"    {n:5d} |               {f(a_hi):>12s} {f(1 - a_hi - a_lo):>8s} {f(a_lo):>11s} |"
                  f"                 {f(c_lo):>12s} {f(1 - c_hi - c_lo):>8s} {f(c_hi):>11s}    (LR >= {k} from x = {hi}; LR <= 1/{k} up to x = {lo})")
        oks = {}
        for n in range(2, 501):
            hi, lo, out = zones(n)
            oks[n] = out[0][0] >= POWER and out[1][1] >= POWER
        nf = min(n for n in oks if oks[n])
        fails = [n for n in oks if n > nf and not oks[n]]
        ns = max(fails) + 1 if fails else nf
        print(f"    smallest n with P(strong evidence in the right direction) >= 0.90 under BOTH rates: {nf};"
              f" always from n = {ns} (scan to 500); failures between: {fails}")


if __name__ == "__main__":
    main()
