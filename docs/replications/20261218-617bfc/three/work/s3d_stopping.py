#!/usr/bin/env python3
"""Task 3 (fourth part). Optional stopping, and a legitimate two-stage alternative.

Optional stopping: the nominal exact test (size <= 0.05 for the current n) is
applied at each look; the experiment stops and claims success the first time
it is significant.  We compute the true probability of ever claiming success.

Method A: exact rational path-counting, one trial at a time (integers).
Method B: floating point, written separately: jumps from look to look with
          binomial increments (scipy), vectorised with numpy.
Method C: seeded Monte Carlo for one scenario.

Two-stage designs (stop early ONLY for futility): float search over all
designs, then exact confirmation of the chosen designs by rules.prob
(evaluator A == evaluator B).
"""
import sys
from fractions import Fraction as F

import numpy as np
from scipy import stats

import lib_a as A
import lib_b as B
import rules as R
from rules import P0, P1, ALPHA

sys.setrecursionlimit(10000)


def f(x, d=4):
    return f"{float(x):.{d}f}"


_cut_cache = {}


def nominal_cutoff(k):
    if k not in _cut_cache:
        _cut_cache[k] = A.min_cutoff(k, P0, ALPHA)
    return _cut_cache[k]


def ever_reject_exact(looks, p):
    """P(nominal test significant at some look), exact."""
    p = F(p)
    a, b = p.numerator, p.denominator
    looks = sorted(looks)
    last = looks[-1]
    lookset = set(looks)
    alive = [1]          # alive[x] / b^k = P(x hits after k trials, not yet stopped)
    rej = F(0)
    for k in range(1, last + 1):
        nxt = [0] * (k + 1)
        for x, v in enumerate(alive):
            if v:
                nxt[x] += v * (b - a)
                nxt[x + 1] += v * a
        alive = nxt
        if k in lookset:
            c = nominal_cutoff(k)
            stop = sum(alive[c:])
            if stop:
                rej += F(stop, b ** k)
                for x in range(c, k + 1):
                    alive[x] = 0
    return rej


def ever_reject_float(looks, p):
    looks = sorted(looks)
    alive = np.array([1.0])
    prev = 0
    rej = 0.0
    for k in looks:
        step = k - prev
        inc = stats.binom.pmf(np.arange(step + 1), step, p)
        alive = np.convolve(alive, inc)
        c = nominal_cutoff(k)
        rej += alive[c:].sum()
        alive[c:] = 0.0
        prev = k
    return rej


def ever(looks, p):
    ex = ever_reject_exact(looks, p)
    fl = ever_reject_float(looks, float(p))
    assert abs(float(ex) - fl) < 1e-9, (float(ex), fl)
    return ex


def simon_search(p0, p1, alpha, beta, n_lo, n_hi):
    """All two-stage futility designs (n1, r1, n, c): stop after n1 if X1 <= r1,
    else continue to n and pass if total >= c.  Returns minimax and optimal."""
    best_minimax = None
    best_opt = None
    for n in range(n_lo, n_hi + 1):
        for n1 in range(1, n):
            n2 = n - n1
            x1 = np.arange(n1 + 1)
            cc = np.arange(n + 2)
            pm0 = stats.binom.pmf(x1, n1, p0)
            pm1 = stats.binom.pmf(x1, n1, p1)
            T0 = stats.binom.sf(cc[None, :] - x1[:, None] - 1, n2, p0)
            T1 = stats.binom.sf(cc[None, :] - x1[:, None] - 1, n2, p1)
            # S[r, c] = sum_{x1 >= r} pm[x1] * T[x1, c]   (r = r1 + 1)
            S0 = np.cumsum((pm0[:, None] * T0)[::-1], axis=0)[::-1]
            S1 = np.cumsum((pm1[:, None] * T1)[::-1], axis=0)[::-1]
            okc = S0 <= alpha
            cstar = np.argmax(okc, axis=1)                 # smallest c with size <= alpha, per r
            pw = S1[np.arange(n1 + 1), cstar]
            feas = np.nonzero(pw >= 1 - beta)[0]
            if len(feas) == 0:
                continue
            pet0 = stats.binom.cdf(feas - 1, n1, p0)       # P(stop early | p0) with r1 = r - 1
            en0 = n1 + n2 * (1 - pet0)
            j = int(np.argmin(en0))
            r = int(feas[j])
            cand = (float(en0[j]), n, n1, r - 1, int(cstar[r]), float(S0[r, cstar[r]]), float(pw[r]), float(pet0[j]))
            if best_minimax is None or n < best_minimax[1] or (n == best_minimax[1] and cand[0] < best_minimax[0]):
                best_minimax = cand
            if best_opt is None or cand[0] < best_opt[0] - 1e-12:
                best_opt = cand
    return best_minimax, best_opt


