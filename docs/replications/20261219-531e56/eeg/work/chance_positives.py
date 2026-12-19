#!/usr/bin/env python3
"""
How many positives would chance alone produce in the pooled study (PMC7617195),
as a function of the false-positive rate per test, the number of tests per person
and the rule for repeats.

All inputs are copied from the pooled study and its appendix (locators in comments).
Nothing here is fitted. Run:  python3 -I chance_positives.py > chance_positives_output.txt
"""
from math import comb
from scipy.stats import fisher_exact, binom

# ---------------------------------------------------------------------------
# INPUTS
# Appendix Table S7 (EMS197475-supplement-supplement.pdf, p. 15): participants
# without observable command-following per site, and how many were positive on
# fMRI OR EEG (the appendix does not give EEG-only positives per site).
# Appendix Table S3 (p. 11): EEG paradigms listed per site.
SITES = [
    # name,            N_noCF, pos_any_modality, n_EEG_paradigms, fMRI paradigms listed in S3?
    ("Weill Cornell",   22, 10, 2, True),
    ("Columbia",        39,  6, 1, False),
    ("Mass. General",   15,  5, 1, True),
    ("Cambridge",       70, 26, 2, True),
    ("Liege",           52, 12, 4, True),
    ("Paris",           43,  1, 1, False),
]
# Appendix Table S8 (p. 16) and S10c (p. 18): EEG among those without observable command-following
EEG_N_NOCF, EEG_POS_NOCF = 180, 28
# Appendix Table S9 (p. 17) and S10c: EEG among those WITH observable command-following
EEG_N_CF, EEG_POS_CF = 80, 23
# Main text Table 2: EEG-only participants without command-following: 101, of whom 13 positive
EEGONLY_N, EEGONLY_POS = 101, 13
# Appendix Table S11b (p. 19): both fMRI and EEG, no observable command-following (N=79)
#               EEG-   EEG+
S11B = [[43, 10],   # fMRI-
        [21,  5]]   # fMRI+
# Appendix Table S11c: both fMRI and EEG, with observable command-following (N=43)
S11C = [[18, 9],
        [10, 6]]

ALPHAS = [0.01, 0.02, 0.05, 0.08, 0.10, 0.13]


def p_any(alpha, n_tests):
    """P(at least one positive among n independent null tests)."""
    return 1.0 - (1.0 - alpha) ** n_tests


def p_union(alpha, n_tests):
    """Upper bound valid under ANY dependence between tests (Boole)."""
    return min(1.0, alpha * n_tests)


def p_at_least(alpha, n_tests, r):
    """P(at least r positives among n independent null tests): a replication rule."""
    return sum(comb(n_tests, j) * alpha ** j * (1 - alpha) ** (n_tests - j) for j in range(r, n_tests + 1))


def breakeven_alpha(obs_frac, n_tests):
    """Per-test false-positive rate at which chance alone gives the observed fraction (independent tests, any-positive rule)."""
    return 1.0 - (1.0 - obs_frac) ** (1.0 / n_tests)


def upper_limit_zero(n, level=0.05):
    """Largest rate p for which observing 0 of n still has probability >= level: (1-p)^n = level."""
    return 1.0 - level ** (1.0 / n)


print("=" * 78)
print("A. Assumptions")
print("=" * 78)
print("""A1. 'alpha' is the probability that ONE test (one paradigm analysed once, in one
    session) is called positive when no response is possible.
A2. A person receives T = k * m tests: k paradigms per session (Table S3) times m sessions.
A3. Rule 'any': the person is positive if at least one of the T tests is positive.
    This is the pooled study's definition ('a positive response to at least one
    task-based fMRI and/or EEG paradigm', Methods/Analysis) combined with 'best
    performance' (Methods/Procedures; Discussion limitations).
A4. Independence between the T tests gives P = 1-(1-alpha)^T. Without independence
    the value lies between alpha (tests perfectly dependent) and min(1, T*alpha).
A5. Rule 'replicate r': positive only if at least r of the T tests are positive
    (independent tests).
A6. If p-values are valid and Benjamini-Hochberg at level q is applied across a
    person's T tests, then under the null for all T tests P(any positive) <= q.
A7. Per-site N is everyone without observable command-following (Table S7). The
    appendix does not say how many of them had EEG at the four sites that also
    list fMRI paradigms, so for those four sites the numbers are upper limits on
    what EEG chance positives could contribute. Columbia and Paris list no fMRI
    paradigm in Table S3, so for them N is taken to be the EEG-tested number.
""")

