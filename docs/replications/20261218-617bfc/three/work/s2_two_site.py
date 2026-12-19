#!/usr/bin/env python3
"""Task 2. Every formal reading of "replicated at two independent sites".

All probabilities are exact rationals.  Each headline number is produced
(a) from closed forms built on lib_a (binomial coefficients) and
(b) by rules.prob, which itself insists that evaluator A (row weights x tail)
    and evaluator B (brute-force grid sum on trial-by-trial convolutions)
    agree exactly.
"""
import math
import sys
from fractions import Fraction as F

import mpmath as mp
from scipy import stats

import lib_a as A
import lib_b as B
import rules as R
from rules import P0, P1, ALPHA, POWER

sys.setrecursionlimit(10000)
NMAX = 700


def f(x, d=6):
    return f"{float(x):.{d}f}"


def hoeffding_bound(alpha, beta, delta=0.1):
    return ((math.sqrt(math.log(1 / alpha) / 2) + math.sqrt(math.log(1 / beta) / 2)) / delta) ** 2


def scan(design_fn, nmax, nmin=2):
    """design_fn(n) -> (ok, info).  Returns n_first, n_stable (within scan), fails, table."""
    tab = {}
    for n in range(nmin, nmax + 1):
        tab[n] = design_fn(n)
    oks = [n for n in tab if tab[n][0]]
    n_first = min(oks)
    fails = [n for n in tab if n > n_first and not tab[n][0]]
    n_stable = (max(fails) + 1) if fails else n_first
    return n_first, n_stable, fails, tab


def cutoff_for(n, level):
    """smallest c with P(X>=c|p0) <= level; lib_a and lib_b must agree."""
    cA, cB = A.min_cutoff(n, P0, level), B.min_cutoff(n, P0, level)
    assert cA == cB
    return cA


def cutoff_sq(n, level):
    """smallest c with P(X>=c|p0)^2 <= level (per-site level sqrt(level), compared exactly)."""
    c = n + 1
    while c > 0 and A.sf(n, c - 1, P0) ** 2 <= level:
        c -= 1
    assert B.sf(n, c, P0) ** 2 <= level and (c == 0 or B.sf(n, c - 1, P0) ** 2 > level)
    return c


def cutoff_or(n, level):
    """smallest c with 1-(1-P(X>=c|p0))^2 <= level."""
    c = n + 1
    while c > 0 and 1 - (1 - A.sf(n, c - 1, P0)) ** 2 <= level:
        c -= 1
    assert 1 - (1 - B.sf(n, c, P0)) ** 2 <= level
    return c


SUMMARY = []   # rows for the summary table


def check(names, values):
    """Assert that the search reproduces the constants stored in rules.py."""
    for nm, v in zip(names, values):
        stored = getattr(R, nm)
        if stored is None:
            print(f"   [constant {nm} not yet stored; search gives {v!r}]")
        else:
            assert stored == v, (nm, stored, v)


def add(code, reading, n1, n2, cut, size, power, note=""):
    SUMMARY.append((code, reading, n1, n2, cut, size, power, note))


def verify(n1, n2, region, size, power, label):
    s = R.prob(n1, n2, P0, P0, region)
    p = R.prob(n1, n2, P1, P1, region)
    assert s == size, (label, float(s), float(size))
    assert p == power, (label, float(p), float(power))


