#!/usr/bin/env python3
"""Recompute counts, percentages, intervals and tests from the counts printed in the main text of
PMC7617195 (version PMC7617195.2, manuscript NIHMS2018757), Tables 1-3, Figure 1 legend, Abstract and Results.
All input numbers are transcribed from work/article_text.txt (derived from src/PMC7617195_oai_pmc.xml).
No number here comes from the supplementary appendix, which could not be obtained.
Run: python3 -I recompute.py > recompute_output.txt"""
import math
from fractions import Fraction
import numpy as np
from scipy import stats

def half_up(x, nd=0):
    q = 10**nd
    return math.floor(x*q + 0.5)/q

def score_interval(k, n, z=1.959963984540054):
    p = k/n; d = 1 + z*z/n
    c = (p + z*z/(2*n))/d
    h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/d
    return c-h, c+h

def exact_interval(k, n, a=0.05):
    lo = 0.0 if k == 0 else stats.beta.ppf(a/2, k, n-k+1)
    hi = 1.0 if k == n else stats.beta.ppf(1-a/2, k+1, n-k)
    return lo, hi

def show_prop(label, k, n, reported=None):
    p = 100*k/n
    w = score_interval(k, n); c = exact_interval(k, n)
    flag = ''
    if reported is not None:
        ok = (half_up(p) == reported) or (round(p) == reported)
        flag = '  reported %s%% -> %s' % (reported, 'OK' if ok else 'MISMATCH (recomputed %.1f%%)' % p)
    print('  %-58s %3d/%-3d = %5.1f%%  score95 %4.1f-%4.1f  exact95 %4.1f-%4.1f%s' % (label, k, n, p, 100*w[0], 100*w[1], 100*c[0], 100*c[1], flag))

print('='*110)
print('A. PARTICIPANT FLOW (Results > Participants p1; Fig. 1 legend)')
print('='*110)
db = 478
excl = {'no CRS-R score': 61, 'no task-based fMRI or EEG data': 43, 'uninterpretable fMRI/EEG': 16, 'CRS-R >7 days from fMRI/EEG': 5}
print('  database total', db, '| exclusions', excl, '| sum of exclusions', sum(excl.values()), '(reported 125)')
print('  included = %d - %d = %d (reported 353)' % (db, sum(excl.values()), db - sum(excl.values())))
print('  excluded share of database: %.1f%%; uninterpretable among those with CRS-R and imaging data (16/(353+16+5)) = %.1f%%' % (100*125/478, 100*16/374))

print()
print('='*110)
print('B. TABLE 1 (N = 353): recomputed percentages vs reported')
print('='*110)
N = 353
t1 = [('Male', 226, 64), ('Female', 125, 35), ('Sex missing', 2, 1), ('CRS-R <28 days after injury', 90, 25),
      ('Brain trauma', 176, 50), ('Cardiac arrest or hypoxia', 57, 16), ('SAH, IVH, ICH, or stroke', 65, 18), ('Other', 55, 16),
      ('Coma or vegetative state', 140, 40), ('Minimally conscious state-minus', 101, 29), ('Minimally conscious state-plus', 77, 22), ('Emerged from MCS', 35, 10)]
for lab, k, rep in t1: show_prop(lab, k, N, rep)
print('  sums: sex', 226+125+2, '| etiology', 176+57+65+55, '| diagnosis', 140+101+77+35)
print('  Results > Participants p2 / Abstract: fMRI any 215, EEG any 260, both 122, single 231')
show_prop('at least one fMRI', 215, N, 61); show_prop('at least one EEG', 260, N, 74); show_prop('both fMRI and EEG', 122, N, 35); show_prop('fMRI only or EEG only', 231, N, 65)
print('  inclusion-exclusion: fMRI-any + EEG-any - both = %d (should be 353); single = 353 - 122 = %d' % (215+260-122, 353-122))