print("=" * 78)
print("B. P(person positive by chance) for T tests, three dependence cases")
print("=" * 78)
print(f"{'alpha':>6} {'T':>3} | {'dependent':>9} {'independent':>11} {'union bound':>11} | {'>=2 of T':>9}")
for a in ALPHAS:
    for T in (1, 2, 3, 4, 6, 8, 12):
        rep = p_at_least(a, T, 2) if T >= 2 else float('nan')
        print(f"{a:6.2f} {T:3d} | {a:9.3f} {p_any(a, T):11.3f} {p_union(a, T):11.3f} | {rep:9.4f}")
    print()

print("=" * 78)
print("C. Expected chance positives per site, rule 'any', independent tests")
print("   k = EEG paradigms per site from Table S3; m = sessions counted")
print("=" * 78)
for m in (1, 2, 3):
    print(f"\n--- m = {m} session(s) per person ---")
    hdr = f"{'site':<15}{'N':>4}{'k':>3}{'T':>3}{'obs(+fMRI or +EEG)':>20} |" + "".join(f"  a={a:.2f}" for a in ALPHAS)
    print(hdr)
    for name, n, obs, k, has_fmri in SITES:
        T = k * m
        row = f"{name:<15}{n:>4}{k:>3}{T:>3}{obs:>20} |" + "".join(f"{n * p_any(a, T):8.1f}" for a in ALPHAS)
        print(row + ("" if not has_fmri else "   (N includes fMRI-only people)"))
    tot = [sum(n * p_any(a, k * m) for _, n, _, k, _ in SITES) for a in ALPHAS]
    print(f"{'all six sites':<15}{241:>4}{'':>3}{'':>3}{60:>20} |" + "".join(f"{t:8.1f}" for t in tot))

print("\nPooled EEG, no observable command-following (Table S8): N=180, observed +EEG = 28")
print(f"{'T':>3} |" + "".join(f"  a={a:.2f}" for a in ALPHAS))
for T in (1, 2, 3, 4, 6, 8):
    print(f"{T:3d} |" + "".join(f"{EEG_N_NOCF * p_any(a, T):8.1f}" for a in ALPHAS))

print()
print("=" * 78)
print("D. Break-even per-test false-positive rate: the alpha at which chance alone")
print("   reproduces the observed proportion (independent tests, rule 'any')")
print("=" * 78)
print(f"{'group':<34}{'obs':>9} |" + "".join(f"   T={T}" for T in (1, 2, 3, 4, 6, 8)))
groups = [("Pooled EEG, no command-following", EEG_POS_NOCF, EEG_N_NOCF),
          ("Pooled EEG-only, no cmd-following", EEGONLY_POS, EEGONLY_N),
          ("Columbia (EEG only site)", 6, 39),
          ("Paris (EEG only site)", 1, 43)]
for label, x, n in groups:
    f = x / n
    print(f"{label:<34}{x:>4}/{n:<4} |" + "".join(f"{breakeven_alpha(f, T):7.3f}" for T in (1, 2, 3, 4, 6, 8)))

print()
print("=" * 78)
print("E. What can be derived about EEG by site from the appendix")
print("=" * 78)
cp_n, cp_pos = 39 + 43, 6 + 1
print(f"Columbia + Paris (EEG only, same method reference): {cp_pos}/{cp_n} = {cp_pos / cp_n:.3f}")
print(f"Other four sites, EEG-tested (180-82): {EEG_POS_NOCF - cp_pos}/{EEG_N_NOCF - cp_n} = {(EEG_POS_NOCF - cp_pos) / (EEG_N_NOCF - cp_n):.3f}")
print(f"  of which EEG-only (101-82): {EEGONLY_POS - cp_pos}/{EEGONLY_N - cp_n}; with fMRI as well: 15/79 (Table S11b: 10+5)")
odds, p = fisher_exact([[6, 33], [1, 42]])
print(f"Columbia 6/39 vs Paris 1/43, Fisher exact two-sided p = {p:.4f} (odds ratio {odds:.2f})")
odds, p = fisher_exact([[cp_pos, cp_n - cp_pos], [EEG_POS_NOCF - cp_pos, EEG_N_NOCF - cp_n - (EEG_POS_NOCF - cp_pos)]])
print(f"Columbia+Paris 7/82 vs other four sites 21/98, Fisher exact two-sided p = {p:.4f} (odds ratio {odds:.2f})")