def main():
    print("=" * 100)
    print("TASK 2  TWO INDEPENDENT SITES: every reading, solved exactly")
    print("=" * 100)
    print("Joint size  = P(rule says 'replicated' | both sites at 1/10)   (the GLOBAL null)")
    print("Joint power = P(rule says 'replicated' | both sites at 1/5)")
    print("Per-site designs are 'n trials, pass when hits >= c'.")

    # ------------------------------------------------------------------ reading A
    print("\n--- Reading A: each site separately meets the single-site requirement (no joint calibration)")
    for (n, c, tag) in ((R.N_FIRST, R.C_FIRST, "smallest n"), (R.N_STABLE, R.C_STABLE, "stable n")):
        a, p = A.sf(n, c, P0), A.sf(n, c, P1)
        assert c == cutoff_for(n, ALPHA) and a <= ALPHA and p >= POWER
        s_and, p_and = a * a, p * p
        s_or, p_or = 1 - (1 - a) ** 2, 1 - (1 - p) ** 2
        verify(n, n, R.region_and(n, n, c, c), s_and, p_and, "A-and")
        verify(n, n, R.region_or(n, n, c, c), s_or, p_or, "A-or")
        print(f"  n={n}/site, c={c} ({tag}): per-site size {f(a)}, per-site power {f(p)}")
        print(f"     BOTH must pass : joint size {f(s_and, 8)}  joint power {f(p_and)}   -> power requirement {'met' if p_and >= POWER else 'NOT met'}")
        print(f"     AT LEAST ONE   : joint size {f(s_or)}  joint power {f(p_or)}   -> size requirement {'met' if s_or <= ALPHA else 'NOT met'}")
        add("A1" if n == R.N_FIRST else "A1'", f"Each site at single-site design ({tag}); both must pass", n, n, f"{c} & {c}", s_and, p_and,
            "joint power below 0.90" if p_and < POWER else "")
        add("A2" if n == R.N_FIRST else "A2'", f"Each site at single-site design ({tag}); at least one passes", n, n, f"{c} or {c}", s_or, p_or,
            "joint size above 0.05" if s_or > ALPHA else "")

    # ------------------------------------------------------------------ reading B
    print("\n--- Reading B: BOTH must pass; joint size <= 0.05 under the global null; joint power >= 0.90")
    print("    (per-site size <= sqrt(0.05) = 0.223607, per-site power >= sqrt(0.90) = 0.948683)")

    def dB(n):
        c = cutoff_sq(n, ALPHA)
        s, p = A.sf(n, c, P0) ** 2, A.sf(n, c, P1) ** 2
        return (p >= POWER, (c, s, p))

    nf, ns, fails, tab = scan(dB, NMAX)
    hb = hoeffding_bound(math.sqrt(0.05), 1 - math.sqrt(0.9))
    assert NMAX >= hb
    c, s, p = tab[nf][1]
    verify(nf, nf, R.region_and(nf, nf, c, c), s, p, "B")
    print(f"  equal cutoffs: smallest n = {nf}/site, c = {c}: per-site size {f(A.sf(nf, c, P0))}, per-site power {f(A.sf(nf, c, P1))}")
    print(f"                 joint size {f(s)}  joint power {f(p)}")
    add("B", "Both must pass; rule calibrated to the global null (equal cutoffs)", nf, nf, f"{c} & {c}", s, p, "")
    c2, s2, p2 = tab[ns][1]
    verify(ns, ns, R.region_and(ns, ns, c2, c2), s2, p2, "B'")
    print(f"                 always met from n = {ns}/site (c = {c2}; joint size {f(s2)}, joint power {f(p2)}); failures above {nf}: {fails}")
    print(f"                 (Hoeffding guarantees every n >= {hb:.1f}; scanned to {NMAX})")
    add("B'", "Same, smallest n from which always met", ns, ns, f"{c2} & {c2}", s2, p2, "")
    check(('B_N', 'B_C', 'B_NS', 'B_CS'), (nf, c, ns, c2))

    # unequal cutoffs with equal n
    best_n = None
    for n in range(2, nf + 1):
        best = None
        for c1 in range(1, n + 1):
            a1, q1 = A.sf(n, c1, P0), A.sf(n, c1, P1)
            # smallest c2 >= c1 with a1*a2 <= alpha
            for c2_ in range(c1, n + 2):
                if a1 * A.sf(n, c2_, P0) <= ALPHA:
                    pw = q1 * A.sf(n, c2_, P1)
                    if best is None or pw > best[0]:
                        best = (pw, c1, c2_, a1 * A.sf(n, c2_, P0))
                    break
        if best and best[0] >= POWER:
            best_n = (n,) + best
            break
    n_, pw, c1, c2_, sz = best_n
    verify(n_, n_, R.region_and(n_, n_, c1, c2_), sz, pw, "B-asym")
    print(f"  unequal cutoffs allowed (equal n, both cutoffs >= 1): smallest n = {n_}/site, cutoffs {c1} & {c2_}:")
    print(f"                 per-site sizes {f(A.sf(n_, c1, P0))} & {f(A.sf(n_, c2_, P0))}; joint size {f(sz)}  joint power {f(pw)}")
    print("                 (so allowing unequal cutoffs does not reduce the per-site sample)" if (n_, c1, c2_) == (R.B_N, R.B_C, R.B_C) else "")

    # ------------------------------------------------------------------ reading C
    print("\n--- Reading C: BOTH must pass, EACH site at size <= 0.05; joint power >= 0.90")
    print("    (per-site power >= sqrt(0.90) = 0.948683; joint size under the global null <= 0.0025;")
    print("     size <= 0.05 whenever AT LEAST ONE site is at chance, whatever the other site does)")

    def dC(n):
        c = cutoff_for(n, ALPHA)
        s, p = A.sf(n, c, P0) ** 2, A.sf(n, c, P1) ** 2
        return (p >= POWER, (c, s, p))

    nf, ns, fails, tab = scan(dC, NMAX)
    hb = hoeffding_bound(0.05, 1 - math.sqrt(0.9))
    assert NMAX >= hb
    c, s, p = tab[nf][1]
    verify(nf, nf, R.region_and(nf, nf, c, c), s, p, "C")
    print(f"  smallest n = {nf}/site, c = {c}: per-site size {f(A.sf(nf, c, P0))}, per-site power {f(A.sf(nf, c, P1))}")
    print(f"                 joint size (global null) {f(s, 8)}  joint power {f(p)}")
    add("C", "Both must pass, each at size <= 0.05; joint power >= 0.90", nf, nf, f"{c} & {c}", s, p, "")
    c2, s2, p2 = tab[ns][1]
    verify(ns, ns, R.region_and(ns, ns, c2, c2), s2, p2, "C'")
    print(f"  always met from n = {ns}/site (c = {c2}; per-site size {f(A.sf(ns, c2, P0))}, per-site power {f(A.sf(ns, c2, P1))};")
    print(f"                 joint size {f(s2, 8)}, joint power {f(p2)}); failures above {nf}: {fails}")
    print(f"                 (Hoeffding guarantees every n >= {hb:.1f}; scanned to {NMAX})")
    add("C'", "Same, smallest n from which always met", ns, ns, f"{c2} & {c2}", s2, p2, "")
    check(('C_N', 'C_C', 'C_NS', 'C_CS'), (nf, c, ns, c2))
    print("  saw-tooth for reading C near the answers:")
    print("      n    c   per-site size  per-site power  joint power  meets?")
    for n in range(nf - 8, ns + 4):
        ok, (cc, ss, pp) = tab[n]
        print(f"    {n:4d} {cc:4d}   {f(A.sf(n, cc, P0))}       {f(A.sf(n, cc, P1))}       {f(pp)}    {'YES' if ok else 'no'}")

    # ------------------------------------------------------------------ reading K (C with per-site power 0.95)
    print("\n--- Reading K: BOTH must pass, each site with size <= 0.05 AND type II error <= 0.05")
    print("    (per-site power >= 0.95 > sqrt(0.90), so joint power >= 0.9025; and a failing site")
    print("     rejects the alternative 1/5 at the 0.05 level: no inconclusive zone)")

    def dK(n):
        c = cutoff_for(n, ALPHA)
        return (A.sf(n, c, P1) >= F(19, 20), (c, A.sf(n, c, P0) ** 2, A.sf(n, c, P1) ** 2))

    nf, ns, fails, tab = scan(dK, NMAX)
    hb = hoeffding_bound(0.05, 0.05)
    assert NMAX >= hb
    c, s, p = tab[nf][1]
    verify(nf, nf, R.region_and(nf, nf, c, c), s, p, "K")
    print(f"  smallest n = {nf}/site, c = {c}: per-site size {f(A.sf(nf, c, P0))}, per-site power {f(A.sf(nf, c, P1))}; joint size {f(s, 8)}, joint power {f(p)}")
    add("K", "Both must pass, each at size <= 0.05 and power >= 0.95", nf, nf, f"{c} & {c}", s, p, "recommended")
    c2, s2, p2 = tab[ns][1]
    verify(ns, ns, R.region_and(ns, ns, c2, c2), s2, p2, "K'")
    print(f"  always met from n = {ns}/site (c = {c2}; per-site size {f(A.sf(ns, c2, P0))}, per-site power {f(A.sf(ns, c2, P1))}; joint size {f(s2, 8)}, joint power {f(p2)})")
    print(f"  failures above {nf}: {fails}   (Hoeffding guarantees every n >= {hb:.1f}; scanned to {NMAX})")
    add("K'", "Same, smallest n from which always met", ns, ns, f"{c2} & {c2}", s2, p2, "recommended (robust)")
    check(('K_N', 'K_C', 'K_NS', 'K_CS'), (nf, c, ns, c2))

    # ------------------------------------------------------------------ reading D
    print("\n--- Reading D: AT LEAST ONE site passes; joint size <= 0.05; joint power >= 0.90")
    print("    (per-site size <= 1 - sqrt(0.95) = 0.025321; per-site power >= 1 - sqrt(0.10) = 0.683772)")

    def dD(n):
        c = cutoff_or(n, ALPHA)
        s, p = 1 - (1 - A.sf(n, c, P0)) ** 2, 1 - (1 - A.sf(n, c, P1)) ** 2
        return (p >= POWER, (c, s, p))

    nf, ns, fails, tab = scan(dD, NMAX)
    hb = hoeffding_bound(1 - math.sqrt(0.95), math.sqrt(0.1))
    assert NMAX >= hb
    c, s, p = tab[nf][1]
    verify(nf, nf, R.region_or(nf, nf, c, c), s, p, "D")
    print(f"  smallest n = {nf}/site, c = {c}: per-site size {f(A.sf(nf, c, P0))}, per-site power {f(A.sf(nf, c, P1))}; joint size {f(s)}, joint power {f(p)}")
    add("D", "At least one site passes; rule calibrated (Sidak)", nf, nf, f"{c} or {c}", s, p, "")
    c2, s2, p2 = tab[ns][1]
    verify(ns, ns, R.region_or(ns, ns, c2, c2), s2, p2, "D'")
    print(f"  always met from n = {ns}/site (c = {c2}; joint size {f(s2)}, joint power {f(p2)}); failures above {nf}: {fails}")
    add("D'", "Same, smallest n from which always met", ns, ns, f"{c2} or {c2}", s2, p2, "")
    check(('D_N', 'D_C', 'D_NS', 'D_CS'), (nf, c, ns, c2))

    # ------------------------------------------------------------------ reading E pooled
    print("\n--- Reading E: POOLED analysis, one binomial test on the total of both sites (equal n per site)")

    def dE(n):
        c = cutoff_for(2 * n, ALPHA)
        return (A.sf(2 * n, c, P1) >= POWER, (c, A.sf(2 * n, c, P0), A.sf(2 * n, c, P1)))

    nf, ns, fails, tab = scan(dE, NMAX // 2)
    c, s, p = tab[nf][1]
    verify(nf, nf, R.region_pooled(nf, nf, c), s, p, "E")
    print(f"  smallest n = {nf}/site (total {2*nf}), pooled cutoff {c}: size {f(s)}, power {f(p)}")
    add("E", "Pooled total, one test at 0.05", nf, nf, f"total >= {c}", s, p, "")
    c2, s2, p2 = tab[ns][1]
    verify(ns, ns, R.region_pooled(ns, ns, c2), s2, p2, "E'")
    print(f"  always met from n = {ns}/site (total {2*ns}), pooled cutoff {c2}: size {f(s2)}, power {f(p2)}; failures above {nf}: {fails}")
    print(f"                 (Hoeffding guarantees every total >= {hoeffding_bound(0.05, 0.10):.1f}; scanned to total {2 * (NMAX // 2)})")
    add("E'", "Same, smallest n from which always met", ns, ns, f"total >= {c2}", s2, p2, "")
    check(('E_N', 'E_C', 'E_NS', 'E_CS'), (nf, c, ns, c2))
    # unequal split of the single-site minimum
    n1, n2 = 55, 54
    reg = R.region_pooled(n1, n2, R.C_FIRST)
    s_, p_ = R.prob(n1, n2, P0, P0, reg), R.prob(n1, n2, P1, P1, reg)
    assert s_ == A.sf(109, 17, P0) and p_ == A.sf(109, 17, P1)
    print(f"  unequal split 55 + 54 = 109, pooled cutoff 17: size {f(s_)}, power {f(p_)} (identical to the single-site design)")
    add("E-u", "Pooled total, split 55 + 54", 55, 54, "total >= 17", s_, p_, "")

    print("  pooling two sites that are each sized for a per-site analysis (cutoff on the total, level 0.05):")
    for n in (R.N_FIRST, R.K_NS):
        cP = cutoff_for(2 * n, ALPHA)
        sP, pP = A.sf(2 * n, cP, P0), A.sf(2 * n, cP, P1)
        verify(n, n, R.region_pooled(n, n, cP), sP, pP, "E-big")
        print(f"     {n}/site (total {2*n}): pooled cutoff {cP} ({cP/(2*n):.4f} of trials): size {f(sP)}, power {f(pP)}")
        add(f"E-{n}", f"Pooled total of two {n}-trial sites at 0.05", n, n, f"total >= {cP}", sP, pP, "passes at totals that favour chance")

    print("\n--- Reading E2: POOLED analysis held to the 'two significant studies' level 0.05^2 = 0.0025")

    def dE2(n):
        c = cutoff_for(2 * n, F(1, 400))
        return (A.sf(2 * n, c, P1) >= POWER, (c, A.sf(2 * n, c, P0), A.sf(2 * n, c, P1)))

    hb2 = hoeffding_bound(0.0025, 0.10)
    A._weights.cache_clear()
    A._tails.cache_clear()
    nf, ns, fails, tab = scan(dE2, 400)
    assert 2 * 400 >= hb2
    c, s, p = tab[nf][1]
    verify(nf, nf, R.region_pooled(nf, nf, c), s, p, "E2")
    print(f"  smallest n = {nf}/site (total {2*nf}), pooled cutoff {c}: size {f(s, 8)}, power {f(p)}")
    add("E2", "Pooled total, one test at 0.0025", nf, nf, f"total >= {c}", s, p, "")
    c2, s2, p2 = tab[ns][1]
    verify(ns, ns, R.region_pooled(ns, ns, c2), s2, p2, "E2'")
    print(f"  always met from n = {ns}/site, cutoff {c2}: size {f(s2, 8)}, power {f(p2)}; failures above {nf}: {fails}")
    print(f"                 (Hoeffding guarantees every total >= {hb2:.1f}; scanned to total 800)")
    A._weights.cache_clear()
    A._tails.cache_clear()
    add("E2'", "Same, smallest n from which always met", ns, ns, f"total >= {c2}", s2, p2, "")
    check(('E2_N', 'E2_C', 'E2_NS', 'E2_CS'), (nf, c, ns, c2))

    # ------------------------------------------------------------------ reading F Fisher
    print("\n--- Reading F: FISHER combination of the two exact one-sided p-values (replicated when p1*p2 <= kappa)")
    mp.mp.dps = 60
    q = mp.findroot(lambda t: mp.gammainc(2, t / 2, mp.inf) / mp.gamma(2) - mp.mpf('0.05'), 9.5)
    q2 = stats.chi2.isf(0.05, 4)
    assert abs(float(q) - q2) < 1e-9
    kappa = F(mp.nstr(mp.exp(-q / 2), 45))
    print(f"    chi-square(4 df) 0.95 quantile = {float(q):.6f} (mpmath root and scipy agree); kappa = exp(-q/2) = {float(kappa):.8f}")

    def fisher_two_pointer(n, kap):
        """exact size and power of {p1*p2 <= kap} using integer tails; O(n)."""
        t0 = A._tails(n, 1, 10)
        w0 = A._weights(n, 1, 10)
        t1 = A._tails(n, 1, 5)
        w1 = A._weights(n, 1, 5)
        d0, d1 = 10 ** n, 5 ** n
        lim_num, lim_den = kap.numerator * d0 * d0, kap.denominator
        m = n + 1
        size = power = 0
        for x1 in range(n + 1):
            # smallest x2 with t0[x1]*t0[x2]*lim_den <= lim_num ; non-increasing in x1
            while m > 0 and t0[x1] * t0[m - 1] * lim_den <= lim_num:
                m -= 1
            if m <= n:
                size += w0[x1] * t0[m]
                power += w1[x1] * t1[m]
        return F(size, d0 * d0), F(power, d1 * d1)

    def dF(n):
        s, p = fisher_two_pointer(n, kappa)
        return (p >= POWER, (s, p))

    nfF, nsF, failsF, tabF = scan(dF, 400)
    s, p = tabF[nfF][1]
    verify(nfF, nfF, R.region_fisher(nfF, nfF, kappa), s, p, "F")
    print(f"  chi-square reference: smallest n = {nfF}/site: size {f(s)}, power {f(p)}")
    add("F", "Fisher combination, chi-square(4) critical value", nfF, nfF, f"p1*p2 <= {float(kappa):.6f}", s, p, "conservative")
    s2, p2 = tabF[nsF][1]
    verify(nsF, nsF, R.region_fisher(nsF, nsF, kappa), s2, p2, "F'")
    print(f"  always met (within scan to 400/site) from n = {nsF}/site: size {f(s2)}, power {f(p2)}; failures above {nfF}: {failsF}")
    add("F'", "Same, smallest n from which always met (scan to 400)", nsF, nsF, f"p1*p2 <= {float(kappa):.6f}", s2, p2, "")
    check(('F_N', 'F_NS'), (nfF, nsF))

    # exactly calibrated Fisher: largest attainable product threshold with exact size <= 0.05
    def fisher_exact_cal(n):
        t0 = A._tails(n, 1, 10)
        w0 = A._weights(n, 1, 10)
        w1 = A._weights(n, 1, 5)
        cells = {}
        for x1 in range(n + 1):
            for x2 in range(n + 1):
                key = t0[x1] * t0[x2]
                e = cells.get(key)
                if e is None:
                    cells[key] = [w0[x1] * w0[x2], w1[x1] * w1[x2]]
                else:
                    e[0] += w0[x1] * w0[x2]
                    e[1] += w1[x1] * w1[x2]
        d0, d1 = 100 ** n, 25 ** n
        cs = cp = 0
        thr = None
        for key in sorted(cells):
            if (cs + cells[key][0]) * 20 > d0:
                break
            cs += cells[key][0]
            cp += cells[key][1]
            thr = key
        return F(cs, d0), F(cp, d1), F(thr, d0)

    def dFx(n):
        s, p, thr = fisher_exact_cal(n)
        return (p >= POWER, (s, p, thr))

    nfx, nsx, failsx, tabx = scan(dFx, 130, nmin=20)
    s, p, thr = tabx[nfx][1]
    verify(nfx, nfx, R.region_fisher(nfx, nfx, thr), s, p, "Fx")
    print(f"  exactly calibrated threshold: smallest n = {nfx}/site, p1*p2 <= {float(thr):.8f}: size {f(s)}, power {f(p)}")
    add("Fx", "Fisher combination, exactly calibrated threshold", nfx, nfx, f"p1*p2 <= {float(thr):.6f}", s, p, "")
    s2, p2, thr2 = tabx[nsx][1]
    print(f"  always met (within scan to 130/site) from n = {nsx}/site: size {f(s2)}, power {f(p2)}; failures above {nfx}: {failsx}")
    add("Fx'", "Same, smallest n from which always met (scan to 130)", nsx, nsx, f"p1*p2 <= {float(thr2):.6f}", s2, p2, "")
    check(('FX_N', 'FX_NS'), (nfx, nsx))
    assert thr == A.sf(nfx, R.FX_PAIR[0], P0) * A.sf(nfx, R.FX_PAIR[1], P0)

    # ------------------------------------------------------------------ reading G Stouffer
    print("\n--- Reading G: STOUFFER (inverse-normal) combination, (z1 + z2)/sqrt(2) >= 1.644854")
    zc = stats.norm.isf(0.05)

    def dG(n):
        reg = R.region_stouffer(n, n, zc)
        s = R.prob_A(n, n, P0, P0, reg)
        p = R.prob_A(n, n, P1, P1, reg)
        return (p >= POWER and s <= ALPHA, (s, p))

    nfG, nsG, failsG, tabG = scan(dG, 90, nmin=30)
    s, p = tabG[nfG][1]
    verify(nfG, nfG, R.region_stouffer(nfG, nfG, zc), s, p, "G")
    print(f"  smallest n = {nfG}/site: size {f(s)}, power {f(p)} (failures above it within scan to 90: {failsG})")
    over = [n for n in tabG if tabG[n][1][0] > ALPHA]
    print(f"  n in 30..90 where the nominal Stouffer rule has exact size ABOVE 0.05: {over}")
    add("G", "Stouffer combination, normal critical value", nfG, nfG, "(z1+z2)/sqrt2 >= 1.645", s, p, "size not guaranteed" if over else "")
    s2, p2 = tabG[nsG][1]
    verify(nsG, nsG, R.region_stouffer(nsG, nsG, zc), s2, p2, "G'")
    print(f"  always met (within scan to 90/site) from n = {nsG}/site: size {f(s2)}, power {f(p2)}")
    add("G'", "Same, smallest n from which always met (scan to 90)", nsG, nsG, "(z1+z2)/sqrt2 >= 1.645", s2, p2, "")
    check(('G_N', 'G_NS'), (nfG, nsG))

    # ------------------------------------------------------------------ reading H pooled + each site above chance
    print("\n--- Reading H: POOLED test AND each site individually above chance (hits > n/10)")

    def dH(n):
        k = n // 10 + 1
        w0, w1 = A._weights(n, 1, 10), A._weights(n, 1, 5)
        g0 = [0] * (2 * n + 2)
        g1 = [0] * (2 * n + 2)
        for x1 in range(k, n + 1):
            for x2 in range(k, n + 1):
                g0[x1 + x2] += w0[x1] * w0[x2]
                g1[x1 + x2] += w1[x1] * w1[x2]
        d0, d1 = 100 ** n, 25 ** n
        acc0 = acc1 = 0
        C = 2 * n + 1
        best = (C, 0, 0)
        for s_ in range(2 * n, -1, -1):
            if (acc0 + g0[s_]) * 20 > d0:
                break
            acc0 += g0[s_]
            acc1 += g1[s_]
            C = s_
        # everything from C upward
        acc1 = sum(g1[C:])
        acc0 = sum(g0[C:])
        return (F(acc1, d1) >= POWER, (C, k, F(acc0, d0), F(acc1, d1)))

    nfH, nsH, failsH, tabH = scan(dH, 90, nmin=20)
    C, k, s, p = tabH[nfH][1]
    verify(nfH, nfH, R.region_pooled_min(nfH, nfH, C, k, k), s, p, "H")
    print(f"  smallest n = {nfH}/site: total >= {C} and each site >= {k}: size {f(s)}, power {f(p)}; failures above it within scan to 90: {failsH}")
    add("H", "Pooled test + each site above chance", nfH, nfH, f"total >= {C}, each >= {k}", s, p, "")
    C2, k2, s2, p2 = tabH[nsH][1]
    verify(nsH, nsH, R.region_pooled_min(nsH, nsH, C2, k2, k2), s2, p2, "H'")
    add("H'", "Same, smallest n from which always met (scan to 90)", nsH, nsH, f"total >= {C2}, each >= {k2}", s2, p2, "")
    print(f"  always met (within scan) from n = {nsH}/site: total >= {C2}, each >= {k2}: size {f(s2)}, power {f(p2)}")
    check(('H_N', 'H_C', 'H_K', 'H_NS', 'H_CS', 'H_KS'), (nfH, C, k, nsH, C2, k2))

    # ------------------------------------------------------------------ reading I sequence
    print("\n--- Reading I: ORIGINAL then REPLICATION (site 2 runs only if site 1 passes)")
    print("    Error rates equal those of the matching 'both must pass' rule; what changes is the expected number of trials.")
    print("      design                           joint size   joint power   E[trials | chance]   E[trials | 1/5]   max trials")
    for label, n, c in (("A1 109/17 each", R.N_FIRST, R.C_FIRST), ("C  %d/%d each" % (R.C_N, R.C_C), R.C_N, R.C_C),
                        ("K  %d/%d each" % (R.K_N, R.K_C), R.K_N, R.K_C), ("K' %d/%d each" % (R.K_NS, R.K_CS), R.K_NS, R.K_CS),
                        ("B  %d/%d each" % (R.B_N, R.B_C), R.B_N, R.B_C)):
        a, p = A.sf(n, c, P0), A.sf(n, c, P1)
        assert a == B.sf(n, c, P0) and p == B.sf(n, c, P1)
        print(f"      {label:30s} {f(a*a, 8)}   {f(p*p)}      {float(n + n*a):10.2f}        {float(n + n*p):10.2f}      {2*n}")
    add("I", "Original then replication, each at single-site design (109, 17)", R.N_FIRST, R.N_FIRST, "17 then 17",
        A.sf(109, 17, P0) ** 2, A.sf(109, 17, P1) ** 2, "= A1; site 2 runs only if site 1 passes")
    add("I-K", "Original then replication at the recommended per-site design", R.K_NS, R.K_NS, f"{R.K_CS} then {R.K_CS}",
        A.sf(R.K_NS, R.K_CS, P0) ** 2, A.sf(R.K_NS, R.K_CS, P1) ** 2, "= K'; site 2 runs only if site 1 passes")

    print("\n    Reading I2: site 1 is stage 1 with a futility stop; site 2 runs only if site 1 has more than r1 hits;")
    print("    the final test is on the pooled total (equal n per site).  Size <= 0.05, power >= 0.90 for the whole procedure.")

    def two_stage(n, r1):
        """returns (C, size, power) with the smallest total cutoff C that keeps size <= 0.05."""
        w0, w1 = A._weights(n, 1, 10), A._weights(n, 1, 5)
        g0 = [0] * (2 * n + 1)
        g1 = [0] * (2 * n + 1)
        for x1 in range(r1 + 1, n + 1):
            a0, a1 = w0[x1], w1[x1]
            for x2 in range(n + 1):
                g0[x1 + x2] += a0 * w0[x2]
                g1[x1 + x2] += a1 * w1[x2]
        d0, d1 = 100 ** n, 25 ** n
        acc0 = 0
        C = 2 * n + 1
        for s_ in range(2 * n, -1, -1):
            if (acc0 + g0[s_]) * 20 > d0:
                break
            acc0 += g0[s_]
            C = s_
        return C, F(sum(g0[C:]), d0), F(sum(g1[C:]), d1)

    found = None
    for n in range(40, 80):
        feas = []
        for r1 in range(0, n // 4 + 1):
            C, s_, p_ = two_stage(n, r1)
            if p_ >= POWER:
                feas.append((r1, C, s_, p_))
        if feas:
            found = (n, feas)
            break
    n, feas = found
    r1, C, s_, p_ = max(feas)          # largest futility bound = fewest expected trials under chance
    verify(n, n, R.region_pooled_min(n, n, C, r1 + 1, 0), s_, p_, "I2")
    pet0, pet1 = A.cdf(n, r1, P0), A.cdf(n, r1, P1)
    assert pet0 == B.cdf(n, r1, P0) and pet1 == B.cdf(n, r1, P1)
    print(f"      smallest n = {n}/site; feasible futility bounds r1 at that n: {[x[0] for x in feas]}")
    print(f"      chosen: stop after site 1 if hits <= {r1}; otherwise run site 2 and pass if total >= {C}")
    print(f"      size {f(s_)}, power {f(p_)}; P(stop after site 1 | chance) = {f(pet0)}, P(stop after site 1 | 1/5) = {f(pet1)}")
    print(f"      E[trials | chance] = {float(n + n * (1 - pet0)):.2f}, E[trials | 1/5] = {float(n + n * (1 - pet1)):.2f}, max {2*n}")
    add("I2", "Site 1 = stage 1 with futility stop; pooled final test", n, n, f"x1 > {r1}, total >= {C}", s_, p_, "two-stage")
    check(('I2_N', 'I2_R', 'I2_C'), (n, r1, C))

    print("\n    Winner's curse: what the original site reports when it passes (n = 109, c = 17)")
    print("      true rate   P(pass)    E[hit rate | pass]   P(a same-design replication passes)")
    for pt in (F(1, 10), F(3, 20), F(1, 5), F(1, 4)):
        pm = A.pmf(109, pt)
        pp = sum(pm[17:])
        assert pp == B.sf(109, 17, pt)
        e = sum(F(x, 109) * pm[x] for x in range(17, 110)) / pp
        print(f"      {float(pt):.2f}      {f(pp)}      {f(e, 4)}              {f(pp)}")
    print("    If the replication is planned on the ORIGINAL's observed rate instead of on 1/5:")
    for x in (17, 18, 20, 22):
        ph = F(x, 109)
        # power of the same design if the observed rate were the truth
        pw = A.sf(109, 17, ph)
        assert pw == B.sf(109, 17, ph)
        # exact n needed for 0.05/0.90 against that rate (first n)
        nn = None
        for n in range(2, 3000):
            c_ = A.min_cutoff(n, P0, ALPHA)
            if A.sf(n, c_, ph) >= POWER:
                nn = (n, c_)
                break
        print(f"      original {x}/109 = {float(ph):.4f}: same design passes with prob {f(pw, 4)} if that rate is true;"
              f" smallest n for 0.05/0.90 against it = {nn[0]} (c = {nn[1]})")

    # ------------------------------------------------------------------ reading J consistency
    print("\n--- Reading J: ORIGINAL passes; replication only has to be 'not significantly lower' than the original")
    print("    (exact conditional test, one-sided 0.025; a weak compatibility reading that is sometimes used)")
    for n, c in ((R.N_FIRST, R.C_FIRST), (R.K_NS, R.K_CS)):
        reg = R.region_consistency(n, n, c)
        s = R.prob(n, n, P0, P0, reg)
        p = R.prob(n, n, P1, P1, reg)
        m = R.prob(n, n, P1, P0, reg)
        print(f"  n={n}/site, c={c}: joint size {f(s)}, joint power {f(p)}, P('replicated' | site 1 at 1/5, site 2 at chance) = {f(m)}")
        add("J" if n == R.N_FIRST else "J'", "Original passes; replication 'not significantly lower'", n, n, f"{c}; compat.", s, p,
            f"P(repl | 1/5, chance) = {float(m):.3f}")

    def j_region_fast(n, c):
        """same region as rules.region_consistency, built with one cumulative
        hypergeometric sum per total (so that a scan over n is affordable)."""
        from math import comb
        cb = [comb(n, j) for j in range(n + 1)]
        reg = [[False] * (n + 1) for _ in range(n + 1)]
        for tot in range(0, 2 * n + 1):
            lo, hi = max(0, tot - n), min(n, tot)
            den = comb(2 * n, tot)
            acc = 0
            for x2 in range(lo, hi + 1):
                x1 = tot - x2
                acc += cb[x2] * cb[x1]
                if x1 >= c and acc * 40 > den:
                    reg[x1][x2] = True
        return reg

    assert j_region_fast(40, 8) == R.region_consistency(40, 40, 8)

    def dJ(n):
        c = cutoff_for(n, ALPHA)
        reg = j_region_fast(n, c)
        s = R.prob_A(n, n, P0, P0, reg)
        p = R.prob_A(n, n, P1, P1, reg)
        return (s <= ALPHA and p >= POWER, (c, s, p))

    nfJ, nsJ, failsJ, tabJ = scan(dJ, 160, nmin=100)
    cJ, sJ, pJ = tabJ[nfJ][1]
    regJ = R.region_consistency(nfJ, nfJ, cJ)
    verify(nfJ, nfJ, regJ, sJ, pJ, "J-min")
    mJ = R.prob(nfJ, nfJ, P1, P0, regJ)
    print(f"  smallest n at which this rule NOMINALLY meets size <= 0.05 and power >= 0.90: {nfJ}/site (c = {cJ}):")
    print(f"     joint size {f(sJ)}, joint power {f(pJ)}, but P('replicated' | site 1 at 1/5, site 2 at chance) = {f(mJ)}")
    print(f"     (failures above it within scan to 160: {failsJ})")
    add("J-min", "Same rule at the smallest n that nominally meets 0.05 / 0.90", nfJ, nfJ, f"{cJ}; compat.", sJ, pJ,
        f"P(repl | 1/5, chance) = {float(mJ):.3f}")

    # ------------------------------------------------------------------ summary
    print("\n" + "=" * 100)
    print("SUMMARY TABLE (exact; size at 1/10 & 1/10, power at 1/5 & 1/5)")
    print("=" * 100)
    print(f"{'id':5s} {'n/site':>9s}  {'cutoff rule':28s} {'joint size':>12s} {'joint power':>12s}  size<=.05 pow>=.90  reading")
    for code, reading, n1, n2, cut, s, p, note in SUMMARY:
        ns_ = f"{n1}" if n1 == n2 else f"{n1}+{n2}"
        print(f"{code:5s} {ns_:>9s}  {cut:28s} {float(s):12.8f} {float(p):12.6f}  {'yes' if s <= ALPHA else 'NO ':3s}       {'yes' if p >= POWER else 'NO ':3s}      {reading}{' [' + note + ']' if note else ''}")
    print("\nAll rows verified: closed form == evaluator A == evaluator B (exact rational equality).")


if __name__ == "__main__":
    main()