print()
print('='*110)
print('C. TABLE 2 (no observable response to commands, N = 241; responders 60; non-responders 181)')
print('='*110)
# rows: label, total, resp, nonresp, reported pct (total, resp, nonresp) using column denominators
T2 = [('Coma or vegetative state', 140, 28, 112, (58, 47, 62)), ('MCS-minus', 101, 32, 69, (42, 53, 38)),
      ('fMRI only', 61, 11, 50, (25, 18, 28)), ('EEG only', 101, 13, 88, (42, 22, 49)), ('fMRI and EEG', 79, 36, 43, (33, 60, 24)),
      ('Male', 146, 39, 107, (61, 65, 59)), ('Female', 93, 21, 72, (39, 35, 40)), ('Sex missing', 2, 0, 2, (1, 0, 1)),
      ('CRS-R <28 days', 72, 12, 60, (30, 20, 33)), ('CRS-R >=28 days', 169, 48, 121, (70, 80, 67)),
      ('Brain trauma', 108, 39, 69, (45, 65, 38)), ('Cardiac arrest or hypoxia', 45, 4, 41, (19, 7, 23)), ('SAH/IVH/ICH/stroke', 48, 9, 39, (20, 15, 22)), ('Other', 40, 8, 32, (17, 13, 18))]
def check_table(T, Ntot, Nr, Nn):
    bad = 0
    for lab, tot, r, n, rep in T:
        s_ok = (r + n == tot)
        pc = (100*tot/Ntot, 100*r/Nr, 100*n/Nn)
        oks = [half_up(pc[i]) == rep[i] or round(pc[i]) == rep[i] for i in range(3)]
        if not (s_ok and all(oks)): bad += 1
        print('  %-28s total %3d = %3d + %3d %s | col%% recomputed %5.1f %5.1f %5.1f | reported %s %s' % (lab, tot, r, n, 'OK' if s_ok else 'SUM MISMATCH', pc[0], pc[1], pc[2], rep, 'OK' if all(oks) else 'PCT MISMATCH'))
    return bad
bad2 = check_table(T2, 241, 60, 181)
print('  block sums (total col): diagnosis %d, technique %d, sex %d, timing %d, etiology %d (each should be 241)' % (140+101, 61+101+79, 146+93+2, 72+169, 108+45+48+40))
print('  block sums (responder col): diagnosis %d, technique %d, sex %d, timing %d, etiology %d (each should be 60)' % (28+32, 11+13+36, 39+21+0, 12+48, 39+4+9+8))
print('  block sums (non-responder col): diagnosis %d, technique %d, sex %d, timing %d, etiology %d (each should be 181)' % (112+69, 50+88+43, 107+72+2, 60+121, 69+41+39+32))
print('  rows failing a check:', bad2)

print()
print('='*110)
print('D. TABLE 3 (observable response to commands, N = 112; responders 43; non-responders 69)')
print('='*110)
T3 = [('MCS-plus', 77, 26, 51, (69, 60, 74)), ('Emerged from MCS', 35, 17, 18, (31, 40, 26)),
      ('fMRI only', 32, 10, 22, (29, 23, 32)), ('EEG only', 37, 8, 29, (33, 19, 42)), ('fMRI and EEG', 43, 25, 18, (38, 58, 26)),
      ('Male', 80, 30, 50, (71, 70, 72)), ('Female', 32, 13, 19, (29, 30, 28)),
      ('CRS-R <28 days', 18, 10, 8, (16, 23, 12)), ('CRS-R >=28 days', 94, 33, 61, (84, 77, 88)),
      ('Brain trauma', 68, 30, 38, (61, 70, 55)), ('Cardiac arrest or hypoxia', 12, 1, 11, (11, 2, 16)), ('SAH/IVH/ICH/stroke', 17, 9, 8, (15, 21, 12)), ('Other', 15, 3, 12, (13, 7, 17))]
bad3 = check_table(T3, 112, 43, 69)
print('  rows failing a check:', bad3)
print('  Cross-check Table 2 + Table 3 against Table 1:')
for lab, a, b, t in [('trauma', 108, 68, 176), ('cardiac arrest/hypoxia', 45, 12, 57), ('SAH/IVH/ICH/stroke', 48, 17, 65), ('other', 40, 15, 55), ('male', 146, 80, 226), ('female', 93, 32, 125), ('sex missing', 2, 0, 2), ('<28 days', 72, 18, 90),
                     ('fMRI only', 61, 32, None), ('EEG only', 101, 37, None), ('both', 79, 43, 122)]:
    print('    %-24s %3d + %3d = %3d %s' % (lab, a, b, a+b, '' if t is None else ('(Table 1/text: %d) %s' % (t, 'OK' if a+b == t else 'MISMATCH'))))