print()
print("=" * 78)
print("F. Agreement between EEG and fMRI in the same people (Table S11)")
print("=" * 78)
for label, t in (("no observable command-following (S11b)", S11B), ("with observable command-following (S11c)", S11C)):
    n = sum(map(sum, t))
    fmri_pos = sum(t[1]); eeg_pos = t[0][1] + t[1][1]
    exp_both = fmri_pos * eeg_pos / n
    odds, p = fisher_exact(t)
    po = (t[0][0] + t[1][1]) / n
    pe = ((sum(t[0]) * (t[0][0] + t[1][0])) + (sum(t[1]) * eeg_pos)) / n ** 2
    kappa = (po - pe) / (1 - pe)
    print(f"{label}: N={n}, +fMRI={fmri_pos}, +EEG={eeg_pos}, both positive observed={t[1][1]}, "
          f"expected if independent={exp_both:.2f}")
    print(f"    P(+EEG | +fMRI) = {t[1][1]}/{fmri_pos} = {t[1][1] / fmri_pos:.3f};  P(+EEG | -fMRI) = {t[0][1]}/{sum(t[0])} = {t[0][1] / sum(t[0]):.3f}")
    print(f"    odds ratio {odds:.2f}, Fisher exact two-sided p = {p:.3f}, kappa recomputed = {kappa:.3f}")

print()
print("=" * 78)
print("G. EEG positives with versus without bedside command-following (Tables S8/S9/S10c)")
print("=" * 78)
odds, p = fisher_exact([[EEG_POS_CF, EEG_N_CF - EEG_POS_CF], [EEG_POS_NOCF, EEG_N_NOCF - EEG_POS_NOCF]])
print(f"with command-following {EEG_POS_CF}/{EEG_N_CF} = {EEG_POS_CF / EEG_N_CF:.3f}; "
      f"without {EEG_POS_NOCF}/{EEG_N_NOCF} = {EEG_POS_NOCF / EEG_N_NOCF:.3f}")
print(f"odds ratio {odds:.2f}, Fisher exact two-sided p = {p:.4f}")
print(f"EEG negative in people who DO follow commands at the bedside: {EEG_N_CF - EEG_POS_CF}/{EEG_N_CF} = {(EEG_N_CF - EEG_POS_CF) / EEG_N_CF:.3f}")

print()
print("=" * 78)
print("H. What a clean negative control of size n can and cannot exclude")
print("   (largest false-positive rate still compatible, at the 0.05 level, with 0 of n positive)")
print("=" * 78)
for label, n in (("Cruse 2012 PLoS One, healthy told not to follow, persons", 6),
                 ("Cruse 2012 PLoS One, same, comparisons (2 per person)", 12),
                 ("Lesenfants 2018 abstract, VS/UWS patients (not a certain negative control)", 10),
                 ("hypothetical control group", 20), ("hypothetical control group", 50), ("hypothetical control group", 100)):
    print(f"0 of {n:>3}: rate up to {upper_limit_zero(n):.3f} not excluded   [{label}]")

