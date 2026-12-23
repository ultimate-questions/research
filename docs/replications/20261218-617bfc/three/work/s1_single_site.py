#!/usr/bin/env python3
"""Task 1. Single site: smallest fixed n and cutoff, exact, plus the saw-tooth.

Test: reject "hit rate = 1/10" when hits X >= c.
Requirement: P(X >= c | 1/10) <= 1/20 and P(X >= c | 1/5) >= 9/10.

Method A = integer binomial coefficients (lib_a).
Method B = trial-by-trial convolution, no binomial coefficients (lib_b).
Method C = floating point regularised incomplete beta (scipy) as a third look.
"""
import math
import sys
from fractions import Fraction as F

import mpmath as mp
from scipy import stats

import lib_a as A
import lib_b as B

P0, P1 = F(1, 10), F(1, 5)
ALPHA, POWER = F(1, 20), F(9, 10)
NMAX = 700


def f(x, d=6):
    return f"{float(x):.{d}f}"


def hoeffding_bound(alpha, beta, delta):
    """n at and above which Hoeffding's inequality alone guarantees that the
    exact test with size <= alpha has type II error <= beta."""
    return ((math.sqrt(math.log(1 / alpha) / 2) + math.sqrt(math.log(1 / beta) / 2)) / delta) ** 2