print('    fMRI-any = 93 + 122 = %d (text 215); EEG-any = 138 + 122 = %d (text 260)' % (93+122, 138+122))

print()
print('='*110)
print('E. HEADLINE PROPORTIONS (row percentages, i.e. response rate within each group)')
print('='*110)
show_prop('No observable response: response on imaging ("CMD")', 60, 241, 25)
show_prop('Observable response: response on imaging', 43, 112, 38)
show_prop('Observable response: NO response on imaging', 69, 112, 62)
print('  -- by bedside category (4 levels)')
cats = [('Coma or vegetative state', 28, 140), ('MCS-minus', 32, 101), ('MCS-plus', 26, 77), ('Emerged from MCS', 17, 35)]
for lab, k, n in cats: show_prop(lab, k, n)
show_prop('All 353 participants: any response on imaging', 103, 353)
print('  -- by technique received, no observable response')
for lab, k, n in [('fMRI only', 11, 61), ('EEG only', 13, 101), ('fMRI and EEG (either positive)', 36, 79), ('single technique (fMRI only or EEG only)', 24, 162)]: show_prop(lab, k, n)
print('  -- by technique received, observable response')
for lab, k, n in [('fMRI only', 10, 32), ('EEG only', 8, 37), ('fMRI and EEG (either positive)', 25, 43), ('single technique', 18, 69)]: show_prop(lab, k, n)
print('  -- by timing, no observable response')
for lab, k, n in [('CRS-R <28 days after injury', 12, 72), ('CRS-R >=28 days after injury', 48, 169)]: show_prop(lab, k, n)
print('  -- by timing, observable response')
for lab, k, n in [('CRS-R <28 days after injury', 10, 18), ('CRS-R >=28 days after injury', 33, 94)]: show_prop(lab, k, n)
print('  -- by etiology, no observable response')
for lab, k, n in [('Brain trauma', 39, 108), ('Cardiac arrest or hypoxia', 4, 45), ('SAH/IVH/ICH/stroke', 9, 48), ('Other', 8, 40), ('All non-traumatic', 21, 133)]: show_prop(lab, k, n)
print('  -- by etiology, observable response')
for lab, k, n in [('Brain trauma', 30, 68), ('Cardiac arrest or hypoxia', 1, 12), ('SAH/IVH/ICH/stroke', 9, 17), ('Other', 3, 15), ('All non-traumatic', 13, 44)]: show_prop(lab, k, n)
print('  -- by sex, no observable response')
for lab, k, n in [('Male', 39, 146), ('Female', 21, 93)]: show_prop(lab, k, n)

print()
print('  Verbal fractions in the Abstract > Conclusions:')
for lab, k, n, frac in [('"one in four" (no observable response)', 60, 241, Fraction(1, 4)), ('"one in three" (observable response)', 43, 112, Fraction(1, 3))]:
    p = k/n
    cands = [(abs(p - 1/d), d) for d in (2, 3, 4, 5)]
    print('    %-42s p = %.3f; |p - %s| = %.3f; nearest of 1/2,1/3,1/4,1/5 is 1/%d; |p - 2/5| = %.3f; 1/p = %.2f' % (lab, p, frac, abs(p-float(frac)), min(cands)[1], abs(p-0.4), 1/p))
print('    43/112 = 0.384 lies closer to 2/5 (0.400, distance 0.016) than to 1/3 (0.333, distance 0.051); 1/3 is inside the 95% interval (score interval 29.9-47.6%).')

