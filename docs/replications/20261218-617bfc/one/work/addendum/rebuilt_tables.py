#!/usr/bin/env python3
"""Rebuild the cross-tabulations that the first report had to mark NR-S, from the Supplementary Appendix
(version PMC7617195.1) and main Tables 2 and 3. Standard library only.
Usage: python3 -I rebuilt_tables.py <supp_tables.json>
NR = not reported in the main text (either version) or in the version 1 supplement. NR is not zero.
A printed 0 means the source prints zero or the arithmetic forces zero."""
import sys, json
D = json.load(open(sys.argv[1], encoding='utf-8'))
m2 = D['main']['table2_nor']; m3 = D['main']['table3_or']; T10 = D['tableS10']; T11 = D['tableS11']
from decimal import Decimal, ROUND_HALF_UP
def hup(k, n):
    """100*k/n to one decimal, halves rounded up (exact arithmetic, so 23/80 gives 28.8 and 33/80 gives 41.3)."""
    return (Decimal(100 * k) / Decimal(n)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
def pc(k, n): return '%s%%' % hup(k, n)
out = []
P = out.append
P('#### A1. Bedside category by fMRI result (everyone with an fMRI assessment)\n')
P('| Bedside category | N | fMRI tested | fMRI positive | fMRI negative | Positive of tested | Source |')
P('|---|---|---|---|---|---|---|')
for nm, n in (('Coma or vegetative state', 140), ('Minimally conscious state-minus', 101)):
    P('| %s | %d | NR | NR | NR | NR | no table gives technique by four-level category |' % (nm, n))
P('| **No observable response (the two rows above)** | 241 | 140 | 37 | 103 | %s | Table S8 "Assessed with fMRI" (p16); Table S10b row "NO" (p18) |' % pc(37, 140))
for nm, n in (('Minimally conscious state-plus', 77), ('Emerged from minimally conscious state', 35)):
    P('| %s | %d | NR | NR | NR | NR | no table gives technique by four-level category |' % (nm, n))
P('| **Observable response (the two rows above)** | 112 | 75 | 26 | 49 | %s | Table S9 "Assessed with fMRI" (p17); Table S10b row "YES" (p18) |' % pc(26, 75))
P('| **All** | 353 | 215 | 63 | 152 | %s | column sums of Table S10b |' % pc(63, 215))
P('')
P('#### A2. Bedside category by EEG result (everyone with an EEG assessment)\n')
P('| Bedside category | N | EEG tested | EEG positive | EEG negative | Positive of tested | Source |')
P('|---|---|---|---|---|---|---|')
for nm, n in (('Coma or vegetative state', 140), ('Minimally conscious state-minus', 101)):
    P('| %s | %d | NR | NR | NR | NR | no table gives technique by four-level category |' % (nm, n))
P('| **No observable response** | 241 | 180 | 28 | 152 | %s | Table S8 "Assessed with EEG" (p16); Table S10c row "NO" (p18) |' % pc(28, 180))
for nm, n in (('Minimally conscious state-plus', 77), ('Emerged from minimally conscious state', 35)):
    P('| %s | %d | NR | NR | NR | NR | no table gives technique by four-level category |' % (nm, n))
P('| **Observable response** | 112 | 80 | 23 (Table S10c) against 33 (Table S9) | 57 | %s with 23; %s with 33 | Table S10c row "YES" (p18) gives 23 and 57. Table S9 "Assessed with EEG" (p17) prints "33 (41%%)" and "57 (71%%)", which sum to 90 against N=80. 23 is forced by 8 EEG-only positives (Table 3) + 15 EEG positives in Table S11c |' % (pc(23, 80), pc(33, 80)))
P('| **All** | 353 | 260 | 51 (with 23) | 209 | %s | column sums of Table S10c |' % pc(51, 260))
P('')
P('#### A3. Paired fMRI by EEG result, participants with both techniques (Table S11, p19)\n')
P('| Group | N | fMRI- EEG- | fMRI- EEG+ | fMRI+ EEG- | fMRI+ EEG+ | fMRI+ total | EEG+ total | Either + | Printed kappa (95% CI) | Recomputed kappa |')
P('|---|---|---|---|---|---|---|---|---|---|---|')
def kap(a, b, c, d):
    n = a + b + c + d; po = (a + d) / n; pe = ((a + b) * (a + c) + (c + d) * (b + d)) / n ** 2; return (po - pe) / (1 - pe)
for key, nm in (('b', 'No observable response (S11b)'), ('c', 'Observable response (S11c)'), ('a', 'All (S11a)')):
    t = T11[key]; a, b = t['fmri_no']; c, d = t['fmri_yes']
    P('| %s | %d | %d | %d | %d | %d | %d | %d | %d | %.2f (%.2f, %.2f) | %.3f |' % (nm, t['N'], a, b, c, d, c + d, b + d, b + c + d, t['kappa'], t['ci'][0], t['ci'][1], kap(a, b, c, d)))
P('| Coma or vegetative state; MCS-minus; MCS-plus; emerged (each separately) | NR | NR | NR | NR | NR | NR | NR | NR | NR | NR |')
P('')
P('#### A4. Complete breakdown by technique received (main Tables 2 and 3 plus Table S11)\n')
P('| Group | fMRI only: + / - | EEG only: + / - | Both: fMRI+ EEG+ | Both: fMRI+ EEG- | Both: fMRI- EEG+ | Both: fMRI- EEG- | Any positive / N |')
P('|---|---|---|---|---|---|---|---|')
for nm, m, key in (('No observable response', m2, 'b'), ('Observable response', m3, 'c')):
    t = T11[key]; a, b = t['fmri_no']; c, d = t['fmri_yes']
    P('| %s | %d / %d | %d / %d | %d | %d | %d | %d | %d / %d |' % (nm, m['fmri_only'][1], m['fmri_only'][2], m['eeg_only'][1], m['eeg_only'][2], d, c, b, a, m['pos'], m['N']))
P('| All | 21 / 72 | 21 / 117 | 11 | 31 | 19 | 61 | 103 / 353 |')
P('')
P('#### A5. Bedside result by imaging result (Table S10, p18)\n')
P('| Table | N | CRS-R no, imaging - | CRS-R no, imaging + | CRS-R yes, imaging - | CRS-R yes, imaging + | Printed kappa (95% CI) | Recomputed kappa |')
P('|---|---|---|---|---|---|---|---|')
for key, nm in (('a', 'S10a: fMRI or EEG (either positive)'), ('b', 'S10b: fMRI'), ('c', 'S10c: EEG')):
    t = T10[key]; a, b = t['crs_no']; c, d = t['crs_yes']
    P('| %s | %d | %d | %d | %d | %d | %.2f (%.2f, %.2f) | %.3f |' % (nm, t['N'], a, b, c, d, t['kappa'], t['ci'][0], t['ci'][1], kap(a, b, c, d)))
P('')
P('#### A6. Sites (Figure S1 p3, Table S3 p11, Table S7 p15)\n')
P('| Site | N | Enrolment and stage (Figure S1) | Not in an earlier publication (Figure S1) | No observable response (Table S7) | Positive on fMRI or EEG (Table S7) | Rate, printed interval | Observable response (N minus Table S7) | Positive among observable | fMRI paradigms (Table S3) | EEG paradigms (Table S3) | EEG electrodes used |')
P('|---|---|---|---|---|---|---|---|---|---|---|---|')
for r, s3, s1 in zip(D['tableS7']['rows'], D['tableS3']['sites'], D['figS1']['sites']):
    unpub = sum(b['unpublished'] for b in s1['blocks'])
    labels = '; '.join('%s %d' % (b['label'], b['N']) for b in s1['blocks'])
    fp = 'none listed (cell blank)' if s3['fmri_paradigms'] is None else '%d: %s' % (len(s3['fmri_paradigms']), ', '.join(s3['fmri_paradigms']))
    ep = '%d: %s' % (len(s3['eeg_paradigms']), ', '.join(s3['eeg_paradigms']))
    lo = ('%.3f' % r[4]) if r[0] == 'Paris' else ('%.2f' % r[4])
    P('| %s | %d | %s | %d | %d | %d | %s [%s to %.2f] | %d | NR | %s | %s | %s |' % (r[0], s3['N'], labels, unpub, r[1], r[2], pc(r[2], r[1]), lo, r[5], s3['N'] - r[1], fp, ep, s3['eeg_electrodes']))
P('| **All** | 353 | consecutive 108; convenience 245 | 130 | 241 | 60 | %s | 112 | 43 (not split by site) | | | |' % pc(60, 241))
P('')
P('#### A7. Items requested that no opened file reports\n')
P('| Item | Status |')
P('|---|---|')
for a, b in [
 ('Technique result by four-level bedside category (coma or vegetative state, MCS-minus, MCS-plus, emerged)', 'NR. Tables S8 and S9 give the four categories only for "fMRI or EEG" combined'),
 ('Technique received and technique result by site', 'NR. Only the any-technique count per site for the no-observable-response group (Table S7). Table S3 leaves the fMRI cells blank for Columbia and Paris'),
 ('Positive counts by site for participants with an observable response', 'NR'),
 ('Counts per task or paradigm (attempted, positive)', 'NR. Table S3 lists which paradigms each site used and nothing else'),
 ('Statistical thresholds, cluster-forming values, permutation counts, classifier significance rule', 'NR. Table S3 footnote c: "EEG analytic approaches varied (see Table S2)". Table S2 lists references only'),
 ('Whether a correction spans paradigms, sessions or techniques', 'NR'),
 ('Number of paradigms run per participant', 'NR. Only the list per site (one to four per technique)'),
 ('Number of sessions per participant; number of sessions with and without a response', 'NR, although both versions of the Methods say these were database variables'),
 ('Healthy-control or other control results', 'NR in the supplement. The word "healthy" does not occur in it'),
 ('Number of repeated CRS-R, fMRI or EEG assessments set aside', 'NR. Stated to be unknown (v2 Discussion p6, L392)'),
 ('Days between CRS-R and imaging as counts', 'NR. Figure S3 is a bar chart of percentages without printed values')]:
    P('| %s | %s |' % (a, b))
print('\n'.join(out))
