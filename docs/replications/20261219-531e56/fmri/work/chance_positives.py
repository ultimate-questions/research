#!/usr/bin/env python3
"""Chance-only positives in the pooled six-site study (PMC7617195), fMRI part.

Pure arithmetic from first principles; no data files are read.  Every input number is typed in below with the
place it was read from.  Run:  python3 -I chance_positives.py > chance_positives.out

MODEL (all assumptions are listed again in the output)
  a      = probability that ONE test (one paradigm, analysed once with the site's rule) is called positive in a
           person who produces no task-related response at all (per-test false-positive rate).
  k      = number of tests (paradigms) applied to one person in one session.
  m      = number of sessions that could have contributed a result.
  Rule "any positive" (the pooled study's definition of a positive: "a positive response to at least one
  task-based fMRI and/or EEG paradigm"), tests independent:
           p_person = 1 - (1 - a)^(k*m)
  Bounds without the independence assumption (same a for every test):
           a  <=  p_person  <=  min(1, k*m*a)      (perfect positive dependence ... mutually exclusive errors)
  Rule "first assessment only, one paradigm":       p_person = a
  Rule "must replicate in a second session" (same paradigm positive in both of two sessions, any of k
  paradigms):                                       p_person = 1 - (1 - a^2)^k
  Expected chance positives among n people = n * p_person; count ~ Binomial(n, p_person) if people are
  independent and exchangeable.
"""
from math import comb, sqrt

# ----------------------------------------------------------------------------------------------------------------
# INPUTS read from the pooled study (author manuscript PMC7617195 version 1 and its supplementary appendix)
# ----------------------------------------------------------------------------------------------------------------
# Supplementary Table S7 (appendix p. 15): participants without observable command-following, and how many of them
# were positive on fMRI or EEG.  Supplementary Table S3 (appendix p. 11): paradigms per site.
SITES = [
    # name,                n_noCF, positives(fMRI or EEG), fMRI paradigms (lo, hi), EEG paradigms
    ("Weill Cornell",        22,   10, (4, 5), 2),   # Hand (act,img), Tennis, Swim, Spatial navigation; EEG tennis, swim
    ("Mass. General",        15,    5, (1, 1), 1),   # Hand (img); EEG hand (img)
    ("Cambridge",            70,   26, (2, 3), 2),   # Tennis, Spatial navigation, Communication; EEG hand, toes
    ("Liege",                52,   12, (2, 2), 4),   # Tennis, Spatial navigation; EEG hand, toes, counting, colour
    ("Columbia (EEG only)",  39,    6, (0, 0), 1),
    ("Paris (EEG only)",     43,    1, (0, 0), 1),
]
# Supplementary Table S8 (p. 16) and Table S10b (p. 18): fMRI results pooled over sites.
FMRI_NOCF_N, FMRI_NOCF_POS = 140, 37      # no bedside command-following, assessed with fMRI: 37 positive
FMRI_CF_N, FMRI_CF_POS = 75, 26           # bedside command-following (MCS+/EMCS), assessed with fMRI: 26 positive
EEG_NOCF_N, EEG_NOCF_POS = 180, 28        # Table S10c
EEG_CF_N, EEG_CF_POS = 80, 23
# Supplementary Table S11b (p. 19): 79 people without bedside command-following who had both fMRI and EEG.
BOTH_N, F_ONLY, E_ONLY, F_AND_E = 79, 21, 10, 5     # fMRI+/EEG-, fMRI-/EEG+, fMRI+/EEG+

# Measured per-analysis positive rates on data with no task (see report for locators).  All are WHOLE-BRAIN
# "at least one significant cluster anywhere" rates, i.e. upper bounds for a rule that also requires the cluster
# to fall in a region of interest.  The four Olszowy values are my readings of Supplementary Figs 2 and 3
# (work/digitise_olszowy_*.out), not numbers printed in that paper.
MEASURED = [
    ("nominal level claimed by cluster/FWE correction",                              0.05),
    ("Olszowy 2019, Cambridge patients at rest, 30 s/30 s boxcar, FSL, 8 mm",        0.206),
    ("Olszowy 2019, same scans, SPM, 8 mm",                                          0.381),
    ("Olszowy 2019, same scans, FSL, 4 mm",                                          0.521),
    ("Olszowy 2019, same scans, SPM, 4 mm",                                          0.665),
]
ALPHAS = [0.01, 0.025, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50]


