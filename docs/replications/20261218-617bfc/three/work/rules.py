"""Two-site decision rules and two independent exact evaluators.

A rule is a set of outcomes (x1, x2) = (hits at site 1, hits at site 2) that
count as "replicated".  It is stored as a boolean region R[x1][x2].

Evaluator A: for each x1 take the binomial weight (binomial coefficients,
             lib_a) times the closed-form upper tail at site 2 from the first
             accepted x2 (requires the region to be monotone in x2).
Evaluator B: brute-force sum over every accepted cell of the grid, with the
             two marginal distributions built by trial-by-trial convolution
             (lib_b).  No tail function, no binomial coefficient.
"""
from fractions import Fraction as F

import lib_a as A
import lib_b as B

P0, P1 = F(1, 10), F(1, 5)
ALPHA, POWER = F(1, 20), F(9, 10)


# ----------------------------------------------------------------------------- evaluators
def prob_A(n1, n2, pa, pb, region):
    pm = A.pmf(n1, pa)
    tot = F(0)
    for x1 in range(n1 + 1):
        row = region[x1]
        m = n2 + 1
        for x2 in range(n2 + 1):
            if row[x2]:
                m = x2
                break
        # monotone check
        assert all(row[x2] for x2 in range(m, n2 + 1)), "region not monotone in x2"
        if m <= n2:
            tot += pm[x1] * A.sf(n2, m, pb)
    return tot


def prob_B(n1, n2, pa, pb, region):
    pa, pb = F(pa), F(pb)
    B._ensure(n1, pa.numerator, pa.denominator)
    B._ensure(n2, pb.numerator, pb.denominator)
    v1 = B._dist(n1, pa.numerator, pa.denominator)
    v2 = B._dist(n2, pb.numerator, pb.denominator)
    tot = 0
    for x1 in range(n1 + 1):
        row = region[x1]
        s = 0
        for x2 in range(n2 + 1):
            if row[x2]:
                s += v2[x2]
        tot += v1[x1] * s
    return F(tot, pa.denominator ** n1 * pb.denominator ** n2)


def prob(n1, n2, pa, pb, region):
    """Exact probability of the region; evaluators A and B must agree exactly."""
    a = prob_A(n1, n2, pa, pb, region)
    b = prob_B(n1, n2, pa, pb, region)
    assert a == b, "evaluators A and B disagree"
    return a


# ----------------------------------------------------------------------------- regions
def region_and(n1, n2, c1, c2):
    return [[(x1 >= c1 and x2 >= c2) for x2 in range(n2 + 1)] for x1 in range(n1 + 1)]


def region_or(n1, n2, c1, c2):
    return [[(x1 >= c1 or x2 >= c2) for x2 in range(n2 + 1)] for x1 in range(n1 + 1)]


def region_pooled(n1, n2, C):
    return [[(x1 + x2 >= C) for x2 in range(n2 + 1)] for x1 in range(n1 + 1)]


def region_pooled_min(n1, n2, C, k1, k2):
    return [[(x1 + x2 >= C and x1 >= k1 and x2 >= k2) for x2 in range(n2 + 1)] for x1 in range(n1 + 1)]


def pvals(n, p0=P0):
    """Exact one-sided p-values P(X >= x | p0) for x = 0..n."""
    return [A.sf(n, x, p0) for x in range(n + 1)]


def region_fisher(n1, n2, kappa):
    """Fisher combination: replicated when p1 * p2 <= kappa."""
    pv1, pv2 = pvals(n1), pvals(n2)
    return [[(pv1[x1] * pv2[x2] <= kappa) for x2 in range(n2 + 1)] for x1 in range(n1 + 1)]


def region_stouffer(n1, n2, zcrit):
    from scipy import stats
    import math
    z1 = [stats.norm.isf(float(p)) if p < 1 else -math.inf for p in pvals(n1)]
    z2 = [stats.norm.isf(float(p)) if p < 1 else -math.inf for p in pvals(n2)]
    w1, w2 = math.sqrt(n1 / (n1 + n2)), math.sqrt(n2 / (n1 + n2))
    return [[(w1 * z1[x1] + w2 * z2[x2] >= zcrit) for x2 in range(n2 + 1)] for x1 in range(n1 + 1)]


def not_sig_lower(n1, n2, x1, x2, level=F(1, 40)):
    """True when site 2 is NOT significantly lower than site 1 by the exact
    conditional (Fisher / hypergeometric) one-sided test at `level`.
    p = P(X2 <= x2 | X1 + X2 = x1 + x2) under equal rates."""
    from math import comb
    s = x1 + x2
    lo, hi = max(0, s - n1), min(n2, s)
    num = sum(comb(n2, j) * comb(n1, s - j) for j in range(lo, x2 + 1))
    den = comb(n1 + n2, s)
    return F(num, den) > level


