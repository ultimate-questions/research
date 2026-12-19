#!/usr/bin/env python3
"""Task 6. Numbers behind the transfer assumptions that are not covered elsewhere:
analysis flexibility, a two-sided claim made after the fact, mis-recorded
outcomes, and a realised sample that differs from the plan.

Exact rationals; lib_a == lib_b for single-site numbers, evaluator A ==
evaluator B (rules.prob) for two-site numbers.
"""
import sys
from fractions import Fraction as F

import lib_a as A
import lib_b as B
import rules as R
from rules import P0, P1, ALPHA

sys.setrecursionlimit(10000)


def f(x, d=4):
    return f"{float(x):.{d}f}"


def sfx(n, c, p):
    a, b = A.sf(n, c, p), B.sf(n, c, p)
    assert a == b
    return a


def main():
    print("=" * 110)
    print("TASK 6  NUMBERS BEHIND THE TRANSFER ASSUMPTIONS")
    print("=" * 110)
    n, c = R.K_NS, R.K_CS

    # ------------------------------------------------------------------ (a) analysis flexibility
    print(f"\n(a) Analysis flexibility with the recommended data ({n} per site): probability that AT LEAST ONE of several")
    print("    'reasonable' rules can be reported as a success when both sites are at chance (exact)")
    C = A.min_cutoff(2 * n, P0, ALPHA)
    assert C == B.min_cutoff(2 * n, P0, ALPHA)
    kap = R.fisher_kappa()
    r_and = R.region_and(n, n, c, c)
    r_or = R.region_or(n, n, c, c)
    r_pool = R.region_pooled(n, n, C)
    r_fis = R.region_fisher(n, n, kap)

    def union(*regs):
        return [[any(r[i][j] for r in regs) for j in range(n + 1)] for i in range(n + 1)]

    rows = [
        ("pre-registered rule only: both sites pass", r_and),
        ("pooled total >= %d only" % C, r_pool),
        ("Fisher combination only", r_fis),
        ("either site passes", r_or),
        ("either site passes OR pooled passes", union(r_or, r_pool)),
        ("either site passes OR pooled passes OR Fisher passes", union(r_or, r_pool, r_fis)),
    ]
    print(f"    {'what gets reported':56s} {'both chance':>12s} {'both 1/5':>10s} {'(1/10, 1/5)':>12s}")
    for label, reg in rows:
        print(f"    {label:56s} {f(R.prob(n, n, P0, P0, reg), 5):>12s} {f(R.prob(n, n, P1, P1, reg)):>10s} {f(R.prob(n, n, P0, P1, reg)):>12s}")

    # ------------------------------------------------------------------ (b) two-sided after the fact
    print("\n(b) Counting a significant DEFICIT of hits as a success after the fact (single site, chance)")
    for nn, cc in ((109, 17), (n, c)):
        d0 = A.max_lower_cutoff(nn, P0, ALPHA)
        assert d0 == B.max_lower_cutoff(nn, P0, ALPHA)
        up, lo = sfx(nn, cc, P0), A.cdf(nn, d0, P0)
        assert lo == B.cdf(nn, d0, P0)
        print(f"    n={nn}: upper tail X >= {cc}: {f(up)};  lower tail X <= {d0}: {f(lo)};  either: {f(up + lo)}")

    # ------------------------------------------------------------------ (c) mis-recorded outcomes
    print("\n(c) A fraction e of true misses recorded as hits (no effect): hit rate 0.1 + 0.9 e")
    print(f"    {'e':>7s} {'hit rate':>9s} {'P(pass) 109/17':>15s} {'P(pass) 147/22':>15s} {'both sites pass (147/22)':>25s}")
    for e in (F(0), F(1, 200), F(1, 100), F(1, 50), F(1, 20), F(1, 9)):
        h = P0 + (1 - P0) * e
        a, b = sfx(109, 17, h), sfx(n, c, h)
        print(f"    {float(e):7.4f} {float(h):9.4f} {f(a):>15s} {f(b):>15s} {f(b * b):>25s}")

    print("\n(c2) A second guess is allowed (a hit if either of two distinct choices is the target), no effect:")
    h2 = F(2, 10)
    print(f"    hit rate 2/10 = {float(h2):.2f}; P(pass) 109/17 = {f(sfx(109, 17, h2))}, 147/22 = {f(sfx(n, c, h2))}, both sites (147/22) = {f(sfx(n, c, h2) ** 2)}")

    # ------------------------------------------------------------------ (d) realised n differs from the plan
    print("\n(d) Realised number of eligible trials differs from the plan of 147 (per site)")
    print("    Policy 1: re-derive the exact cutoff for the realised n (valid if n does not depend on outcomes).")
    print("    Policy 2: keep the cutoff 22 whatever n turns out to be.")
    print(f"    {'n':>5s} | policy 1: {'c':>3s} {'size':>8s} {'power':>8s} {'joint power':>12s} | policy 2 (c=22): {'size':>8s} {'power':>8s} {'joint power':>12s}")
    for nn in range(138, 158):
        c1 = A.min_cutoff(nn, P0, ALPHA)
        s1, p1 = sfx(nn, c1, P0), sfx(nn, c1, P1)
        s2, p2 = sfx(nn, 22, P0), sfx(nn, 22, P1)
        flag = "" if (s2 <= ALPHA) else "  size > 0.05"
        print(f"    {nn:5d} |           {c1:3d} {f(s1):>8s} {f(p1):>8s} {f(p1 * p1):>12s} |                  {f(s2):>8s} {f(p2):>8s} {f(p2 * p2):>12s}{flag}")

    # ------------------------------------------------------------------ (e) unequal sample sizes at the two sites
    print("\n(e) Unequal site sizes under the recommended rule (each site uses its own exact cutoff), exact joint power")
    for n1, n2 in ((147, 147), (135, 147), (135, 160), (147, 200), (121, 180), (109, 250)):
        c1, c2 = A.min_cutoff(n1, P0, ALPHA), A.min_cutoff(n2, P0, ALPHA)
        p = sfx(n1, c1, P1) * sfx(n2, c2, P1)
        s = sfx(n1, c1, P0) * sfx(n2, c2, P0)
        assert p == R.prob(n1, n2, P1, P1, R.region_and(n1, n2, c1, c2))
        print(f"    n = ({n1}, {n2}), cutoffs ({c1}, {c2}): joint power {f(p)}, joint size at chance {f(s, 5)},"
              f" larger per-site size {f(max(sfx(n1, c1, P0), sfx(n2, c2, P0)))}")


if __name__ == "__main__":
    main()