# ----------------------------------------------------------------------------------------------------------------
def p_any(a, tests):
    return 1.0 - (1.0 - a) ** tests

def p_replicate(a, k):
    return 1.0 - (1.0 - a * a) ** k

def binom_pmf(n, p, x):
    return comb(n, x) * p ** x * (1 - p) ** (n - x)

def binom_cdf(n, p, x):
    return sum(binom_pmf(n, p, i) for i in range(0, x + 1)) if x >= 0 else 0.0

def binom_quantile(n, p, q):
    c = 0.0
    for x in range(n + 1):
        c += binom_pmf(n, p, x)
        if c >= q - 1e-12:
            return x
    return n

def central_range(n, p):
    return binom_quantile(n, p, 0.025), binom_quantile(n, p, 0.975)

def upper_tail(n, p, x):
    """P(X >= x) for X ~ Binomial(n, p), summed directly so that very small values are not lost to rounding."""
    return sum(binom_pmf(n, p, i) for i in range(x, n + 1))

def alpha_needed(frac, tests):
    """Per-test rate a at which n*p_person equals the observed count, any-positive rule, independence."""
    return 1.0 - (1.0 - frac) ** (1.0 / tests)

def hypergeom_pmf(N, K, n, x):
    return comb(K, x) * comb(N - K, n - x) / comb(N, n)

def line(ch="-", w=112):
    print(ch * w)


# ----------------------------------------------------------------------------------------------------------------
print("CHANCE-ONLY POSITIVES: WHAT THE ARITHMETIC GIVES")
line("=")
print("""ASSUMPTIONS (each can be wrong; the output is conditional on them)
 A1  A person who produces no task-related response is called positive on one test with probability a
     (the per-test false-positive rate), the same for every person, paradigm and site unless stated.
 A2  Tests within a person are independent (bounds without A2 are printed in section 2).
 A3  Every person received every paradigm listed for the site in Table S3 (not reported in the pooled study).
 A4  A person counts as positive if any test is positive (pooled study, Methods: "a positive response to at
     least one task-based fMRI and/or EEG paradigm").
 A5  People are independent of each other, so counts are binomial.
 A6  The per-site denominators of Table S7 are used as if all of them had fMRI; the pooled study does not
     give per-site numbers assessed with fMRI (only the total, 140 of 241).  Table S7 numerators count fMRI OR
     EEG positives, so they are not fMRI-only counts.
 None of A1-A6 says anything about whether any observed positive IS a chance positive.""")

# --- Section 1 -------------------------------------------------------------------------------------------------
print()
line("=")
print("1. Per-person chance-positive probability, any-positive rule, independent tests:  1-(1-a)^tests")
line()
tests_list = [1, 2, 3, 4, 5, 6, 8, 10, 12]
print("per-test a | tests: " + "".join(f"{t:>8d}" for t in tests_list))
for a in ALPHAS:
    print(f"   {a:5.3f}   |        " + "".join(f"{p_any(a, t):8.3f}" for t in tests_list))

# --- Section 2 -------------------------------------------------------------------------------------------------
print()
line("=")
print("2. The same without independence: lower bound a (perfect dependence), upper bound min(1, tests*a)")
line()
print("per-test a | tests:   " + "".join(f"{t:>16d}" for t in [2, 3, 5]))
for a in [0.05, 0.10, 0.20]:
    print(f"   {a:5.3f}   |          " + "".join(
        f"  {a:5.3f} .. {min(1.0, t * a):5.3f}" for t in [2, 3, 5]))

# --- Section 3 -------------------------------------------------------------------------------------------------
print()
line("=")
print("3. Rules for repeated sessions (k paradigms per session, m sessions), per-person chance-positive probability")
line()
print("   rule                                                   formula")
print("   R1 first session only, any of k paradigms               1-(1-a)^k")
print("   R2 best of m sessions, any of k paradigms               1-(1-a)^(k*m)")
print("   R3 same paradigm positive in both of 2 sessions         1-(1-a^2)^k")
print()
print("    a     k |   R1     R2(m=2)  R2(m=3)   R3")
for a in [0.05, 0.10, 0.20, 0.38]:
    for k in [1, 2, 3, 5]:
        print(f"  {a:5.3f}  {k:2d} | {p_any(a, k):6.3f}  {p_any(a, 2 * k):6.3f}   {p_any(a, 3 * k):6.3f}   "
              f"{p_replicate(a, k):6.3f}")