print()
print('='*110)
print('F. TESTS (computed here; the source reports NO P values and states analyses were univariate and descriptive)')
print('='*110)
def twobytwo(label, a, b, c, d):
    """a,b = responders/nonresponders group 1; c,d = group 2"""
    tab = np.array([[a, b], [c, d]])
    chi2, p, dof, exp = stats.chi2_contingency(tab, correction=False)
    chi2c, pc, _, _ = stats.chi2_contingency(tab, correction=True)
    orr, pf = stats.fisher_exact(tab)
    p1, p2 = a/(a+b), c/(c+d)
    rd = p1 - p2
    se = math.sqrt(p1*(1-p1)/(a+b) + p2*(1-p2)/(c+d))
    rr = p1/p2
    selog = math.sqrt(1/a - 1/(a+b) + 1/c - 1/(c+d))
    print('  %s' % label)
    print('     %d/%d (%.1f%%) vs %d/%d (%.1f%%): diff %.1f pp (normal-approx95 %.1f to %.1f); RR %.2f (95%% %.2f-%.2f); OR %.2f; chi2 %.2f p=%.4g; continuity-corrected p=%.4g; exact-test p=%.4g' %
          (a, a+b, 100*p1, c, c+d, 100*p2, 100*rd, 100*(rd-1.96*se), 100*(rd+1.96*se), rr, math.exp(math.log(rr)-1.96*selog), math.exp(math.log(rr)+1.96*selog), orr, chi2, p, pc, pf))
twobytwo('No observable response vs observable response (any imaging response)', 60, 181, 43, 69)
twobytwo('Coma/VS vs MCS-minus (within no observable response)', 28, 112, 32, 69)
twobytwo('MCS-minus vs MCS-plus (adjacent categories differing by bedside command-following)', 32, 69, 26, 51)
twobytwo('MCS-plus vs emerged from MCS', 26, 51, 17, 18)
twobytwo('Coma/VS vs MCS-plus', 28, 112, 26, 51)
twobytwo('Both techniques vs single technique (no observable response)', 36, 43, 24, 138)
twobytwo('Both techniques vs single technique (observable response)', 25, 18, 18, 51)
twobytwo('fMRI only vs EEG only (no observable response)', 11, 50, 13, 88)
twobytwo('fMRI only vs EEG only (observable response)', 10, 22, 8, 29)
twobytwo('>=28 days vs <28 days (no observable response)', 48, 121, 12, 60)
twobytwo('>=28 days vs <28 days (observable response)', 33, 61, 10, 8)
twobytwo('Trauma vs non-trauma (no observable response)', 39, 69, 21, 112)
twobytwo('Trauma vs non-trauma (observable response)', 30, 38, 13, 31)
twobytwo('Cardiac arrest/hypoxia vs all other etiologies (no observable response)', 4, 41, 56, 140)
# Chi-square test for linear trend in proportions over 4 ordered categories
def trend(ks, ns, scores=None):
    ks = np.array(ks, float); ns = np.array(ns, float)
    s = np.arange(len(ks), dtype=float) if scores is None else np.array(scores, float)
    N = ns.sum(); p = ks.sum()/N
    T = (s*(ks - ns*p)).sum()
    V = p*(1-p)*((s*s*ns).sum() - (s*ns).sum()**2/N)
    z = T/math.sqrt(V)
    return z, 2*stats.norm.sf(abs(z))
z, p = trend([28, 32, 26, 17], [140, 101, 77, 35])
print('  Chi-square test for linear trend in proportions, coma/VS -> MCS-minus -> MCS-plus -> EMCS (scores 0,1,2,3): z = %.2f, two-sided p = %.4g' % (z, p))
tab = np.array([[28, 112], [32, 69], [26, 51], [17, 18]])
chi2, p, dof, _ = stats.chi2_contingency(tab)
print('  4x2 chi-square (heterogeneity): chi2 = %.2f, df = %d, p = %.4g' % (chi2, dof, p))
tab = np.array([[39, 69], [4, 41], [9, 39], [8, 32]])
chi2, p, dof, _ = stats.chi2_contingency(tab)
print('  Etiology (4 levels) x response, no observable response: chi2 = %.2f, df = %d, p = %.4g' % (chi2, dof, p))
tab = np.array([[11, 50], [13, 88], [36, 43]])
chi2, p, dof, _ = stats.chi2_contingency(tab)
print('  Technique (3 levels) x response, no observable response: chi2 = %.2f, df = %d, p = %.4g' % (chi2, dof, p))
tab = np.array([[61, 101, 79], [32, 37, 43]])
chi2, p, dof, _ = stats.chi2_contingency(tab)
print('  Technique allocation (fMRI only / EEG only / both) by behavioural group: chi2 = %.2f, df = %d, p = %.4g' % (chi2, dof, p))

