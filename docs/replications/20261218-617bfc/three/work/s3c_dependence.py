#!/usr/bin/env python3
"""Task 3 (third part). Trials that are not independent.

Model: trials fall into clusters of size m (a session, an experimenter, a day,
or a group that shares one target).  Within a cluster the hit indicators are
exchangeable with intraclass correlation rho: the cluster's hit probability is
drawn from a Beta distribution with the stated mean, so the cluster count is
beta-binomial; clusters are independent; the site total is their convolution.

Method A: exact rationals. Beta-binomial pmf from rising factorials,
          C(m,k) (a)_k (b)_(m-k) / (a+b)_m, convolved with Fractions.
Method B: floating point, scipy.stats.betabinom + numpy convolution.
Method C: seeded Monte Carlo for one configuration.
"""
import sys
from fractions import Fraction as F
from math import comb

import numpy as np
from scipy import stats

import lib_a as A
import lib_b as B
import rules as R

sys.setrecursionlimit(10000)


def f(x, d=4):
    return f"{float(x):.{d}f}"


def rising(x, k):
    out = F(1)
    for i in range(k):
        out *= x + i
    return out


def bb_pmf_exact(m, mu, rho):
    """exact beta-binomial pmf for cluster size m, mean mu, intraclass correlation rho."""
    mu, rho = F(mu), F(rho)
    if rho == 0 or m == 1:
        return A.pmf(m, mu)
    if rho == 1:
        return [1 - mu] + [F(0)] * (m - 1) + [mu]
    a = mu * (1 - rho) / rho
    b = (1 - mu) * (1 - rho) / rho
    den = rising(a + b, m)
    return [comb(m, k) * rising(a, k) * rising(b, m - k) / den for k in range(m + 1)]


