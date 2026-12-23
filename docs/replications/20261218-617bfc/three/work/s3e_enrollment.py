#!/usr/bin/env python3
"""Task 3 (fifth part). Only a fraction f of enrolled participants yields an eligible trial.

Enrollment E needed so that the number of eligible trials reaches the required n.

Method A: exact binomial lower tail from integer binomial coefficients
          P(Bin(E, f) >= n) = 1 - sum_{k<n} C(E,k) f^k (1-f)^(E-k).
Method B: exact negative-binomial waiting-time identity, written separately:
          P(Bin(E, f) >= n) = sum_{e=n}^{E} C(e-1, n-1) f^n (1-f)^(e-n).
Float (scipy) is used only to locate E; both exact methods then confirm E and E-1.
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
from rules import P0, P1, ALPHA

sys.setrecursionlimit(10000)


def reach_A(E, n, fr):
    a, b = fr.numerator, fr.denominator
    low = sum(comb(E, k) * a ** k * (b - a) ** (E - k) for k in range(0, min(n, E + 1)))
    return 1 - F(low, b ** E)


def reach_B(E, n, fr):
    if E < n:
        return F(0)
    a, b = fr.numerator, fr.denominator
    # sum_{e=n}^{E} C(e-1,n-1) a^n (b-a)^(e-n) / b^e  -> common denominator b^E
    tot = 0
    term_c = 1            # C(e-1, n-1) at e = n
    for e in range(n, E + 1):
        tot += term_c * (b - a) ** (e - n) * b ** (E - e)
        term_c = term_c * e // (e - n + 1)      # C(e, n-1) from C(e-1, n-1)
    return F(tot * a ** n, b ** E)


def min_enrol(n, fr, gamma):
    if fr == 1:
        return n
    E = int(stats.nbinom.ppf(float(gamma), n, float(fr))) + n     # float locator
    while reach_A(E, n, fr) >= gamma:
        E -= 1
    while reach_A(E, n, fr) < gamma:
        E += 1
    a1, b1 = reach_A(E, n, fr), reach_B(E, n, fr)
    a0, b0 = reach_A(E - 1, n, fr), reach_B(E - 1, n, fr)
    assert a1 == b1 and a0 == b0 and a1 >= gamma > a0
    return E


def approx_enrol(n, f, z):
    """normal approximation: solve E f - z sqrt(E f (1-f)) = n."""
    root = (z * math.sqrt(1 - f) + math.sqrt(z * z * (1 - f) + 4 * n)) / 2
    return root * root / f


def main():
    print("=" * 110)
    print("TASK 3e  ENROLLMENT WHEN ONLY A FRACTION f OF ENROLLED PARTICIPANTS YIELDS AN ELIGIBLE TRIAL")
    print("=" * 110)
    print("\nRule A (recommended): enrol until exactly n eligible trials have been obtained, then stop.")
    print("   Enrollment is then random (negative binomial): mean n/f, s.d. sqrt(n(1-f))/f.")
    print("Rule B: fix enrollment E in advance and want P(at least n eligible) >= assurance.")
    print("   The smallest such E is also the assurance-quantile of the enrollment needed under Rule A.")
    fs = [F(1), F(4, 5), F(1, 2), F(3, 10), F(1, 5), F(1, 10), F(1, 20), F(1, 50)]
    designs = [(109, "single site, smallest n"), (121, "single site, stable n"), (R.K_N, "per site, two-site rule, smallest n"),
               (R.K_NS, "per site, two-site rule, stable n")]
    worst = 0.0
    for n, label in designs:
        print(f"\n   n = {n} eligible trials ({label})")
        print(f"   {'f':>6s} {'mean n/f':>10s} {'s.d.':>8s} {'E for 50%':>10s} {'E for 90%':>10s} {'E for 95%':>10s} {'E for 99%':>10s}   normal approx for 90% / 95%")
        for fr in fs:
            mean = n / float(fr)
            sd = math.sqrt(n * (1 - float(fr))) / float(fr)
            Es = [min_enrol(n, fr, g) for g in (F(1, 2), F(9, 10), F(19, 20), F(99, 100))]
            ap = [approx_enrol(n, float(fr), z) for z in (stats.norm.ppf(0.9), stats.norm.ppf(0.95))]
            worst = max(worst, abs(ap[0] / Es[1] - 1), abs(ap[1] / Es[2] - 1))
            print(f"   {float(fr):6.2f} {mean:10.1f} {sd:8.1f} " + " ".join(f"{e:10d}" for e in Es) + f"   {ap[0]:8.1f} / {ap[1]:8.1f}")
    print("\n   Closed form (normal approximation): E = [ ( z*sqrt(1-f) + sqrt(z^2 (1-f) + 4n) ) / 2 ]^2 / f,  z = 1.2816 (90%), 1.6449 (95%).")
    print(f"   Largest relative error of the closed form against the exact E over all cells above: {100 * worst:.2f}%.")
    print("   For two sites double every figure (each site needs its own n).")

    # ------------------------------------------------------------------ fixed enrollment, random number of eligible trials
    print("\nRule C: fix enrollment at E = n/f and analyse however many eligible trials N turn up, using the exact")
    print("   cutoff for the realised N (size <= 0.05 for every N, so overall size <= 0.05).  Power is then an average")
    print("   over N of the saw-tooth.  Exact (trial-by-trial integer convolution) with a float cross-check.")
    print(f"   {'target n':>8s} {'f':>6s} {'E':>6s} {'size':>9s} {'power':>9s} {'P(N < n)':>10s}")
    for n in (109, R.K_NS):
        for fr in (F(1, 2), F(1, 5), F(1, 10)):
            E = int(n / fr)
            # exact: iterate N = 0..E keeping the two hit-count vectors
            wN, dN = A.weights(E, fr)                 # distribution of N
            v0, v1 = [1], [1]
            size = F(0)
            power = F(0)
            for N in range(0, E + 1):
                if N > 0:
                    n0 = [0] * (N + 1)
                    n1 = [0] * (N + 1)
                    for k in range(N):
                        n0[k] += v0[k] * 9
                        n0[k + 1] += v0[k]
                        n1[k] += v1[k] * 4
                        n1[k + 1] += v1[k]
                    v0, v1 = n0, n1
                # smallest cutoff with size <= 1/20 at this N
                d0 = 10 ** N
                acc = 0
                c = N + 1
                while c > 0 and (acc + v0[c - 1]) * 20 <= d0:
                    acc += v0[c - 1]
                    c -= 1
                pN = F(wN[N], dN)
                size += pN * F(acc, d0)
                power += pN * F(sum(v1[c:]), 5 ** N)
            # float cross-check
            Ns = np.arange(0, E + 1)
            pNf = stats.binom.pmf(Ns, E, float(fr))
            sz_f = pw_f = 0.0
            for N in Ns:
                if pNf[N] < 1e-18:
                    continue
                ks = np.arange(0, N + 2)
                c = int(np.nonzero(stats.binom.sf(ks - 1, N, 0.1) <= 0.05)[0][0])
                sz_f += pNf[N] * stats.binom.sf(c - 1, N, 0.1)
                pw_f += pNf[N] * stats.binom.sf(c - 1, N, 0.2)
            assert abs(float(size) - sz_f) < 1e-9 and abs(float(power) - pw_f) < 1e-9
            short = 1 - reach_A(E, n, fr)
            print(f"   {n:8d} {float(fr):6.2f} {E:6d} {float(size):9.5f} {float(power):9.5f} {float(short):10.4f}")

    # ------------------------------------------------------------------ eligibility decided after the outcome is known
    print("\nEligibility decided with knowledge of the outcome (selection): if a fraction g of MISSES is dropped as")
    print("   'not eligible' after the fact while hits are kept, the no-effect hit rate becomes 0.1 / (0.1 + 0.9 (1-g)).")
    print(f"   {'g':>6s} {'no-effect hit rate':>20s} {'P(pass) 109/17':>16s} {'P(pass) 147/22':>16s}")
    for g in (F(0), F(1, 20), F(1, 10), F(1, 5), F(1, 3), F(1, 2), F(5, 9)):
        h = P0 / (P0 + (1 - P0) * (1 - g))
        a1, b1 = A.sf(109, 17, h), B.sf(109, 17, h)
        a2, b2 = A.sf(R.K_NS, R.K_CS, h), B.sf(R.K_NS, R.K_CS, h)
        assert a1 == b1 and a2 == b2
        print(f"   {float(g):6.3f} {float(h):20.4f} {float(a1):16.4f} {float(a2):16.4f}")
    assert P0 / (P0 + (1 - P0) * (1 - F(5, 9))) == F(1, 5)
    print("   g = 5/9 reproduces the alternative 1/5 exactly.")


if __name__ == "__main__":
    main()