# --- Section 4 -------------------------------------------------------------------------------------------------
print()
line("=")
print("4. Multiplicity inside one paradigm: nominal arithmetic for a rule 'FWE p<0.05 inside each of r regions,")
print("   any region counts' (the rule written in Fernandez-Espejo 2014 for tennis r=4 and navigation r=6).")
print("   If each regional test holds its nominal 5%, the per-paradigm rate is between 0.05 and min(1, 0.05*r),")
print("   and 1-0.95^r if regional tests are independent.")
line()
for label, r in [("tennis, 4 regions", 4), ("navigation, 6 regions", 6), ("both paradigms, 10 regional tests", 10)]:
    print(f"   {label:36s} independent: {p_any(0.05, r):5.3f}   bounds: 0.050 .. {min(1.0, 0.05 * r):5.3f}")

# --- Section 5 -------------------------------------------------------------------------------------------------
print()
line("=")
print("5. Expected chance positives per site (fMRI tests only), any-positive rule, first session only.")
print("   n = participants without bedside command-following (Table S7); 'obs' = positives on fMRI OR EEG.")
print("   Each cell: expected count [central 95% binomial range].")
line()
for name, n, obs, (klo, khi), keeg in SITES:
    if khi == 0:
        print(f"{name}: no fMRI paradigm listed (Table S3); n={n}, observed positives (EEG) {obs}.")
        continue
    for k in sorted(set([klo, khi])):
        print(f"{name}: n={n}, observed positives (fMRI or EEG) {obs} ({obs / n:.0%}); fMRI paradigms assumed k={k}")
        cells = []
        for a in ALPHAS:
            p = p_any(a, k)
            lo, hi = central_range(n, p)
            cells.append(f"a={a:5.3f}: {n * p:5.1f} [{lo:2d}-{hi:2d}]")
        for i in range(0, len(cells), 3):
            print("     " + "   ".join(cells[i:i + 3]))
        print(f"     per-test a at which the expected chance count equals the observed count: "
              f"{alpha_needed(obs / n, k):.3f}")

print()
print("5b. Per-test rate at which chance alone would give each site's observed count (fMRI or EEG positives) if every")
print("    listed fMRI and EEG paradigm were a test with one common rate (EEG rates were not reviewed here):")
for name, n, obs, (klo, khi), keeg in SITES:
    ts = sorted(set([klo + keeg, khi + keeg]))
    print(f"     {name:22s} tests per person {' or '.join(str(t) for t in ts):7s}: a = "
          + " or ".join(f"{alpha_needed(obs / n, t):.3f}" for t in ts))

# --- Section 6 -------------------------------------------------------------------------------------------------
print()
line("=")
print("6. Pooled fMRI result among people without bedside command-following: 37 positive of 140 (Table S8).")
line()
frac = FMRI_NOCF_POS / FMRI_NOCF_N
print(f"   observed proportion positive: {frac:.3f}")
print("   per-test a at which chance alone gives that proportion in expectation, by number of tests per person:")
for t in [1, 2, 3, 4, 5, 6, 10]:
    print(f"      tests={t:2d}: a = {alpha_needed(frac, t):.3f}")
print()
print("   Expected chance positives of 140, with a common number of tests per person, [central 95% range],")
print("   and P(count >= 37) under the chance-only model:")
print("     a      tests=1                 tests=2                 tests=3                 tests=4")
for a in ALPHAS:
    row = f"   {a:5.3f} "
    for t in [1, 2, 3, 4]:
        p = p_any(a, t)
        lo, hi = central_range(FMRI_NOCF_N, p)
        row += f"  {FMRI_NOCF_N * p:5.1f} [{lo:3d}-{hi:3d}] {upper_tail(FMRI_NOCF_N, p, FMRI_NOCF_POS):7.1e}"
    print(row)