def convolve_exact(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                out[i + j] += x * y
    return out


def site_dist_exact(n, m, mu, rho):
    full, rem = divmod(n, m)
    base = bb_pmf_exact(m, mu, rho)
    dist = [F(1)]
    # repeated squaring would be faster; n/m is small enough for a plain loop
    for _ in range(full):
        dist = convolve_exact(dist, base)
    if rem:
        dist = convolve_exact(dist, bb_pmf_exact(rem, mu, rho))
    assert sum(dist) == 1 and len(dist) == n + 1
    return dist


def site_dist_float(n, m, mu, rho):
    def bb(mm):
        if rho == 0 or mm == 1:
            return stats.binom.pmf(np.arange(mm + 1), mm, mu)
        if rho == 1:
            v = np.zeros(mm + 1)
            v[0], v[mm] = 1 - mu, mu
            return v
        a = mu * (1 - rho) / rho
        b = (1 - mu) * (1 - rho) / rho
        return stats.betabinom.pmf(np.arange(mm + 1), mm, a, b)
    full, rem = divmod(n, m)
    d = np.array([1.0])
    for _ in range(full):
        d = np.convolve(d, bb(m))
    if rem:
        d = np.convolve(d, bb(rem))
    return d


def pass_prob(n, c, m, mu, rho):
    ex = sum(site_dist_exact(n, m, mu, rho)[c:])
    fl = float(site_dist_float(n, m, float(mu), float(rho))[c:].sum())
    assert abs(float(ex) - fl) < 1e-9, (n, c, m, mu, rho, float(ex), fl)
    return ex


def main():
    print("=" * 110)
    print("TASK 3c  TRIALS THAT ARE NOT INDEPENDENT")
    print("=" * 110)
    print("\n0. What cannot go wrong.  If each participant's target is drawn uniformly and independently of everything")
    print("   else, then under 'no effect' the hit indicators are independent Bernoulli(1/10) whatever the responses do")
    print("   (shown by brute force in s3b_chance_rate.py).  The size 0.05 therefore survives correlated responses,")
    print("   shared preferences, participants who talk to each other, and unequal ability.  Likewise independent")
    print("   participants with DIFFERENT individual hit probabilities still give an exactly binomial count:")
    for rho in (F(1, 20), F(1, 2)):
        assert bb_pmf_exact(1, F(1, 5), rho) == [F(4, 5), F(1, 5)]
    assert site_dist_exact(12, 1, F(1, 5), F(3, 10)) == A.pmf(12, F(1, 5)) == B.dist(12, F(1, 5))
    print("   (cluster size 1 with any rho reproduces Binomial(n, mean) exactly: asserted.)")
    print("   Dependence matters only (i) for SIZE when randomisation is broken, e.g. several participants share one")
    print("   target and respond alike, and (ii) for POWER when a real effect varies by session / experimenter / day.")

    import math
    print("\n   Scale of rho: the cluster-level hit rate has standard deviation sqrt(rho * mean * (1 - mean)).")
    for mu in (0.1, 0.2):
        print(f"     mean {mu:.1f}: " + ", ".join(f"rho={r:.2f} -> s.d. {math.sqrt(r * mu * (1 - mu)):.3f}" for r in (0.01, 0.02, 0.05, 0.10, 0.20)))

    rhos = [F(0), F(1, 100), F(1, 50), F(1, 20), F(1, 10), F(1, 5), F(1)]
    for n, c in ((109, 17), (R.K_NS, R.K_CS)):
        for mu, what in ((F(1, 10), "SIZE with broken randomisation (mean hit rate 1/10, hits correlated within clusters)"),
                         (F(1, 5), "POWER with a clustered real effect (mean hit rate 1/5)")):
            print(f"\n   Design {n}/{c}: {what}")
            print("     cluster size m   " + "  ".join(f"rho={float(r):.2f}" for r in rhos) + "    design effect 1+(m-1)rho at rho=0.05")
            for m in (2, 5, 10, n):
                vals = [pass_prob(n, c, m, mu, r) for r in rhos]
                if rhos[0] == 0:
                    assert vals[0] == A.sf(n, c, mu)
                label = f"{m}" if m != n else f"{m} (whole site)"
                print(f"     {label:16s} " + "  ".join(f(v).rjust(8) for v in vals) + f"    {1 + (m - 1) * 0.05:.2f}")

    # Monte Carlo check of one cell
    rng = np.random.default_rng(20240607)
    n, c, m, mu, rho = 109, 17, 5, 0.2, 0.05
    a, b = mu * (1 - rho) / rho, (1 - mu) * (1 - rho) / rho
    reps = 400000
    tot = np.zeros(reps, dtype=np.int64)
    for size in [5] * 21 + [4]:
        tot += rng.binomial(size, rng.beta(a, b, reps))
    mc = (tot >= c).mean()
    ex = float(pass_prob(n, c, m, F(1, 5), F(1, 20)))
    print(f"\n   Monte Carlo check (109/17, m=5, rho=0.05, mean 1/5, {reps} replicates): {mc:.4f} vs exact {ex:.4f}"
          f"  (difference {abs(mc-ex):.4f}, MC s.e. {np.sqrt(ex*(1-ex)/reps):.4f})")
    assert abs(mc - ex) < 5 * np.sqrt(ex * (1 - ex) / reps)

    print("\n   Two-site 'both pass' rule with the same clustering at both sites (product of the per-site values):")
    for n, c in ((R.K_NS, R.K_CS),):
        for m, rho in ((5, F(1, 20)), (10, F(1, 20)), (10, F(1, 10))):
            s = pass_prob(n, c, m, F(1, 10), rho)
            p = pass_prob(n, c, m, F(1, 5), rho)
            print(f"     {n}/{c}, m={m}, rho={float(rho):.2f}: per-site size {f(s)}, per-site power {f(p)}; joint size {f(s*s, 5)}, joint power {f(p*p)}")

    print("\n   Sample size that restores per-site power 0.95 under a clustered real effect (cutoff still the valid")
    print("   binomial cutoff at size <= 0.05; n restricted to multiples of m; float scan, exact check of the result):")
    for m, rho in ((5, F(1, 20)), (10, F(1, 20)), (5, F(1, 10)), (10, F(1, 10))):
        found = None
        n = (R.K_N // m) * m
        while n <= 800:
            c = A.min_cutoff(n, F(1, 10), F(1, 20))
            pw = site_dist_float(n, m, 0.2, float(rho))[c:].sum()
            if pw >= 0.95 + 1e-9:
                # must stay above for the next 60 n (multiples of m) to count as stable
                stable = True
                for n2 in range(n + m, n + 60 * m + 1, m):
                    c2 = A.min_cutoff(n2, F(1, 10), F(1, 20))
                    if site_dist_float(n2, m, 0.2, float(rho))[c2:].sum() < 0.95:
                        stable = False
                        break
                if stable:
                    found = (n, c)
                    break
            n += m
        n, c = found
        ex = pass_prob(n, c, m, F(1, 5), rho)
        assert ex >= F(19, 20)
        print(f"     m={m:2d}, rho={float(rho):.2f}: n = {n} (c = {c}), exact power {f(ex)};  design effect {1 + (m - 1) * float(rho):.2f} x 147 = {147 * (1 + (m - 1) * float(rho)):.0f}")


if __name__ == "__main__":
    main()