def main():
    print("=" * 78)
    print("TASK 1  SINGLE SITE, chance 1/10 vs alternative 1/5, size <= 0.05, power >= 0.90")
    print("=" * 78)

    rows = {}
    for n in range(1, NMAX + 1):
        cA = A.min_cutoff(n, P0, ALPHA)
        cB = B.min_cutoff(n, P0, ALPHA)
        assert cA == cB, (n, cA, cB)
        sA, sB = A.sf(n, cA, P0), B.sf(n, cB, P0)
        pA, pB = A.sf(n, cA, P1), B.sf(n, cB, P1)
        assert sA == sB and pA == pB, n
        # method C (float)
        sC = stats.binom.sf(cA - 1, n, 0.1)
        pC = stats.binom.sf(cA - 1, n, 0.2)
        assert abs(sC - float(sA)) < 1e-9 and abs(pC - float(pA)) < 1e-9, n
        # the cutoff one lower must violate the size (so cA really is the best cutoff)
        assert A.sf(n, cA - 1, P0) > ALPHA
        rows[n] = (cA, sA, pA)

    ok = {n: rows[n][2] >= POWER for n in rows}
    n_first = min(n for n in ok if ok[n])
    fails = [n for n in ok if n > n_first and not ok[n]]
    n_stable = max(fails) + 1
    hb = hoeffding_bound(0.05, 0.10, 0.1)
    print(f"Exact scan n = 1..{NMAX}; methods A and B agree exactly at every n; method C agrees to 1e-9.")
    print(f"Hoeffding bound: requirement is guaranteed for every n >= {hb:.1f}; scan covers up to {NMAX}.")
    assert NMAX >= hb
    c, s, p = rows[n_first]
    print()
    print(f"SMALLEST n MEETING THE REQUIREMENT:      n = {n_first}, reject when X >= {c}")
    print(f"   exact size  = {f(s, 8)}   exact power = {f(p, 8)}")
    c, s, p = rows[n_stable]
    print(f"SMALLEST n FROM WHICH IT IS ALWAYS MET:  n = {n_stable}, reject when X >= {c}")
    print(f"   exact size  = {f(s, 8)}   exact power = {f(p, 8)}")
    print(f"Sample sizes above {n_first} that FAIL the requirement: {fails}")
    print()
    print("Behaviour around the two answers (best cutoff at each n = smallest c with size <= 0.05):")
    print("   n   c   c/n      size       power     meets?")
    for n in range(n_first - 14, n_stable + 10):
        c, s, p = rows[n]
        print(f" {n:4d} {c:3d}  {c/n:.4f}  {f(s)}  {f(p)}   {'YES' if ok[n] else 'no'}")
    print()
    print("Local minima of power (the n just after the cutoff steps up) from n = 80 to 160:")
    for n in range(80, 161):
        if rows[n][0] != rows[n - 1][0]:
            c, s, p = rows[n]
            print(f"   n={n:4d}  cutoff steps to {c:3d}  size={f(s)}  power={f(p)}  {'meets' if ok[n] else 'FAILS'}")

    # exact rational headline, printed in full once
    c, s, p = rows[n_first]
    print()
    print(f"Exact rational size at n={n_first}, c={c}:  numerator/10^{n_first}, numerator =")
    print("  ", s.numerator * (10 ** n_first // s.denominator))
    print(f"Exact rational power at n={n_first}, c={c}: numerator/5^{n_first}, numerator =")
    print("  ", p.numerator * (5 ** n_first // p.denominator))

    # ------------------------------------------------------------------ normal approximations
    print()
    print("-" * 78)
    print("Normal approximations versus the exact answer")
    print("-" * 78)
    za = stats.norm.ppf(0.95)
    zb = stats.norm.ppf(0.90)
    za2 = float(mp.sqrt(2) * mp.erfinv(2 * mp.mpf('0.95') - 1))
    zb2 = float(mp.sqrt(2) * mp.erfinv(2 * mp.mpf('0.90') - 1))
    assert abs(za - za2) < 1e-12 and abs(zb - zb2) < 1e-12
    s0, s1, dlt = math.sqrt(0.1 * 0.9), math.sqrt(0.2 * 0.8), 0.1
    n_norm = ((za * s0 + zb * s1) / dlt) ** 2
    n_pool = ((za + zb) * s0 / dlt) ** 2            # null variance at both
    n_cc = n_norm / 4 * (1 + math.sqrt(1 + 2 / (n_norm * dlt))) ** 2   # Fleiss-type continuity correction
    n_arc = ((za + zb) / (2 * (math.asin(math.sqrt(0.2)) - math.asin(math.sqrt(0.1))))) ** 2
    print(f"z(0.95) = {za:.6f}, z(0.90) = {zb:.6f}  (scipy and mpmath agree)")
    approx = [
        ("normal, separate variances", n_norm),
        ("normal, null variance only", n_pool),
        ("normal + continuity correction", n_cc),
        ("arcsine transformation", n_arc),
    ]
    print(f"{'approximation':34s} {'n (raw)':>9s} {'n':>5s}  exact cutoff  exact size  exact power  meets?  shortfall vs {n_first} / vs {n_stable}")
    for name, nr in approx:
        n = math.ceil(nr)
        c, s, p = rows[n]
        print(f"{name:34s} {nr:9.2f} {n:5d}  {c:12d}  {f(s)}    {f(p)}     {'YES' if ok[n] else 'no':3s}    {n_first - n:+d} / {n_stable - n:+d}")
    # what the normal approximation would use as cutoff at its own n
    n = math.ceil(n_norm)
    c_norm = math.ceil(n * 0.1 + za * math.sqrt(n * 0.09))
    c_norm_cc = math.ceil(n * 0.1 + 0.5 + za * math.sqrt(n * 0.09))
    for label, cc in (("normal cutoff", c_norm), ("normal cutoff with continuity correction", c_norm_cc)):
        sA, sB = A.sf(n, cc, P0), B.sf(n, cc, P0)
        pA, pB = A.sf(n, cc, P1), B.sf(n, cc, P1)
        assert sA == sB and pA == pB
        print(f"  at n={n}: {label}: reject at X >= {cc}: exact size {f(sA)}, exact power {f(pA)}")
    # normal-approximation power claimed at the exact answers
    for n in (math.ceil(n_norm), n_first, n_stable):
        c = rows[n][0]
        pw = 1 - stats.norm.cdf((n * 0.1 + za * math.sqrt(n * 0.09) - n * 0.2) / math.sqrt(n * 0.16))
        print(f"  normal-approx power at n={n}: {pw:.4f}   exact power at exact cutoff {c}: {f(rows[n][2])}")

    # ------------------------------------------------------------------ randomised test (modelling choice)
    print()
    print("-" * 78)
    print("Modelling choice: a randomised boundary would make size exactly 0.05")
    print("-" * 78)

    def rand_power(n):
        c = rows[n][0]          # reject for X >= c, randomise at X = c-1
        s_hi = A.sf(n, c, P0)
        w0 = A.pmf(n, P0)[c - 1]
        g = (ALPHA - s_hi) / w0
        assert 0 <= g < 1
        return A.sf(n, c, P1) + g * A.pmf(n, P1)[c - 1], g

    n_rand = None
    prev = F(0)
    mono = True
    for n in range(2, 200):
        pw, g = rand_power(n)
        if pw < prev:
            mono = False
        prev = pw
        if n_rand is None and pw >= POWER:
            n_rand = n
            g_at = g
            pw_at = pw
    print(f"UMP randomised test (size exactly 0.05): smallest n with power >= 0.90 is n = {n_rand}")
    print(f"   randomise at X = {rows[n_rand][0]-1} with probability {f(g_at)}; power = {f(pw_at)}; power monotone in n over 2..199: {mono}")
    print("   (Not recommended for a confirmatory claim; shown because it explains the saw-tooth:")
    print("    the non-randomised test wastes between 0 and all of the unused size.)")
    print(f"   Unused size at n={n_first}: {f(ALPHA - rows[n_first][1])}; at n={n_stable}: {f(ALPHA - rows[n_stable][1])}")
    return n_first, n_stable


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