print()
print("   Site-weighted version.  Extra assumption A7: the 140 fMRI-assessed people are spread over the four fMRI")
print("   sites in proportion to their Table S7 denominators (22, 15, 70, 52; sum 159).  k per site as in Table S3.")
fsites = [(n, klo, khi) for (_, n, _, (klo, khi), _) in SITES if khi > 0]
tot = sum(n for n, _, _ in fsites)
print("     a      expected of 140 (k low)   (k high)")
for a in ALPHAS:
    elo = sum(n * FMRI_NOCF_N / tot * p_any(a, klo) for n, klo, khi in fsites)
    ehi = sum(n * FMRI_NOCF_N / tot * p_any(a, khi) for n, klo, khi in fsites)
    print(f"   {a:5.3f}        {elo:6.1f}              {ehi:6.1f}")

# --- Section 7 -------------------------------------------------------------------------------------------------
print()
line("=")
print("7. Putting in measured rates.  WARNING: every measured rate found is a whole-brain rate ('at least one")
print("   significant cluster anywhere'), an upper bound for a rule that also requires the cluster to lie in a")
print("   region of interest.  f = unmeasured fraction of whole-brain false positives that would also satisfy the")
print("   site's region-of-interest rule; f is a scenario setting, not an estimate.  a = f * whole-brain rate.")
line()
for label, rate in MEASURED:
    print(f"   {label}: whole-brain rate {rate:.3f}")
    print("        f     a_eff | per-person, tests=1  2      3      4      5   | expected of 140 fMRI-assessed "
          "(site-weighted, k low / k high)")
    for f in ([1.0] if rate == 0.05 else [1.0, 0.5, 0.25, 0.10]):
        a = f * rate
        elo = sum(n * FMRI_NOCF_N / tot * p_any(a, klo) for n, klo, khi in fsites)
        ehi = sum(n * FMRI_NOCF_N / tot * p_any(a, khi) for n, klo, khi in fsites)
        print(f"      {f:4.2f}   {a:5.3f} |           " + " ".join(f"{p_any(a, t):6.3f}" for t in [1, 2, 3, 4, 5])
              + f" |   {elo:5.1f} / {ehi:5.1f}     (observed 37)")
    print()
print("   Per site, measured whole-brain rates taken at face value (f = 1) and at f = 0.25, k from Table S3:")
print("   site                 n   obs(fMRI or EEG) | expected chance fMRI positives, k low .. k high")
for name, n, obs, (klo, khi), keeg in SITES:
    if khi == 0:
        continue
    for label, rate in MEASURED:
        for f in ([1.0] if rate == 0.05 else [1.0, 0.25]):
            a = f * rate
            print(f"   {name:18s} {n:3d}   {obs:3d}   | a={a:5.3f} ({label[:42]:42s} f={f:4.2f}): "
                  f"{n * p_any(a, klo):5.1f} .. {n * p_any(a, khi):5.1f}")

# --- Section 8 -------------------------------------------------------------------------------------------------
print()
line("=")
print("8. Internal check from the pooled study's own tables: positives in people who DO follow commands at the")
print("   bedside versus people who do not.")
line()
p0, p1 = FMRI_NOCF_POS / FMRI_NOCF_N, FMRI_CF_POS / FMRI_CF_N
se = sqrt(p0 * (1 - p0) / FMRI_NOCF_N + p1 * (1 - p1) / FMRI_CF_N)
print(f"   fMRI positive, bedside command-following present: {FMRI_CF_POS}/{FMRI_CF_N} = {p1:.3f}")
print(f"   fMRI positive, bedside command-following absent : {FMRI_NOCF_POS}/{FMRI_NOCF_N} = {p0:.3f}")
print(f"   difference {p1 - p0:+.3f}, Wald 95% interval {p1 - p0 - 1.96 * se:+.3f} to {p1 - p0 + 1.96 * se:+.3f}")
# Fisher exact, two-sided, by enumeration
N = FMRI_NOCF_N + FMRI_CF_N; K = FMRI_NOCF_POS + FMRI_CF_POS; n1 = FMRI_CF_N
pobs = hypergeom_pmf(N, K, n1, FMRI_CF_POS)
pf = sum(hypergeom_pmf(N, K, n1, x) for x in range(max(0, n1 - (N - K)), min(K, n1) + 1)
         if hypergeom_pmf(N, K, n1, x) <= pobs * (1 + 1e-9))