print()
print("=" * 78)
print("I. Plugging in the rates that were actually measured or simulated in opened sources")
print("=" * 78)
print("""Source values (per test):
  nominal                                              0.05
  Noirhomme 2014 Table 1, binomial test, LOO CV, random data            0.08-0.10
  Noirhomme 2014 Table 1, binomial test, 10x10-fold CV, random data     0.07
  Noirhomme 2014 Table 2, binomial test, linear SVM, LOO, 40 features   0.13
  Noirhomme 2014 Table 1/3, permutation test, random data               0.04-0.05
  Cruse 2012 PLoS One Table 2, healthy told not to follow               0/6 persons (upper limit 0.39)
""")
for label, a in (("nominal 0.05", 0.05), ("permutation, simulated 0.04", 0.04), ("binomial 10x10-fold, simulated 0.07", 0.07),
                 ("binomial LOO, simulated 0.08", 0.08), ("binomial LOO, simulated 0.10", 0.10), ("binomial SVM LOO, simulated 0.13", 0.13)):
    print(f"\nper-test rate {a:.2f}  [{label}]")
    print(f"  {'site':<15}{'N':>4}{'k':>3}{'obs':>5} | {'m=1':>7}{'m=2':>7}{'m=3':>7}   expected chance positives (rule any, independent)")
    for name, n, obs, k, has_fmri in SITES:
        print(f"  {name:<15}{n:>4}{k:>3}{obs:>5} | " + "".join(f"{n * p_any(a, k * m):7.1f}" for m in (1, 2, 3)))
    print(f"  {'pooled EEG':<15}{180:>4}{'':>3}{28:>5} | T=1:{180 * p_any(a, 1):5.1f}  T=2:{180 * p_any(a, 2):5.1f}  T=3:{180 * p_any(a, 3):5.1f}  T=4:{180 * p_any(a, 4):5.1f}")

print()
print("=" * 78)
print("J. Cruse 2011 cohort arithmetic (from Goldfine 2013 and Peterson 2015)")
print("=" * 78)
for a in (0.05, 0.08, 0.10, 0.13):
    print(f"16 patients, one test each, per-test rate {a:.2f}: expected positives {16 * a:.2f}; "
          f"P(at least 3 of 16) = {1 - binom.cdf(2, 16, a):.3f}; P(at least 1 of 16) = {1 - binom.cdf(0, 16, a):.3f}")
print(f"Goldfine 2013 quotes 0.0286 as the lowest possible p-value with 4 blocks: C(8,4) = {comb(8, 4)} ways to label 8 blocks 4/4; 2/70 = 1/35 = {1 / 35:.4f}")

print()
print("=" * 78)
print("K. The two EEG-only sites against a per-person chance rate (one test per person, T=1)")
print("=" * 78)
for name, x, n in (("Columbia", 6, 39), ("Paris", 1, 43)):
    for a in (0.05, 0.08, 0.10, 0.13):
        print(f"{name:<9} observed {x}/{n}; per-person rate {a:.2f}: expected {n * a:4.1f}; "
              f"P(X >= {x}) = {1 - binom.cdf(x - 1, n, a):.3f}; P(X <= {x}) = {binom.cdf(x, n, a):.3f}")

print()
print("=" * 78)
print("L. Expected chance EEG positives among the 180 EEG-tested participants without")
print("   command-following, using the per-site paradigm counts (rule 'any', independent)")
print("=" * 78)
print("""Known: Columbia 39 and Paris 43 (no fMRI paradigm in Table S3, so all taken as EEG-tested, k=1).
Unknown: how the other 98 EEG-tested people (180-82) split over Weill Cornell (<=22), Mass. General (<=15),
Cambridge (<=70) and Liege (<=52). The expectation is therefore bracketed: 'low' puts as many as
possible at the sites with the fewest tests per person, 'high' at the sites with the most.
Two readings of Table S3 are shown: (i) every listed paradigm is a separate test (k = 2,1,1,2,4,1);
(ii) 'Hand' and 'Toes' at Cambridge and Liege are ONE test (a hand-versus-toe classifier, as
Goldfine 2013 describes the Cruse 2011 analysis), giving k = 2,1,1,1,3,1.""")


def bracket(alpha, m, kmap):
    fixed = (39 + 43) * p_any(alpha, 1 * m)
    caps = [("Weill Cornell", 22), ("Mass. General", 15), ("Cambridge", 70), ("Liege", 52)]
    probs = sorted(((p_any(alpha, kmap[nm] * m), cap) for nm, cap in caps))
    out = []
    for order in (probs, probs[::-1]):
        left, tot = 98, 0.0
        for p, cap in order:
            take = min(cap, left)
            tot += take * p
            left -= take
        out.append(fixed + tot)
    return out


