#!/usr/bin/env python3
"""Validity calculations that the Supplementary Appendix makes possible. Standard library only.
Usage: python3 -I validity_addendum.py <supp_tables.json>
All inputs are counts printed in the supplement (version PMC7617195.1) or in main Tables 2 and 3.
Where Table S9 and Table S10c disagree (EEG positives with observable command-following: 33 against 23)
the value 23 is used because it is the only one consistent with the column total and with Table S11c."""
import sys, json, math
from decimal import Decimal, ROUND_HALF_UP
def hup(k, n):
    """100*k/n to one decimal, halves rounded up (exact arithmetic, so 23/80 gives 28.8 and 33/80 gives 41.3)."""
    return (Decimal(100 * k) / Decimal(n)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
D = json.load(open(sys.argv[1], encoding='utf-8'))
Z = 1.959963984540054
def wilson(k, n):
    p = k / n; d = 1 + Z * Z / n; c = (p + Z * Z / (2 * n)) / d
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d; return c - h, c + h
def binom_pmf(k, n, p): return math.comb(n, k) * p ** k * (1 - p) ** (n - k)
def binom_cdf(k, n, p): return sum(binom_pmf(i, n, p) for i in range(0, k + 1))
def clopper(k, n, a=0.05):
    def solve(f, lo, hi):
        for _ in range(200):
            mid = (lo + hi) / 2
            if f(mid) > 0: lo = mid
            else: hi = mid
        return (lo + hi) / 2
    lo = 0.0 if k == 0 else solve(lambda p: a / 2 - (1 - binom_cdf(k - 1, n, p)), 0, 1)
    hi = 1.0 if k == n else solve(lambda p: binom_cdf(k, n, p) - a / 2, 0, 1)
    return lo, hi
def fisher(a, b, c, d):
    """two-sided exact test for [[a,b],[c,d]]: sum of table probabilities not larger than the observed one"""
    r1 = a + b; r2 = c + d; c1 = a + c; n = r1 + r2
    def pr(x): return math.comb(r1, x) * math.comb(r2, c1 - x) / math.comb(n, c1)
    p0 = pr(a); lo = max(0, c1 - r2); hi = min(r1, c1)
    return min(1.0, sum(pr(x) for x in range(lo, hi + 1) if pr(x) <= p0 * (1 + 1e-9)))
def gammq(a, x):
    """regularised upper incomplete gamma Q(a, x)"""
    if x <= 0: return 1.0
    gln = math.lgamma(a)
    if x < a + 1:
        ap = a; s = 1.0 / a; d = s
        for _ in range(10000):
            ap += 1; d *= x / ap; s += d
            if abs(d) < abs(s) * 1e-15: break
        return 1.0 - s * math.exp(-x + a * math.log(x) - gln)
    b = x + 1 - a; c = 1e300; d = 1 / b; h = d
    for i in range(1, 10000):
        an = -i * (i - a); b += 2; d = an * d + b
        if abs(d) < 1e-300: d = 1e-300
        c = b + an / c
        if abs(c) < 1e-300: c = 1e-300
        d = 1 / d; de = d * c; h *= de
        if abs(de - 1) < 1e-15: break
    return math.exp(-x + a * math.log(x) - gln) * h
def chi2_p(x, df): return gammq(df / 2, x / 2)
def chi2_table(rows):
    """rows = list of (positives, n). Returns chi-square for homogeneity, df, p"""
    K = sum(r[0] for r in rows); N = sum(r[1] for r in rows); p = K / N; x = 0.0
    for k, n in rows:
        x += (k - n * p) ** 2 / (n * p) + ((n - k) - n * (1 - p)) ** 2 / (n * (1 - p))
    return x, len(rows) - 1, chi2_p(x, len(rows) - 1)
def rr(k1, n1, k2, n2):
    r = (k1 / n1) / (k2 / n2); se = math.sqrt(1 / k1 - 1 / n1 + 1 / k2 - 1 / n2)
    return r, r * math.exp(-Z * se), r * math.exp(Z * se)
def kappa(a, b, c, d):
    n = a + b + c + d; po = (a + d) / n; pe = ((a + b) * (a + c) + (c + d) * (b + d)) / n ** 2
    return (po - pe) / (1 - pe)
def line(label, k, n):
    lo, hi = wilson(k, n); return '%-62s %3d/%-3d = %5s%%  (95%% score interval %4.1f to %4.1f)' % (label, k, n, hup(k, n), 100 * lo, 100 * hi)
def cmp2(label, k1, n1, k2, n2):
    r, lo, hi = rr(k1, n1, k2, n2); p = fisher(k1, n1 - k1, k2, n2 - k2)
    d = k1 / n1 - k2 / n2; se = math.sqrt(k1 / n1 * (1 - k1 / n1) / n1 + k2 / n2 * (1 - k2 / n2) / n2)
    print('  %-68s %d/%d vs %d/%d: difference %+.1f points (%.1f to %.1f); ratio %.2f (%.2f to %.2f); exact-test P = %.3g' % (label, k1, n1, k2, n2, 100 * d, 100 * (d - Z * se), 100 * (d + Z * se), r, lo, hi, p))

m2 = D['main']['table2_nor']; m3 = D['main']['table3_or']
T10 = D['tableS10']; T11 = D['tableS11']
nor = dict(f_n=140, f_pos=37, e_n=180, e_pos=28); orr = dict(f_n=75, f_pos=26, e_n=80, e_pos=23)
b = T11['b']; c = T11['c']
print('1. POSITIVITY OF EACH TECHNIQUE BY BEHAVIOURAL GROUP (Tables S8, S9, S10)')
print(' ', line('fMRI, no observable command-following', 37, 140))
print(' ', line('fMRI, observable command-following', 26, 75))
print(' ', line('EEG, no observable command-following', 28, 180))
print(' ', line('EEG, observable command-following (23 from Table S10c)', 23, 80))
print(' ', line('EEG, observable command-following AS PRINTED in Table S9 (33)', 33, 80))
cmp2('fMRI: no observable vs observable', 37, 140, 26, 75)
cmp2('EEG: no observable vs observable (23)', 28, 180, 23, 80)
cmp2('fMRI vs EEG within no observable (unpaired, overlapping people)', 37, 140, 28, 180)
cmp2('fMRI vs EEG within observable (unpaired, overlapping people)', 26, 75, 23, 80)
print('  Share of all 353 with each technique positive: fMRI %d/215 = %.1f%%; EEG %d/260 = %.1f%%' % (63, 100 * 63 / 215, 51, 100 * 51 / 260))
print('  "Sensitivity" if bedside command-followers are taken as known positives: fMRI %.1f%%, EEG %.1f%%, either technique among those tested with both %.1f%%' % (100 * 26 / 75, 100 * 23 / 80, 100 * 25 / 43))
print('  Share of bedside command-followers tested with both who were positive on both techniques: 6/43 = %.1f%%' % (100 * 6 / 43))

print('\n2. SAME TECHNIQUE, SINGLE-TECHNIQUE PARTICIPANTS AGAINST DUAL-TECHNIQUE PARTICIPANTS')
fb_nor = b['fmri_yes'][0] + b['fmri_yes'][1]; eb_nor = b['fmri_no'][1] + b['fmri_yes'][1]
fb_or = c['fmri_yes'][0] + c['fmri_yes'][1]; eb_or = c['fmri_no'][1] + c['fmri_yes'][1]
cmp2('no observable: fMRI+ in dual-tested vs fMRI-only', fb_nor, 79, m2['fmri_only'][1], m2['fmri_only'][0])
cmp2('no observable: EEG+ in dual-tested vs EEG-only', eb_nor, 79, m2['eeg_only'][1], m2['eeg_only'][0])
cmp2('observable: fMRI+ in dual-tested vs fMRI-only', fb_or, 43, m3['fmri_only'][1], m3['fmri_only'][0])
cmp2('observable: EEG+ in dual-tested vs EEG-only', eb_or, 43, m3['eeg_only'][1], m3['eeg_only'][0])
for nm, n, f, e, obs in [('no observable (n=79)', 79, fb_nor, eb_nor, 36), ('observable (n=43)', 43, fb_or, eb_or, 25)]:
    pred = 1 - (1 - f / n) * (1 - e / n)
    print('  %s: fMRI+ %d (%.1f%%), EEG+ %d (%.1f%%); either positive predicted if the two results are independent %.1f%% (%.1f people); observed %d (%.1f%%)' % (nm, f, 100 * f / n, e, 100 * e / n, 100 * pred, n * pred, obs, 100 * obs / n))

print('\n3. PAIRED fMRI BY EEG TABLES (Table S11): double positives, agreement, discordance')
for key, t in (('a (all, n=122)', T11['a']), ('b (no observable, n=79)', b), ('c (observable, n=43)', c)):
    nn, np_ = t['fmri_no']; pn, pp = t['fmri_yes']; n = nn + np_ + pn + pp
    f = pn + pp; e = np_ + pp; expd = f * e / n
    orat = (nn * pp) / (np_ * pn); se = math.sqrt(1 / nn + 1 / np_ + 1 / pn + 1 / pp)
    pf = fisher(nn, np_, pn, pp)
    # exact McNemar: discordant pairs pn (fMRI+ EEG-) vs np_ (fMRI- EEG+)
    disc = pn + np_; pm = min(1.0, 2 * sum(binom_pmf(i, disc, 0.5) for i in range(0, min(pn, np_) + 1)))
    lo, hi = clopper(pp, n)
    print('  S11%s: fMRI+ %d, EEG+ %d, both+ %d (expected under independence %.2f), one technique only %d (fMRI only %d, EEG only %d), neither %d' % (key, f, e, pp, expd, pn + np_, pn, np_, nn))
    print('      kappa %.4f; odds ratio %.2f (95%% interval %.2f to %.2f); exact test of association P = %.2f; share positive on both %.1f%% (exact interval %.1f to %.1f)' % (kappa(nn, np_, pn, pp), orat, orat * math.exp(-Z * se), orat * math.exp(Z * se), pf, 100 * pp / n, 100 * lo, 100 * hi))
    print('      of those positive on at least one technique, positive on both: %d/%d = %.1f%%; exact paired test fMRI+ rate vs EEG+ rate (discordant %d vs %d) P = %.3f' % (pp, pn + np_ + pp, 100 * pp / (pn + np_ + pp), pn, np_, pm))
print('  First report bound from the printed kappa range: at most 6, 6 and 12 double positives (no observable, observable, pooled). Actual: %d, %d, %d.' % (b['fmri_yes'][1], c['fmri_yes'][1], T11['a']['fmri_yes'][1]))

print('\n4. WHAT THE PAIRED TABLE CAN AND CANNOT SAY ABOUT THE SHARE WHO ARE ABLE (two-class model)')
print('  Model for the 79 dual-tested without observable command-following: a share pi can follow commands; in them fMRI and EEG are')
print('  positive with probabilities s_f and s_e, independently; in the rest with probabilities a_f and a_e, independently.')
mf = fb_nor / 79; me = eb_nor / 79
print('  Observed marginals: fMRI+ %.3f, EEG+ %.3f; observed both+ 5/79 = %.3f' % (mf, me, 5 / 79))
print('  (i) Perfectly specific tests (a_f = a_e = 0). Then pi*s_f = %.3f, pi*s_e = %.3f and P(both+) = %.4f/pi. pi cannot be below 36/79 = %.3f.' % (mf, me, mf * me, 36 / 79))
print('      pi     s_f    s_e    expected both+ of 79   P(5 or fewer both+)   kappa implied')
for pi in (36 / 79, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
    pb = mf * me / pi; sf = mf / pi; se_ = me / pi
    po = pb + (1 - mf - me + pb); pe = mf * me + (1 - mf) * (1 - me); kap = (po - pe) / (1 - pe)
    print('      %.3f  %.3f  %.3f  %6.2f                 %.3f                 %.3f' % (pi, sf, se_, 79 * pb, binom_cdf(5, 79, pb), kap))
lo, hi = clopper(5, 79)
print('      Exact 95%% interval for P(both+): %.3f to %.3f, so under (i) pi is at least %.2f; the minimum possible value %.3f is not excluded.' % (lo, hi, mf * me / hi, 36 / 79))
sf = fb_or / 43; se_ = eb_or / 43
print('  (ii) Sensitivities fixed at the values seen in bedside command-followers tested with both (s_f = %.3f, s_e = %.3f); false-positive' % (sf, se_))
print('       probabilities solved from the marginals. a_e >= 0 needs pi <= %.3f; a_f >= 0 needs pi <= %.3f.' % (me / se_, mf / sf))
print('      pi     a_f    a_e    expected both+ of 79   kappa implied')
for pi in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, me / se_):
    af = (mf - pi * sf) / (1 - pi); ae = (me - pi * se_) / (1 - pi)
    pb = pi * sf * se_ + (1 - pi) * af * ae
    po = pb + (1 - mf - me + pb); pe = mf * me + (1 - mf) * (1 - me); kap = (po - pe) / (1 - pe)
    print('      %.3f  %.3f  %.3f  %6.2f                 %.3f' % (pi, af, max(0.0, ae), 79 * pb, kap))
print('      Every row predicts between about 5 and 6 double positives. The paired table cannot separate these cases.')

print('\n5. SHARE ABLE IMPLIED IF POSITIVES ARE SPECIFIC AND SENSITIVITY EQUALS THAT IN BEDSIDE COMMAND-FOLLOWERS')
for nm, k1, n1, k2, n2 in [('fMRI', 37, 140, 26, 75), ('EEG', 28, 180, 23, 80), ('either technique, dual-tested only', 36, 79, 25, 43), ('either technique, all (first report)', 60, 241, 43, 112)]:
    r, lo, hi = rr(k1, n1, k2, n2)
    print('  %-38s (%d/%d)/(%d/%d) = %.2f (95%% interval %.2f to %.2f)' % (nm, k1, n1, k2, n2, r, lo, hi))

print('\n6. SITES (Table S7, Table S3, Figure S1)')
S7 = D['tableS7']['rows']; S3 = D['tableS3']['sites']; S1 = D['figS1']['sites']
x, df, p = chi2_table([(r[2], r[1]) for r in S7])
print('  Homogeneity of the rate across six sites: chi-square %.2f on %d df, P = %.2g' % (x, df, p))
x2, df2, p2 = chi2_table([(r[2], r[1]) for r in S7 if r[0] != 'Paris'])
print('  Same without Paris: chi-square %.2f on %d df, P = %.3f' % (x2, df2, p2))
print('  Unweighted mean of the six site rates: %.1f%%; pooled 60/241 = %.1f%%' % (sum(100 * r[2] / r[1] for r in S7) / 6, 100 * 60 / 241))
for r in S7:
    k = 60 - r[2]; n = 241 - r[1]; lo, hi = wilson(k, n)
    print('    leaving out %-22s %d/%d = %.1f%% (%.1f to %.1f)' % (r[0], k, n, 100 * k / n, 100 * lo, 100 * hi))
print('  Site table (prior publication from Figure S1; paradigms from Table S3):')
print('    site                    N  noObs  CMD   rate  obs(derived)  enrolment labels                 previously published  fMRI paradigms  EEG paradigms')
tot_unpub = 0
for r, s3, s1 in zip(S7, S3, S1):
    unpub = sum(bk['unpublished'] for bk in s1['blocks']); tot_unpub += unpub
    labels = '; '.join('%s %d' % (bk['label'], bk['N']) for bk in s1['blocks'])
    nf = len(s3['fmri_paradigms']) if s3['fmri_paradigms'] is not None else None
    print('    %-22s %3d  %3d   %3d  %4.1f%%  %3d          %-55s %3d/%d (%.0f%%)   %s   %d' % (r[0], s3['N'], r[1], r[2], 100 * r[2] / r[1], s3['N'] - r[1], labels, s3['N'] - unpub, s3['N'], 100 * (s3['N'] - unpub) / s3['N'], ('none listed' if nf is None else str(nf)), len(s3['eeg_paradigms'])))
print('  Sites with no fMRI column entry in Table S3: Columbia and Paris. If none of their participants had fMRI, then among')
eo_n = m2['eeg_only'][0]; eo_k = m2['eeg_only'][1]
two_n = 39 + 43; two_k = 6 + 1
print('  participants without observable command-following: EEG-only at those two sites %d/%d = %.1f%%; EEG-only at the other four sites %d/%d = %.1f%%' % (two_k, two_n, 100 * two_k / two_n, eo_k - two_k, eo_n - two_n, 100 * (eo_k - two_k) / (eo_n - two_n)))
four_n = 241 - two_n; four_k = 60 - two_k
print('  Four sites with both techniques: %d/%d = %.1f%% (fMRI only %d/%d, EEG only %d/%d, both %d/%d); check %d = %d + %d + %d' % (four_k, four_n, 100 * four_k / four_n, m2['fmri_only'][1], m2['fmri_only'][0], eo_k - two_k, eo_n - two_n, m2['both'][1], m2['both'][0], four_n, m2['fmri_only'][0], eo_n - two_n, m2['both'][0]))
cmp2('four dual-technique sites vs two EEG-only sites', four_k, four_n, two_k, two_n)
cmp2('Columbia vs Paris (same EEG method reference, both consecutive)', 6, 39, 1, 43)
cmp2('convenience sites (Cornell, Cambridge, Liege) vs consecutive (Columbia, Paris)', 10 + 26 + 12, 22 + 70 + 52, 7, 82)
cmp2('EEG-only: four dual-technique sites vs two EEG-only sites', eo_k - two_k, eo_n - two_n, two_k, two_n)
print('  Single-technique rate in the first report: 24/162 = %.1f%%. Of the 162, %d (%.0f%%) are from the two EEG-only sites.' % (100 * 24 / 162, two_n, 100 * two_n / 162))
print('  Single-technique rate at the four dual-technique sites: %d/%d = %.1f%%' % (11 + eo_k - two_k, 61 + eo_n - two_n, 100 * (11 + eo_k - two_k) / (61 + eo_n - two_n)))
print('  Columbia: 39 participants, all without observable command-following and all labelled acute. If acute means under 28 days (Table S3 footnote a),')
print('  Columbia supplies 39 of the 72 early participants without observable command-following and 6 of their 12 positives; the other early participants: %d/%d = %.1f%%' % (12 - 6, 72 - 39, 100 * 6 / 33))
print('  Prior publication (Figure S1): unpublished components %d; 353 - %d = %d (%.1f%%)' % (tot_unpub, tot_unpub, 353 - tot_unpub, 100 * (353 - tot_unpub) / 353))

print('\n7. HYPOTHETICAL CHANCE COUNTS UNDER AN "ANY PARADIGM" RULE (thresholds are not given in the supplement)')
print('  Assumption for illustration only: each paradigm is an independent test with false-positive probability alpha and no correction across')
print('  paradigms or techniques. Upper bound: every participant at a site received every paradigm that Table S3 lists for that site.')
print('  Lower bound: every participant received one paradigm.')
for alpha in (0.05, 0.01):
    tot = 0.0; parts = []
    for r, s3 in zip(S7, S3):
        kf = len(s3['fmri_paradigms']) if s3['fmri_paradigms'] else 0; ke = len(s3['eeg_paradigms'])
        ex = r[1] * (1 - (1 - alpha) ** (kf + ke)); tot += ex
        parts.append('%s %d paradigms: %.1f (observed %d)' % (r[0], kf + ke, ex, r[2]))
    print('  alpha = %.2f: lower bound %.1f of 241; upper bound %.1f of 241; observed 60' % (alpha, 241 * alpha, tot))
    print('     ' + '; '.join(parts))

print('\n8. CRS-R TOTAL SCORE (Table S6, counts back-calculated from the printed percentages)')
A = [2, 1, 2, 8, 2, 2, 5, 10, 5, 9, 7, 4, 2, 1]; C = [6, 10, 6, 12, 11, 19, 33, 28, 16, 12, 12, 8, 4, 4]
n = [a + c_ for a, c_ in zip(A, C)]; N = sum(n); K = sum(A); pbar = K / N
sc = list(range(14)); sbar = sum(s * ni for s, ni in zip(sc, n)) / N
num = sum(s * (a - ni * pbar) for s, a, ni in zip(sc, A, n)); den = pbar * (1 - pbar) * sum(ni * (s - sbar) ** 2 for s, ni in zip(sc, n))
zt = num / math.sqrt(den)
print('  No observable command-following: trend of the positive rate over CRS-R total 0 to 13: z = %.2f, two-sided P = %.3f' % (zt, math.erfc(abs(zt) / math.sqrt(2))))
cmp2('no observable: CRS-R total 7-13 vs 0-6', sum(A[7:]), sum(n[7:]), sum(A[:7]), sum(n[:7]))
B = {5: 1, 6: 1, 7: 2, 8: 1, 9: 1, 10: 2, 11: 2, 12: 4, 13: 3, 14: 4, 15: 4, 16: 1, 17: 3, 18: 2, 19: 0, 20: 4, 21: 2, 22: 2, 23: 4}
Dn = {6: 1, 7: 2, 8: 1, 9: 3, 10: 7, 11: 6, 12: 2, 13: 9, 14: 4, 15: 6, 16: 6, 17: 4, 18: 5, 19: 2, 20: 4, 21: 3, 22: 3, 23: 1}
b_lo = sum(v for s, v in B.items() if s <= 13); d_lo = sum(v for s, v in Dn.items() if s <= 13)
b_hi = sum(v for s, v in B.items() if s >= 14); d_hi = sum(v for s, v in Dn.items() if s >= 14)
cmp2('observable: CRS-R total 14-23 vs 5-13', b_hi, b_hi + d_hi, b_lo, b_lo + d_lo)
a_ov = sum(A[5:]); n_ov = sum(n[5:])
cmp2('same CRS-R range 5-13: no observable vs observable', a_ov, n_ov, b_lo, b_lo + d_lo)

print('\n9. BEHAVIOURAL-GROUP CONTRAST WITH THE TWO EEG-ONLY SITES SET ASIDE (assumes no fMRI at Columbia and Paris, as Table S3 lists none)')
print('  Share of each behavioural group that comes from Columbia + Paris: no observable %d/241 = %.1f%%; observable %d/112 = %.1f%%' % (82, 100 * 82 / 241, 11, 100 * 11 / 112))
print('  Any technique, four dual-technique sites: no observable 53/159 = %.1f%%; observable between %d/101 = %.1f%% and %d/101 = %.1f%%' % (100 * 53 / 159, 43 - 11, 100 * 32 / 101, 43, 100 * 43 / 101))
print('     (positives among the 11 Paris participants with observable command-following are not reported, so 0 to 11 are possible)')
print('  EEG, four dual-technique sites: no observable %d/%d = %.1f%%; observable between %d/69 = %.1f%% and %d/69 = %.1f%%' % (28 - 7, 180 - 82, 100 * 21 / 98, 23 - 11, 100 * 12 / 69, 23, 100 * 23 / 69))
print('  fMRI (four sites only): no observable 37/140 = %.1f%%; observable 26/75 = %.1f%%' % (100 * 37 / 140, 100 * 26 / 75))
print('  Pooled contrast in the main text: 60/241 = %.1f%% against 43/112 = %.1f%%' % (100 * 60 / 241, 100 * 43 / 112))

print('\n10. WHAT A SITE COUNT SAYS ABOUT THAT SITE\'S FALSE-POSITIVE PROBABILITY')
print('  False positives at a site cannot outnumber its positives, so the site rate is an upper limit for the per-participant false-positive probability')
print('  of that site\'s whole decision rule in this group (upper 95% limits: score, exact):')
for r in S7:
    lo, hi = wilson(r[2], r[1]); elo, ehi = clopper(r[2], r[1])
    print('    %-22s %2d/%-2d  rate %4.1f%%  upper limits %4.1f%%, %4.1f%%' % (r[0], r[2], r[1], 100 * r[2] / r[1], 100 * hi, 100 * ehi))

print('\n11. NUMBER OF LISTED PARADIGMS AND SITE RATE (six sites; descriptive only)')
par = []; rate = []
for r, s3 in zip(S7, S3):
    par.append((len(s3['fmri_paradigms']) if s3['fmri_paradigms'] else 0) + len(s3['eeg_paradigms'])); rate.append(r[2] / r[1])
def ranks(v):
    s = sorted(v); return [sum(i + 1 for i, x in enumerate(s) if x == y) / s.count(y) for y in v]
rp = ranks(par); rr_ = ranks(rate); n = len(par)
mp = sum(rp) / n; mr = sum(rr_) / n
rho = sum((a - mp) * (b - mr) for a, b in zip(rp, rr_)) / math.sqrt(sum((a - mp) ** 2 for a in rp) * sum((b - mr) ** 2 for b in rr_))
print('  paradigms listed per site (fMRI + EEG): %s; rates: %s; rank correlation %.2f (n = 6 sites)' % (par, ['%.0f%%' % (100 * x) for x in rate], rho))

print('\n12. SITE COUNTS AGAINST A NOMINAL 5% PER-PARTICIPANT FALSE-POSITIVE PROBABILITY (hypothetical; thresholds are not reported)')
def upper_tail(k, n, p): return 1 - binom_cdf(k - 1, n, p) if k > 0 else 1.0
for nm, k, n in [('Paris (one EEG paradigm)', 1, 43), ('Columbia (one EEG paradigm)', 6, 39), ('Columbia + Paris', 7, 82)]:
    print('  %-30s observed %d of %d; expected at 0.05: %.2f; probability of %d or more at 0.05: %.3f; at 0.10: %.3f' % (nm, k, n, 0.05 * n, k, upper_tail(k, n, 0.05), upper_tail(k, n, 0.10)))
exp4 = 0.0; var4 = 0.0
for r, s3 in zip(S7, S3):
    if r[0] in ('Columbia', 'Paris'): continue
    kf = len(s3['fmri_paradigms']) if s3['fmri_paradigms'] else 0; ke = len(s3['eeg_paradigms'])
    p = 1 - 0.95 ** (kf + ke); exp4 += r[1] * p; var4 += r[1] * p * (1 - p)
print('  Four dual-technique sites: observed 53 of 159; hypothetical upper bound of chance positives at 0.05 per paradigm with no correction: %.1f (SD %.1f); z = %.2f' % (exp4, math.sqrt(var4), (53 - exp4) / math.sqrt(var4)))
for a in (0.06, 0.07, 0.08):
    e = 0.0
    for r, s3 in zip(S7, S3):
        if r[0] in ('Columbia', 'Paris'): continue
        kf = len(s3['fmri_paradigms']) if s3['fmri_paradigms'] else 0; ke = len(s3['eeg_paradigms'])
        e += r[1] * (1 - (1 - a) ** (kf + ke))
    print('     same bound at %.2f per paradigm: %.1f' % (a, e))
print('  First report, same question with one test per technique at 0.05: 15.8 of 241.')