print(f"   Fisher exact two-sided p for equal proportions: {pf:.3f}")
print("""
   Mixture identity.  Let c = per-person chance-positive probability, s = per-person probability that someone
   who really follows the command is called positive, and q = fraction of the bedside-unresponsive group who
   really follow the command covertly.  If s is the same in covert and overt followers (assumption A8) and all
   bedside followers follow the command in the scanner (A9):
        P(+ | bedside followers)   = s
        P(+ | bedside unresponsive) = q*s + (1-q)*c        =>   q = (p0 - c) / (p1 - c)
   so the observed pair (p0, p1) fixes q once c is chosen:""")
print("        c (per person)    implied q (fraction of bedside-unresponsive who are covert followers)")
for c in [0.0, 0.05, 0.10, 0.15, 0.20, 0.25, p0]:
    q = (p0 - c) / (p1 - c)
    print(f"          {c:5.3f}             {q:5.2f}")
pe0, pe1 = EEG_NOCF_POS / EEG_NOCF_N, EEG_CF_POS / EEG_CF_N
print(f"   (Same identity for EEG, outside this report's assignment: {EEG_NOCF_POS}/{EEG_NOCF_N} = {pe0:.3f} versus "
      f"{EEG_CF_POS}/{EEG_CF_N} = {pe1:.3f};")
print("    implied q at c = 0, 0.05, 0.10: " + ", ".join(f"{(pe0 - c) / (pe1 - c):.2f}" for c in [0.0, 0.05, 0.10]) + ")")

# --- Section 9 -------------------------------------------------------------------------------------------------
print()
line("=")
print("9. Agreement between fMRI and EEG in the 79 bedside-unresponsive people who had both (Table S11b).")
line()
fpos, epos = F_ONLY + F_AND_E, E_ONLY + F_AND_E
exp_ind = fpos * epos / BOTH_N
print(f"   fMRI positive {fpos}/79, EEG positive {epos}/79, both positive {F_AND_E}.")
print(f"   Expected both-positive if the two results are independent across people: {fpos}*{epos}/79 = {exp_ind:.2f}")
lo = max(0, fpos + epos - BOTH_N); hi = min(fpos, epos)
pm = {x: hypergeom_pmf(BOTH_N, fpos, epos, x) for x in range(lo, hi + 1)}
print(f"   With margins fixed (hypergeometric): P(both >= {F_AND_E}) = {sum(v for x, v in pm.items() if x >= F_AND_E):.2f}, "
      f"P(both <= {F_AND_E}) = {sum(v for x, v in pm.items() if x <= F_AND_E):.2f}")
c = 0.0; q025 = q975 = None
for x in range(lo, hi + 1):
    c += pm[x]
    if q025 is None and c >= 0.025: q025 = x
    if q975 is None and c >= 0.975: q975 = x
print(f"   Central 95% range of the both-positive count under independence: {q025} to {q975}")
print("""
   What a 'subgroup' account predicts.  Suppose a fraction q of these 79 people follow commands covertly; such a
   person is positive on fMRI with probability sf and on EEG with probability se, independently given the
   person's state; everyone else is positive only by chance, with per-person probabilities cf and ce.  Then
        P(f+) = q*sf + (1-q)*cf,   P(e+) = q*se + (1-q)*ce,   P(both) = q*sf*se + (1-q)*cf*ce.
   Solving sf, se from the observed margins gives the expected both-positive count for each q, cf, ce:""")
print("       q     cf     ce  |   sf     se   | expected both-positive of 79 [central 95% binomial range]  (observed 5)")
for cf, ce in [(0.0, 0.0), (0.05, 0.05), (0.15, 0.10), (0.25, 0.15)]:
    for q in [0.35, 0.50, 0.75, 1.00]:
        pf_, pe_ = fpos / BOTH_N, epos / BOTH_N
        sf = (pf_ - (1 - q) * cf) / q
        se_ = (pe_ - (1 - q) * ce) / q
        if not (0 <= sf <= 1 and 0 <= se_ <= 1):
            print(f"     {q:4.2f}  {cf:5.2f}  {ce:5.2f} |  (not possible: needs a detection probability outside 0..1)")
            continue
        pb = q * sf * se_ + (1 - q) * cf * ce
        eb = BOTH_N * pb
        lo2, hi2 = central_range(BOTH_N, pb)
        print(f"     {q:4.2f}  {cf:5.2f}  {ce:5.2f} | {sf:5.2f}  {se_:5.2f} |   {eb:5.1f}  [{lo2}-{hi2}]")