K_SEPARATE = {"Weill Cornell": 2, "Mass. General": 1, "Cambridge": 2, "Liege": 4}
K_HANDTOE1 = {"Weill Cornell": 2, "Mass. General": 1, "Cambridge": 1, "Liege": 3}
for label, kmap in (("(i) every listed paradigm a separate test", K_SEPARATE), ("(ii) hand-versus-toe counted as one test", K_HANDTOE1)):
    print(f"\n{label}; observed +EEG = 28 of 180")
    print(f"  {'alpha':>5} | {'m=1 low-high':>14} {'m=2 low-high':>14} {'m=3 low-high':>14}")
    for a in (0.02, 0.04, 0.05, 0.07, 0.08, 0.10, 0.13):
        cells = []
        for m in (1, 2, 3):
            lo, hi = bracket(a, m, kmap)
            cells.append(f"{lo:5.1f}-{hi:5.1f}")
        print(f"  {a:5.2f} | " + " ".join(f"{c:>14}" for c in cells))

print("\nTail probabilities for the pooled EEG count if every person had the same chance rate P:")
for P in (0.05, 0.0975, 0.10, 0.12, 0.143, 0.156, 0.185):
    print(f"  per-person chance rate {P:.3f}: expected {180 * P:5.1f}; P(X >= 28 of 180) = {1 - binom.cdf(27, 180, P):.4f}")

print()
print("=" * 78)
print("M. What each account predicts for a retest of the 28 EEG-positive people")
print("=" * 78)
print("""If a positive is a chance event with per-session probability P (same person, new session,
independent of the first), the expected number positive again is 28*P. If positives reflect a
stable ability detected with sensitivity S per session, it is 28*S. Sensitivity S in people who
do follow commands at the bedside was 23/80 = 0.29 in the pooled study (Table S10c), and
0.7-1.0 in healthy volunteers according to the pooled Methods.""")
for label, P in (("chance, P = 0.05", 0.05), ("chance, P = 0.10", 0.10), ("chance, P = 0.156 (the observed base rate)", 0.156),
                 ("ability, S = 0.29 (bedside followers in the pooled study)", 23 / 80), ("ability, S = 0.70", 0.70), ("ability, S = 1.00", 1.0)):
    print(f"  {label:<58}: expected repeat positives {28 * P:5.1f} of 28")
print("""Note: with S = 0.29 the 'ability' account predicts about 8 of 28, with chance at the base rate about 4 of 28;
a retest of 28 people separates these two only weakly. P(X >= 8 | n=28, p=0.156) = %.3f; P(X <= 4 | n=28, p=0.2875) = %.3f.""" %
      (1 - binom.cdf(7, 28, 0.156), binom.cdf(4, 28, 23 / 80)))

print()
print("=" * 78)
print("N. Rule used in the Columbia method papers (as described in Egbebike 2022): positive on")
print("   'at least one recording', Benjamini-Hochberg across a patient's recordings")
print("=" * 78)
print("""If each recording's permutation p-value is valid and recordings are independent, then with all m
recordings null, Benjamini-Hochberg at level q gives P(at least one recording called positive) <= q
for every m (under the global null, BH controls the familywise rate at q). Without the correction it
would be 1-(1-q)^m:""")
for m in (1, 2, 3, 4, 6):
    print(f"  m = {m}: with BH <= 0.050 ; without correction {p_any(0.05, m):.3f}")
print("""This protection holds only if the per-recording p-values are valid, i.e. if the labels are
exchangeable when no command is followed. Two things can break that and no label shuffle removes
them: (a) anything locked to the labels other than volition (the two spoken commands differ;
command-locked reflex movement or artefact); (b) dependence between epochs that the shuffle does
not respect. The opened text (Egbebike 2022) does not say which units were shuffled.""")

