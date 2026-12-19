#!/usr/bin/env python3
"""Task 5. Worst cases for every two-site rule.

(a) exactly one site at chance (1/10), the other at the alternative (1/5);
(b) no real effect anywhere, but one site has an artifact that inflates its hit rate.

Every probability is exact; rules.prob insists that evaluator A and evaluator B
agree exactly.  For the both/either/pooled rules a closed form is asserted too.
"""
import sys
from fractions import Fraction as F

import numpy as np
from scipy import stats
from scipy.optimize import brentq

import lib_a as A
import rules as R
from rules import P0, P1

sys.setrecursionlimit(10000)


def f(x, d=4):
    return f"{float(x):.{d}f}"


def closed_form(rid, pa, pb):
    """independent closed forms for the simple rules (None when there is none)."""
    if rid == "A1":
        return A.sf(109, 17, pa) * A.sf(109, 17, pb)
    if rid == "A2":
        return 1 - (1 - A.sf(109, 17, pa)) * (1 - A.sf(109, 17, pb))
    if rid == "B":
        return A.sf(R.B_N, R.B_C, pa) * A.sf(R.B_N, R.B_C, pb)
    if rid == "C=K":
        return A.sf(R.K_N, R.K_C, pa) * A.sf(R.K_N, R.K_C, pb)
    if rid == "K'":
        return A.sf(R.K_NS, R.K_CS, pa) * A.sf(R.K_NS, R.K_CS, pb)
    if rid == "D":
        return 1 - (1 - A.sf(R.D_N, R.D_C, pa)) * (1 - A.sf(R.D_N, R.D_C, pb))
    if pa == pb:
        if rid == "E":
            return A.sf(2 * R.E_N, R.E_C, pa)
        if rid == "E'":
            return A.sf(2 * R.E_NS, R.E_CS, pa)
        if rid == "E2":
            return A.sf(2 * R.E2_N, R.E2_C, pa)
    return None


def float_prob(n1, n2, pa, pb, M):
    return float(stats.binom.pmf(np.arange(n1 + 1), n1, pa) @ M @ stats.binom.pmf(np.arange(n2 + 1), n2, pb))


def main():
    rules = R.standard_rules()
    cache = {}

    def P(rule, pa, pb):
        rid, desc, n1, n2, reg = rule
        key = (rid, pa, pb)
        if key not in cache:
            v = R.prob(n1, n2, pa, pb, reg)
            cf = closed_form(rid, pa, pb)
            if cf is not None:
                assert cf == v, (rid, pa, pb)
            cache[key] = v
        return cache[key]

    print("=" * 110)
    print("TASK 5  WORST CASES  (exact probabilities that the rule declares 'replicated')")
    print("=" * 110)
    print("\n(a) Exactly one site at chance, the other at the alternative.")
    print("    Columns: both chance | site1 chance, site2 alt | site1 alt, site2 chance | both alt")
    print(f"{'id':5s} {'rule':44s} {'(.1,.1)':>9s} {'(.1,.2)':>9s} {'(.2,.1)':>9s} {'(.2,.2)':>9s}")
    for rule in rules:
        rid, desc = rule[0], rule[1]
        print(f"{rid:5s} {desc:44s} {f(P(rule, P0, P0), 5):>9s} {f(P(rule, P0, P1)):>9s} {f(P(rule, P1, P0)):>9s} {f(P(rule, P1, P1)):>9s}")

    print("\n(b) No real effect; an artifact inflates the hit rate at ONE site to q (other site at 1/10).")
    qs = [F(3, 20), F(1, 5), F(1, 4), F(3, 10), F(1, 2), F(1)]
    print("    Artifact at site 2 (for the order-dependent rules I2, J the artifact at site 1 is given on a second line).")
    print(f"{'id':5s} {'rule':44s} " + " ".join(f"q={float(q):.2f}" .rjust(8) for q in qs) + "   = sup over q (last column)")
    for rule in rules:
        rid, desc = rule[0], rule[1]
        print(f"{rid:5s} {desc:44s} " + " ".join(f(P(rule, P0, q)).rjust(8) for q in qs))
        if rid in ("I2", "J", "J'"):
            print(f"{'':5s} {'   (artifact at site 1 instead)':44s} " + " ".join(f(P(rule, q, P0)).rjust(8) for q in qs))

    print("\n(c) How large must a one-site artifact be for the rule to say 'replicated' half the time / 90% of the time?")
    print("    (float root-finding on the exact region; the tabulated exact values above bracket these)")
    print(f"{'id':5s} {'rule':44s} {'q for 0.50':>11s} {'q for 0.90':>11s}")
    for rule in rules:
        rid, desc, n1, n2, reg = rule
        M = np.array(reg, dtype=float)
        # check the float evaluator against the exact one at one point
        assert abs(float_prob(n1, n2, 0.1, 0.3, M) - float(P(rule, P0, F(3, 10)))) < 1e-9
        res = []
        for target in (0.5, 0.9):
            g = lambda q: float_prob(n1, n2, 0.1, q, M) - target
            if g(1.0) < 0:
                res.append("never")
            else:
                res.append(f"{brentq(g, 0.1, 1.0):.4f}")
        print(f"{rid:5s} {desc:44s} {res[0]:>11s} {res[1]:>11s}")

    print("\n(d) Same artifact question for a single site (reference): P(pass | hit rate q), exact")
    print("      design      q=0.10    q=0.12    q=0.15    q=0.20    q=0.25    q=0.30")
    for n, c in ((109, 17), (121, 19), (R.K_N, R.K_C), (R.K_NS, R.K_CS)):
        import lib_b as B
        vals = []
        for q in (F(1, 10), F(3, 25), F(3, 20), F(1, 5), F(1, 4), F(3, 10)):
            a, b = A.sf(n, c, q), B.sf(n, c, q)
            assert a == b
            vals.append(f(a))
        print(f"      {n}/{c:<6d} " + "  ".join(v.rjust(8) for v in vals))


    print("\n(e) Recommended rule K' (147/site, pass at >= 22 hits, both must pass): full outcome table, exact")
    n, c = R.K_NS, R.K_CS
    print(f"      (site 1 rate, site 2 rate)   both pass   exactly one passes   neither passes")
    for pa, pb in ((P0, P0), (P0, P1), (F(3, 20), F(3, 20)), (P1, P1), (F(1, 4), F(1, 4))):
        a, b = A.sf(n, c, pa), A.sf(n, c, pb)
        both = a * b
        one = a * (1 - b) + (1 - a) * b
        none = (1 - a) * (1 - b)
        assert both == R.prob(n, n, pa, pb, R.region_and(n, n, c, c))
        assert 1 - none == R.prob(n, n, pa, pb, R.region_or(n, n, c, c))
        print(f"      ({float(pa):.2f}, {float(pb):.2f})                  {f(both, 5)}       {f(one, 5)}            {f(none, 5)}")
    print("      A failing site in this design has at most 21 hits, which rejects the alternative 1/5 at the 0.05 level;")
    print("      a split result is therefore 'one site rejects chance, the other rejects the alternative', never 'unclear'.")


if __name__ == "__main__":
    main()