def region_consistency(n1, n2, c1, level=F(1, 40)):
    """Site 1 passes its own test; site 2 only has to be 'not significantly
    lower' than site 1 (a weak, estimate-compatibility reading)."""
    return [[(x1 >= c1 and not_sig_lower(n1, n2, x1, x2, level)) for x2 in range(n2 + 1)] for x1 in range(n1 + 1)]


# ----------------------------------------------------------------------------- fixed designs
# These constants are DERIVED by s1_single_site.py and s2_two_site.py, which
# assert that their searches reproduce them.  Later scripts import them.
N_FIRST, C_FIRST = 109, 17      # single site, smallest n meeting 0.05 / 0.90
N_STABLE, C_STABLE = 121, 19    # single site, smallest n from which always met

# two-site readings (per-site n, cutoff); see s2_two_site.py for the derivation
B_N, B_C, B_NS, B_CS = 75, 10, 88, 12          # both pass, joint size <= .05 at global null
C_N, C_C, C_NS, C_CS = 135, 20, 147, 22        # both pass, each site <= .05, joint power >= .90
K_N, K_C, K_NS, K_CS = 135, 20, 147, 22        # both pass, each site size <= .05 and power >= .95
D_N, D_C, D_NS, D_CS = 71, 13, 82, 15          # at least one passes, Sidak-calibrated
E_N, E_C, E_NS, E_CS = 55, 17, 61, 19          # pooled total at .05 (cutoff on the total)
E2_N, E2_C, E2_NS, E2_CS = 102, 34, 108, 36    # pooled total at .0025
F_N, F_NS = 62, 65                             # Fisher, chi-square reference
FX_N, FX_NS = 57, 57                           # Fisher, exactly calibrated
FX_PAIR = (9, 9)                               # threshold = p-value product at this outcome pair (n = 57)
G_N, G_NS = 61, 64                             # Stouffer
H_N, H_C, H_K, H_NS, H_CS, H_KS = 56, 17, 6, 62, 19, 7   # pooled + each site above chance
I2_N, I2_R, I2_C = 55, 4, 17                        # site 1 as stage 1 with futility stop, pooled final test


def fisher_kappa():
    """exp(-q/2) with q the 0.95 quantile of chi-square(4): solves k(1 - ln k) = 0.05."""
    import mpmath as mp
    mp.mp.dps = 60
    k = mp.findroot(lambda t: t * (1 - mp.log(t)) - mp.mpf('0.05'), mp.mpf('0.0087'))
    return F(mp.nstr(k, 45))


def standard_rules():
    """(id, short description, n1, n2, region) for every calibrated or commonly meant reading."""
    from scipy import stats
    kap = fisher_kappa()
    zc = stats.norm.isf(0.05)
    out = []
    n, c = N_FIRST, C_FIRST
    out.append(("A1", "both pass, 109/site, c=17", n, n, region_and(n, n, c, c)))
    out.append(("A2", "either passes, 109/site, c=17", n, n, region_or(n, n, c, c)))
    out.append(("B", "both pass, 75/site, c=10", B_N, B_N, region_and(B_N, B_N, B_C, B_C)))
    out.append(("C=K", "both pass, 135/site, c=20", K_N, K_N, region_and(K_N, K_N, K_C, K_C)))
    out.append(("K'", "both pass, 147/site, c=22", K_NS, K_NS, region_and(K_NS, K_NS, K_CS, K_CS)))
    out.append(("D", "either passes, 71/site, c=13", D_N, D_N, region_or(D_N, D_N, D_C, D_C)))
    out.append(("E", "pooled, 55/site, total>=17", E_N, E_N, region_pooled(E_N, E_N, E_C)))
    out.append(("E'", "pooled, 61/site, total>=19", E_NS, E_NS, region_pooled(E_NS, E_NS, E_CS)))
    out.append(("E2", "pooled at .0025, 102/site, total>=34", E2_N, E2_N, region_pooled(E2_N, E2_N, E2_C)))
    out.append(("F", "Fisher chi2, 62/site", F_N, F_N, region_fisher(F_N, F_N, kap)))
    thr = A.sf(FX_N, FX_PAIR[0], P0) * A.sf(FX_N, FX_PAIR[1], P0)
    out.append(("Fx", "Fisher exact-calibrated, 57/site", FX_N, FX_N, region_fisher(FX_N, FX_N, thr)))
    out.append(("G", "Stouffer, 61/site", G_N, G_N, region_stouffer(G_N, G_N, zc)))
    out.append(("H", "pooled + each above chance, 56/site", H_N, H_N, region_pooled_min(H_N, H_N, H_C, H_K, H_K)))
    out.append(("I2", "two-stage pooled, 55/site, x1>4", I2_N, I2_N, region_pooled_min(I2_N, I2_N, I2_C, I2_R + 1, 0)))
    out.append(("J", "site 1 passes, site 2 compatible, 109/site", n, n, region_consistency(n, n, c)))
    out.append(("J'", "site 1 passes, site 2 compatible, 147/site", K_NS, K_NS, region_consistency(K_NS, K_NS, K_CS)))
    return out