print()
print("=" * 78)
print("O. How the split of the 28 EEG positives into chance and non-chance depends on the")
print("   per-person chance rate (a two-class model; every input is from Table S10c)")
print("=" * 78)
print("""Model: a fraction pi of the 180 EEG-tested people without bedside command-following can follow
commands as well as the 80 EEG-tested people who do follow them at the bedside. People who can
follow are positive with probability S = 23/80 (the rate seen in bedside followers, which already
includes their chance positives); people who cannot are positive with the per-person chance rate P.
Then 28/180 = pi*S + (1-pi)*P, so pi = (28/180 - P)/(S - P).
Assumptions: the same S in both groups; the same P for everyone; P is per person, i.e. after all
paradigms, sessions and the 'best performance' rule.""")
S = 23 / 80
obs = 28 / 180
print(f"  {'P':>6} | {'pi':>6} {'able among 180':>15} {'chance positives among the 28':>30} {'other positives':>16}")
for P in (0.02, 0.05, 0.08, 0.10, 0.13, 0.15, obs):
    pi = (obs - P) / (S - P)
    chance = 180 * (1 - pi) * P
    print(f"  {P:6.3f} | {pi:6.3f} {180 * pi:15.1f} {chance:30.1f} {28 - chance:16.1f}")

print()
print("=" * 78)
print("P. What agreement between EEG and fMRI the two-class model predicts (N = 79, Table S11b)")
print("=" * 78)
print("""If the two tests are independent given the class, E[both positive] =
N * [P(E+)P(F+) + pi(1-pi)(S_E - a)(S_F - b)], with a, b the chance rates of EEG and fMRI.
First term from the observed margins (15/79 and 26/79) = 4.94. Observed both positive = 5.""")
base = 79 * (15 / 79) * (26 / 79)
for label, se, sf in (("sensitivities as in bedside followers (EEG 23/80, fMRI 26/75)", 23 / 80, 26 / 75),
                      ("sensitivities 0.70 for both (lower end of the healthy-volunteer range)", 0.70, 0.70)):
    print(f"\n  {label}; chance rates a = b = 0.05")
    for pi in (0.1, 0.2, 0.3, 0.5):
        extra = 79 * pi * (1 - pi) * (se - 0.05) * (sf - 0.05)
        print(f"    pi = {pi:.1f}: expected both positive = {base + extra:5.2f}")

print()
print("=" * 78)
print("Q. Exact one-sided binomial limits (0.05 level) for the per-person positive rate at the two EEG-only sites")
print("=" * 78)
from scipy.stats import beta
for name, x, n in (("Paris", 1, 43), ("Columbia", 6, 39)):
    up = beta.ppf(0.95, x + 1, n - x)
    lo = beta.ppf(0.05, x, n - x + 1) if x > 0 else 0.0
    print(f"  {name:<9} {x}/{n}: rate at most {up:.3f} (upper limit), at least {lo:.3f} (lower limit)")
print("""The per-person positive rate is the sum of chance positives and any real ones, so the upper limit
for Paris is also an upper limit on the per-person chance rate of the pipeline as run in Paris.""")

print()
print("=" * 78)
print("R. Two-by-two tables quoted in abstracts that bear on 'chance alone' (Fisher exact, two-sided)")
print("=" * 78)
for label, tab in (
    ("Claassen 2019 NEJM abstract: able to follow commands before discharge, 8 of 16 EEG-positive vs 23 of 88 EEG-negative", [[8, 8], [23, 65]]),
    ("Claassen 2019 NEJM abstract: GOS-E >= 4 at 12 months, 7 of 16 EEG-positive vs 12 of 84 EEG-negative", [[7, 9], [12, 72]]),
    ("Cruse 2012 Neurology abstract: EEG-positive, 5 of 15 traumatic vs 0 of 8 non-traumatic MCS patients", [[5, 10], [0, 8]]),
    ("Cruse 2011 Lancet abstract: EEG-positive, 2 of 5 traumatic vs 1 of 11 non-traumatic VS patients", [[2, 3], [1, 10]]),
):
    orr, p = fisher_exact(tab)
    print(f"  {label}\n      odds ratio {orr:.2f}, p = {p:.3f}")
print("""A chance-only account predicts no association of EEG positivity with later outcome or with cause of
injury. These tables are from abstracts only; the adjusted analyses of the papers were not opened.""")