# stratified common odds ratio across technique strata: behavioural group vs response
strata = {'fMRI only': (11, 50, 10, 22), 'EEG only': (13, 88, 8, 29), 'both': (36, 43, 25, 18)}
num = den = 0; Eh = Vh = Ah = 0
for k, (a, b, c, d) in strata.items():
    n = a+b+c+d
    num += a*d/n; den += b*c/n
    Ah += a; Eh += (a+b)*(a+c)/n; Vh += (a+b)*(c+d)*(a+c)*(b+d)/(n*n*(n-1))
    print('    stratum %-10s no-observable-response %d/%d (%.1f%%) vs observable %d/%d (%.1f%%); OR %.2f' % (k, a, a+b, 100*a/(a+b), c, c+d, 100*c/(c+d), (a*d)/(b*c)))
chi_mh = (abs(Ah - Eh))**2/Vh
print('  Stratified common OR (no observable vs observable response, stratified by technique received) = %.2f; stratified chi2 (no continuity correction) = %.2f, p = %.4g' % (num/den, chi_mh, stats.chi2.sf(chi_mh, 1)))
print('  crude OR = %.2f' % ((60*69)/(181*43)))

print()
print('='*110)
print('G. HOW MUCH OF THE HEADLINE RATE DEPENDS ON WHO RECEIVED WHICH TECHNIQUE')
print('='*110)
r = {'fMRI only': 11/61, 'EEG only': 13/101, 'both': 36/79}
print('  Observed no-observable-response rate = weighted mix: (61*%.3f + 101*%.3f + 79*%.3f)/241 = %.3f' % (r['fMRI only'], r['EEG only'], r['both'], (61*r['fMRI only']+101*r['EEG only']+79*r['both'])/241))
print('  Stratum-specific rates applied to other allocations (arithmetic only; allocation was not random, so these are not causal predictions):')
print('    if all 241 had the single-technique rate (24/162): %.1f%%' % (100*24/162))
print('    if all 241 had the both-techniques rate (36/79):    %.1f%%' % (100*36/79))
print('    if allocated like the observable-response group (32/37/43 of 112): %.1f%%' % (100*(32*r['fMRI only']+37*r['EEG only']+43*r['both'])/112))
ro = {'fMRI only': 10/32, 'EEG only': 8/37, 'both': 25/43}
print('    observable-response group standardised to the no-observable-response allocation (61/101/79 of 241): %.1f%% (observed 38.4%%)' % (100*(61*ro['fMRI only']+101*ro['EEG only']+79*ro['both'])/241))
print('  Share of the 60 "CMD" participants who had both techniques: 36/60 = %.0f%%; share of the 181 without: 43/181 = %.0f%%' % (100*36/60, 100*43/181))
print('  If two tests were independent with the single-test rates, expected either-positive = 1-(1-p_f)(1-p_e):')
pf, pe = 11/61, 13/101
print('    no observable response: 1-(1-%.3f)(1-%.3f) = %.3f vs observed both-technique rate %.3f' % (pf, pe, 1-(1-pf)*(1-pe), 36/79))
pf2, pe2 = 10/32, 8/37
print('    observable response:    1-(1-%.3f)(1-%.3f) = %.3f vs observed both-technique rate %.3f' % (pf2, pe2, 1-(1-pf2)*(1-pe2), 25/43))
k = 36; n = 79; p0 = 1-(1-pf)*(1-pe)
print('    binomial test of 36/79 against %.3f: p = %.3g (treats %.3f as fixed; ignores its own sampling error and site differences)' % (p0, stats.binomtest(k, n, p0).pvalue, p0))