print("   Pure chance on both modalities (q = 0) gives the independence value above.")

# --- Section 10 ------------------------------------------------------------------------------------------------
print()
line("=")
print("10. Small within-person agreement tables found in the method papers and their companions.")
line()
def agree(label, N, a_pos, b_pos, both):
    e = a_pos * b_pos / N
    lo_, hi_ = max(0, a_pos + b_pos - N), min(a_pos, b_pos)
    up = sum(hypergeom_pmf(N, a_pos, b_pos, x) for x in range(both, hi_ + 1))
    dn = sum(hypergeom_pmf(N, a_pos, b_pos, x) for x in range(lo_, both + 1))
    print(f"   {label}\n      N={N}, first positive {a_pos}, second positive {b_pos}, both positive {both}; "
          f"expected both if independent {e:.2f}; P(>= obs) {up:.2f}, P(<= obs) {dn:.2f}")
agree("Luppi 2021 Table 1, patients: tennis vs navigation (same visit)", 21, 6, 5, 3)
agree("Bodien 2017 Table S4, patients: hand squeeze vs tennis (same session)", 10, 3, 2, 0)
agree("Bodien 2017 Table S2, healthy volunteers: hand squeeze vs tennis (same session)", 10, 7, 9, 6)
agree("Jain 2023 Table 1, patients with two or more fMRI visits: first vs later visit", 5, 1, 1, 0)
agree("Fernandez-Espejo 2014 Table 1, healthy volunteers, tennis any region: 3T session vs 1.5T session (1 run)",
      14, 12, 12, 11)
agree("Fernandez-Espejo 2014 Table 1, healthy volunteers, tennis SMA only: 3T session vs 1.5T session (1 run)",
      14, 12, 10, 9)

# --- Section 11 ------------------------------------------------------------------------------------------------
print()
line("=")
print("11. The same arithmetic for the original cohorts behind the method papers (first session, any-positive rule")
print("    over the stated number of paradigms, independence).  'rule known' says whether the any-positive rule")
print("    was read in the paper itself; where it was not, the line is a conditional calculation only.")
line()
COHORTS = [
    # label, n, observed positives, paradigms, rule known?
    ("Monti 2010 abstract: all patients, 2 imagery tasks (rule NOT opened)",             54, 5, 2, "no"),
    ("Luppi 2021 Table 1: all patients, tennis or navigation",                            21, 8, 2, "yes"),
    ("Luppi 2021 Table 1: unresponsive wakefulness syndrome only",                        10, 2, 2, "yes"),
    ("Bodien 2017 Table S4: patients without bedside command-following, hand or tennis",   7, 3, 2, "yes"),
    ("Jain 2023 Table 1: VS or MCS-minus patients with fMRI at first visit (paradigms n/k)", 9, 3, 4, "no"),
]
for label, n, obs, k, known in COHORTS:
    print(f"   {label}")
    print(f"      n={n}, observed positive {obs}, paradigms assumed {k}, any-positive rule read in the paper: {known}")
    cells = []
    for a in [0.05, 0.10, 0.206, 0.381]:
        pp = p_any(a, k)
        lo_, hi_ = central_range(n, pp)
        cells.append(f"a={a:5.3f}: {n * pp:4.1f} [{lo_}-{hi_}]")
    print("      expected chance positives [central 95% range]:  " + "   ".join(cells))
    extra = (f"      (if instead BOTH of 2 tasks had to be positive at a=0.05: {n * 0.05 ** 2:.2f} expected)"
             if k == 2 else "")
    print(f"      per-test a at which expected chance count equals observed: {alpha_needed(obs / n, k):.3f}" + extra)

print()
print("End of output.")