def report_two_stage(label, d):
    en0, n, n1, r1, c, s_fl, p_fl, pet0_fl = d
    n2 = n - n1
    reg = R.region_pooled_min(n1, n2, c, r1 + 1, 0)
    s = R.prob(n1, n2, P0, P0, reg)
    p = R.prob(n1, n2, P1, P1, reg)
    assert abs(float(s) - s_fl) < 1e-9 and abs(float(p) - p_fl) < 1e-9
    pet0 = A.cdf(n1, r1, P0)
    pet1 = A.cdf(n1, r1, P1)
    assert pet0 == B.cdf(n1, r1, P0) and pet1 == B.cdf(n1, r1, P1)
    e0 = n1 + n2 * (1 - pet0)
    e1 = n1 + n2 * (1 - pet1)
    print(f"   {label:9s} stage 1: {n1:3d} trials, stop if hits <= {r1:2d}; else go to {n:3d} trials, pass if total >= {c:2d}")
    print(f"             exact size {f(s, 5)}, exact power {f(p, 5)}; P(stop early | chance) {f(pet0)}, P(stop early | 1/5) {f(pet1)};"
          f" E[n | chance] {float(e0):.1f}, E[n | 1/5] {float(e1):.1f}")
    nb = A.sf(n, c, P0)
    assert nb == B.sf(n, c, P0)
    print(f"             size if the futility stop is IGNORED and all {n} trials are always run: {f(nb, 5)}"
          f"  ({'still <= 0.05' if nb <= ALPHA else 'ABOVE 0.05: the futility stop is binding'})")
    return n, float(e0)


def main():
    print("=" * 110)
    print("TASK 3d  OPTIONAL STOPPING")
    print("=" * 110)
    print("\n1. Probability of EVER reaching nominal significance (exact test at the current n, level 0.05)")
    print(f"   {'looking scheme':66s} {'chance 1/10':>12s} {'alt 1/5':>9s}")
    scen = []
    for N in (109, R.K_NS):
        scen.append((f"fixed n = {N}, one look (the pre-registered design)", [N]))
        h = (N + 1) // 2
        scen.append((f"two looks: {h} and {N}", [h, N]))
        t1, t2 = round(N / 3), round(2 * N / 3)
        scen.append((f"three looks: {t1}, {t2}, {N}", [t1, t2, N]))
        scen.append((f"every 10 trials up to {N}", list(range(10, N, 10)) + [N]))
        scen.append((f"after every trial from 10 to {N}", list(range(10, N + 1))))
        scen.append((f"fixed {N}, then 'a few more': +10 at a time up to {N + 40}", [N] + list(range(N + 10, N + 41, 10))))
        scen.append((f"fixed {N}, then one trial at a time up to {2 * N}", list(range(N, 2 * N + 1))))
        scen.append((f"after every trial from 10 to {2 * N}", list(range(10, 2 * N + 1))))
        scen.append((f"after every trial from 10 to {5 * N}", list(range(10, 5 * N + 1))))
    res = {}
    for label, looks in scen:
        s, p = ever(looks, P0), ever(looks, P1)
        res[label] = (s, p)
        print(f"   {label:66s} {f(s):>12s} {f(p):>9s}")

    # Monte Carlo check
    rng = np.random.default_rng(987654321)
    reps = 200000
    looks = list(range(10, 110))
    cuts = np.array([nominal_cutoff(k) for k in looks])
    hits = np.cumsum(rng.random((reps, 109)) < 0.1, axis=1)[:, 9:]
    mc = (hits >= cuts[None, :]).any(axis=1).mean()
    ex = float(res["after every trial from 10 to 109"][0])
    print(f"\n   Monte Carlo check ('after every trial from 10 to 109', chance, {reps} runs): {mc:.4f} vs exact {ex:.4f}"
          f" (MC s.e. {np.sqrt(ex*(1-ex)/reps):.4f})")
    assert abs(mc - ex) < 5 * np.sqrt(ex * (1 - ex) / reps)

    print("\n   Consequence for the two-site 'both pass' rule if BOTH sites peek after every trial from 10:")
    for N in (109, R.K_NS):
        s, p = res[f"after every trial from 10 to {N}"]
        print(f"     n_max = {N}: per-site false-pass {f(s)}; both sites at chance {f(s*s, 5)}; one site at chance, other certain to pass {f(s)}")

    print("\n2. A legitimate way to stop early: two-stage designs that stop ONLY for futility")
    print("   (size and power are for the whole two-stage procedure; search over all n1, r1, n, c; exact confirmation)")
    print("   Single-site requirement, size <= 0.05, power >= 0.90:")
    mm, opt = simon_search(0.1, 0.2, 0.05, 0.10, 90, 170)
    report_two_stage("minimax", mm)
    report_two_stage("optimal", opt)
    print("   Recommended per-site requirement, size <= 0.05, power >= 0.95:")
    mm, opt = simon_search(0.1, 0.2, 0.05, 0.05, 115, 215)
    report_two_stage("minimax", mm)
    report_two_stage("optimal", opt)
    print("   ('minimax' = smallest maximum n, ties broken by expected n under chance; 'optimal' = smallest expected n under")
    print("    chance within the searched range of maximum n: 90..170 for power 0.90 and 115..215 for power 0.95.")
    print("    Stopping is only for futility, so stopping early can never create a false pass; but where the last line")
    print("    says 'binding', continuing past a futility stop WOULD push the size above 0.05, so the stop must be enforced.)")


if __name__ == "__main__":
    main()
