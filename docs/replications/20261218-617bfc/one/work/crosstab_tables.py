#!/usr/bin/env python3
"""Build the cross-tabulations that the main text of PMC7617195.2 supports, with unreported cells marked explicitly.
Legend: a number is a count printed in, or forced by addition/subtraction from, Tables 1-3;
        'NR-S' = not reported in the main text; the main text says the breakdown is in the supplementary appendix (not obtained);
        'NR'   = not reported in any accessible source;
        '0'    = a reported or arithmetically forced zero.
Run: python3 -I crosstab_tables.py > crosstab_tables.md"""
def pct(k, n): return '%.1f%%' % (100*k/n)

print('### X1. Bedside category (4 levels) by any-imaging response (Tables 1, 2, 3)\n')
print('| Bedside category (CRS-R) | N | Response on fMRI and/or EEG | No response | Row % responding |')
print('|---|---|---|---|---|')
rows = [('Coma or vegetative state', 140, 28, 112), ('Minimally conscious state-minus', 101, 32, 69), ('Minimally conscious state-plus', 77, 26, 51), ('Emerged from minimally conscious state', 35, 17, 18)]
for lab, n, r, nr in rows: print('| %s | %d | %d | %d | %s |' % (lab, n, r, nr, pct(r, n)))
print('| **No observable response (first two rows)** | 241 | 60 | 181 | %s |' % pct(60, 241))
print('| **Observable response (last two rows)** | 112 | 43 | 69 | %s |' % pct(43, 112))
print('| **All** | 353 | 103 | 250 | %s |' % pct(103, 353))

print('\n### X2. Behavioural group (2 levels) by technique received by response (Tables 2, 3)\n')
print('| Group | Technique received | N | Response (any technique received) | No response | Row % |')
print('|---|---|---|---|---|---|')
g = [('No observable response', [('fMRI only', 61, 11, 50), ('EEG only', 101, 13, 88), ('fMRI and EEG', 79, 36, 43)]),
     ('Observable response', [('fMRI only', 32, 10, 22), ('EEG only', 37, 8, 29), ('fMRI and EEG', 43, 25, 18)])]
for grp, lst in g:
    for lab, n, r, nr in lst: print('| %s | %s | %d | %d | %d | %s |' % (grp, lab, n, r, nr, pct(r, n)))
print('| All | fMRI only | 93 | 21 | 72 | %s |' % pct(21, 93))
print('| All | EEG only | 138 | 21 | 117 | %s |' % pct(21, 138))
print('| All | fMRI and EEG | 122 | 61 | 61 | %s |' % pct(61, 122))

print('\n### X3. Bedside category (4 levels) by each test modality: tested / positive, with missing cells explicit\n')
print('| Bedside category | N | fMRI tested | fMRI positive | EEG tested | EEG positive | Both tested | Positive on both | Positive on fMRI only (of both-tested) | Positive on EEG only (of both-tested) | Negative on all techniques received |')
print('|---|---|---|---|---|---|---|---|---|---|---|')
for lab, n, r, nr in rows:
    print('| %s | %d | NR-S | NR-S | NR-S | NR-S | NR-S | NR-S | NR-S | NR-S | %d |' % (lab, n, nr))
print('| No observable response (coma/VS + MCS-minus) | 241 | 140 (= 61 + 79) | 11 + x1; x1 NR-S; bounds 11 to 47 | 180 (= 101 + 79) | 13 + y1; y1 NR-S; bounds 13 to 49 | 79 | NR-S (a1) | NR-S (b1) | NR-S (c1) | 181 (= 50 + 88 + 43) |')
print('| Observable response (MCS-plus + emerged) | 112 | 75 (= 32 + 43) | 10 + x2; x2 NR-S; bounds 10 to 35 | 80 (= 37 + 43) | 8 + y2; y2 NR-S; bounds 8 to 33 | 43 | NR-S (a2) | NR-S (b2) | NR-S (c2) | 69 (= 22 + 29 + 18) |')
print('| All | 353 | 215 | NR-S; bounds 21 to 82 | 260 | NR-S; bounds 21 to 82 | 122 | NR-S | NR-S | NR-S | 250 |')
print('\nConstraints forced by the main text: a1 + b1 + c1 = 36 and x1 = a1 + b1, y1 = a1 + c1; a2 + b2 + c2 = 25 and x2 = a2 + b2, y2 = a2 + c2.')
print('The main text (Results > Findings in participants without/with an observable response) places these breakdowns in Tables S8 and S9.')

print('\n### X4. Other subgroup counts (Tables 2, 3); response = any technique received\n')
print('| Group | Subgroup | N | Response | No response | Row % |')
print('|---|---|---|---|---|---|')
sub = [('No observable response', [('CRS-R <28 days after injury', 72, 12, 60), ('CRS-R >=28 days after injury', 169, 48, 121), ('Brain trauma', 108, 39, 69), ('Cardiac arrest or hypoxia', 45, 4, 41), ('SAH, IVH, ICH or stroke', 48, 9, 39), ('Other etiology', 40, 8, 32), ('Male', 146, 39, 107), ('Female', 93, 21, 72), ('Sex missing', 2, 0, 2)]),
       ('Observable response', [('CRS-R <28 days after injury', 18, 10, 8), ('CRS-R >=28 days after injury', 94, 33, 61), ('Brain trauma', 68, 30, 38), ('Cardiac arrest or hypoxia', 12, 1, 11), ('SAH, IVH, ICH or stroke', 17, 9, 8), ('Other etiology', 15, 3, 12), ('Male', 80, 30, 50), ('Female', 32, 13, 19)])]
for grp, lst in sub:
    for lab, n, r, nr in lst: print('| %s | %s | %d | %d | %d | %s |' % (grp, lab, n, r, nr, pct(r, n)))
print('| Observable response | Sex missing | 0 (forced: 80 + 32 = 112; no row printed in Table 3) | 0 | 0 | - |')
print('\nBy study site: NR-S (Table S7). Main text gives only the range across sites, 2 to 45% (Discussion p4).')
print('By CRS-R total or subscale score: NR-S (Figures S4-S6, Table S6). By task (e.g. tennis imagery, hand imagery, hand movement): NR-S. By number of sessions or tasks attempted: NR-S.')

print('\n### X5. Expected false positives among the 60 under a nominal 5% per-technique error rate\n')
a = 0.05
fs, fb = 162*a, 79*(1-(1-a)**2)
print('If no participant could follow commands: single-technique participants 162 x 0.05 = %.1f; both-technique participants 79 x (1 - 0.95^2) = %.1f; total %.1f of 241 (%.1f%%).' % (fs, fb, fs+fb, 100*(fs+fb)/241))
print('Share of observed positives this would represent: single %.1f/24 = %.0f%%; both %.1f/36 = %.0f%%; all %.1f/60 = %.0f%%.' % (fs, 100*fs/24, fb, 100*fb/36, fs+fb, 100*(fs+fb)/60))
print('If a fraction pi truly can follow commands, expected false positives scale by (1 - pi): pi = 0.2 -> %.1f; pi = 0.4 -> %.1f.' % (0.8*(fs+fb), 0.6*(fs+fb)))