print()
print('='*110)
print('H. CHANCE RESPONDING: expected positives if NO participant could follow commands (global null)')
print('='*110)
print('  Assumption: each technique has a per-participant false-positive probability alpha (after all within-technique')
print('  corrections, tasks and sessions); tests in a participant are independent; "response" = either technique positive.')
print('  alpha   expected positives among 241 (61 fMRI-only + 101 EEG-only + 79 both)   as %   P(X >= 60) under null')
for a in [0.01, 0.025, 0.05, 0.10, 0.15, 0.20, 0.25]:
    p_single = a; p_both = 1-(1-a)**2
    exp = 162*p_single + 79*p_both
    # exact tail of a sum of independent non-identical 0-1 trials, by convolution
    probs = [p_single]*162 + [p_both]*79
    dist = np.zeros(242); dist[0] = 1.0
    for q in probs:
        dist[1:] = dist[1:]*(1-q) + dist[:-1]*q
        dist[0] = dist[0]*(1-q)
    tail = dist[60:].sum()
    print('  %.3f   %6.1f                                                               %5.1f%%   %.3g' % (a, exp, 100*exp/241, tail))
print('  Per-technique alpha that would by itself reproduce the observed counts:')
print('    single-technique participants: 24/162 = %.3f' % (24/162))
a_both = 1-math.sqrt(1-36/79)
print('    both-technique participants: solve 1-(1-a)^2 = 36/79 -> a = %.3f' % a_both)
print('  If a positive on a technique requires k independent task-level tests each at level 0.05 with "best response" taken (no correction across tasks):')
for ktasks in [1, 2, 3, 4, 6]:
    a = 1-0.95**ktasks
    print('    k = %d tasks -> per-technique alpha = %.3f -> expected positives among 241 = %.1f (%.1f%%)' % (ktasks, a, 162*a + 79*(1-(1-a)**2), 100*(162*a + 79*(1-(1-a)**2))/241))
print('  NOTE: the number of tasks, sessions and the per-site decision rule are described only in the supplementary appendix, which was not available.')

print()
print('='*110)
print('I. WHAT "TRUE" PREVALENCE WOULD FOLLOW FROM 60/241 UNDER DIFFERENT ASSUMED TEST PROPERTIES (prevalence corrected for assumed test error)')
print('='*110)
print('  prevalence = (p_obs + sp - 1)/(se + sp - 1); p_obs = 60/241 = %.3f' % (60/241))
print('  se\\sp    1.00    0.95    0.90    0.85    0.80    0.75')
for se in [0.384, 0.50, 0.70, 0.85, 1.00]:
    row = []
    for sp in [1.00, 0.95, 0.90, 0.85, 0.80, 0.75]:
        v = (60/241 + sp - 1)/(se + sp - 1)
        row.append('  <0 ' if v < 0 else (' >1  ' if v > 1 else '%5.2f' % v))
    print('  %.3f  ' % se + '   '.join(row))
print('  se = 0.384 is the response rate among participants WITH bedside command-following (43/112); 0.70-1.00 is the range the')
print('  source gives for healthy participants (Methods > Procedures p2). Specificity was not measured in this study.')
print('  Ratio of response rates, no-observable / observable = %.3f (i.e. imaging-positive at about two thirds the rate of people who visibly follow commands)' % ((60/241)/(43/112)))

print()
print('='*110)
print('J. BEDSIDE CATEGORY x IMAGING RESPONSE: agreement statistics computable from main-text counts')
print('='*110)
def kappa(a, b, c, d):
    n = a+b+c+d; po = (a+d)/n; pe = ((a+b)*(a+c) + (c+d)*(b+d))/(n*n)
    return (po-pe)/(1-pe)
# CRS-R response (observable yes/no) vs any imaging response (either technique), all 353
print('  CRS-R observable response (yes/no) vs ANY imaging response, all 353: table [[43,69],[60,181]] -> kappa = %.3f' % kappa(43, 69, 60, 181))
print('    observed agreement = %.1f%%' % (100*(43+181)/353))
print('  (The source reports kappa 0.09-0.15 for CRS-R vs fMRI or EEG separately, Tables S10/S11; those per-technique tables were not available.)')
