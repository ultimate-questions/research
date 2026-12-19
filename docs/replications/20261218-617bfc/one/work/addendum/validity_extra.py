#!/usr/bin/env python3
"""Further calculations for addendum section A5 (standard library only). Usage: python3 -I validity_extra.py
All counts are typed in below with their source table; nothing is read from downloaded files."""
import math
Z = 1.959963984540054
def wilson(k, n):
    p = k / n; d = 1 + Z * Z / n; c = (p + Z * Z / (2 * n)) / d
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d
    return 100 * max(0, c - h), 100 * min(1, c + h)
def fisher(a, b, c, d):
    """two-sided Fisher exact P for [[a,b],[c,d]] (sum of tables no more probable than the observed one)"""
    r1, r2, c1, n = a + b, c + d, a + c, a + b + c + d
    def pr(x): return math.comb(r1, x) * math.comb(r2, c1 - x) / math.comb(n, c1)
    p0 = pr(a); lo, hi = max(0, c1 - r2), min(r1, c1)
    return min(1.0, sum(pr(x) for x in range(lo, hi + 1) if pr(x) <= p0 * (1 + 1e-9)))
def rate(label, k, n):
    lo, hi = wilson(k, n)
    print('  %-78s %3d/%-3d = %5.1f%% (95%% score interval %.1f to %.1f)' % (label, k, n, 100 * k / n, lo, hi))
def cmp(label, k1, n1, k2, n2):
    print('  %-78s %d/%d (%.1f%%) vs %d/%d (%.1f%%); exact-test P = %.3g' % (label, k1, n1, 100 * k1 / n1, k2, n2, 100 * k2 / n2, fisher(k1, n1 - k1, k2, n2 - k2)))

print('1. WHAT EACH OF THE 60 POSITIVES WITHOUT OBSERVABLE COMMAND-FOLLOWING RESTS ON (main Table 2 and Table S11b)')
f_only_tested_pos, e_only_tested_pos = 11, 13          # main Table 2
both_pp, both_f_only, both_e_only = 5, 21, 10          # Table S11b
sole_f = f_only_tested_pos + both_f_only; sole_e = e_only_tested_pos + both_e_only
print('  positive on fMRI and the only positive evidence is fMRI: %d (%d tested with fMRI only + %d tested with both, EEG negative)' % (sole_f, f_only_tested_pos, both_f_only))
print('  positive on EEG and the only positive evidence is EEG:   %d (%d tested with EEG only + %d tested with both, fMRI negative)' % (sole_e, e_only_tested_pos, both_e_only))
print('  positive on both techniques:                              %d' % both_pp)
print('  check: %d + %d + %d = %d' % (sole_f, sole_e, both_pp, sole_f + sole_e + both_pp))
print('  of the 60: %.1f%% fMRI alone, %.1f%% EEG alone, %.1f%% both' % (100 * sole_f / 60, 100 * sole_e / 60, 100 * both_pp / 60))
print('  positive on one technique and NOT TESTED on the other: %d; positive on one and NEGATIVE on the other: %d; positive on both: %d' % (f_only_tested_pos + e_only_tested_pos, both_f_only + both_e_only, both_pp))
print()
print('2. BOUNDS ON HOW MUCH OF THE HEADLINE CAN REST ON EEG AT THE FOUR SITES WITH BOTH TECHNIQUES')
print('  Assumption (inference from blank fMRI cells in Table S3): Columbia and Paris ran EEG only, so their 7 positives (Table S7) are EEG positives')
cp_pos, cp_n = 7, 82
e_only_tested_pos_four = e_only_tested_pos - cp_pos
sole_e_four = e_only_tested_pos_four + both_e_only
print('  EEG-only-tested positives at the other four sites: %d - %d = %d; plus dual-tested with EEG as the only positive: %d; total %d' % (e_only_tested_pos, cp_pos, e_only_tested_pos_four, both_e_only, sole_e_four))
print('  So between 0 and %d of the 60 rest solely on an EEG result from Cambridge or Liege (the two sites whose EEG method reference is the 2011 Lancet study);' % sole_e_four)
print('  the split of those %d among Weill Cornell, Massachusetts General, Cambridge and Liege is not reported.' % sole_e_four)
rate('headline as published', 60, 241)
rate('headline without the positives that rest solely on EEG at the four sites (lower bound of the effect)', 60 - sole_e_four, 241)
rate('headline counting fMRI evidence only, among those who had fMRI', 37, 140)
rate('EEG positives at the four sites (28 - 7 of 180 - 82)', 28 - cp_pos, 180 - cp_n)
print()
print('3. SITE GROUPS (Table S7)')
rate('Columbia + Paris (consecutive enrolment, EEG paradigm only)', 7, 82)
rate('Weill Cornell + Massachusetts General + Cambridge + Liege', 53, 159)
rate('Weill Cornell + Cambridge + Liege (convenience enrolment)', 48, 144)
rate('single-technique participants at the four sites (11 fMRI-only + 6 EEG-only positives of 61 + 19)', 17, 80)
rate('EEG-only-tested at the four sites', 6, 19)
rate('fMRI-only-tested (all at the four sites)', 11, 61)
print('  share of the 60 positives from Cambridge: %d/60 = %.1f%%; from Cambridge + Liege: %d/60 = %.1f%%' % (26, 100 * 26 / 60, 38, 100 * 38 / 60))
print('  share of the 241 from Cambridge: %d/241 = %.1f%%; from Cambridge + Liege: %d/241 = %.1f%%' % (70, 100 * 70 / 241, 122, 100 * 122 / 241))
print('  participants attributed by Figure S1 to the 2011 Lancet study: 9 + 2 + 24 = 35; to the 2012 Neurology study: 7; together 42 of 353 = %.1f%%' % (100 * 42 / 353))
print()
print('4. CRS-R TOTAL SCORE 7 TO 10 AGAINST OTHER SCORES, NO OBSERVABLE COMMAND-FOLLOWING (Table S6 counts)')
A = [2, 1, 2, 8, 2, 2, 5, 10, 5, 9, 7, 4, 2, 1]; C = [6, 10, 6, 12, 11, 19, 33, 28, 16, 12, 12, 8, 4, 4]
k1 = sum(A[7:11]); n1 = k1 + sum(C[7:11]); k2 = sum(A) - k1; n2 = sum(A) + sum(C) - n1
cmp('score 7-10 vs other scores (0-6 and 11-13)', k1, n1, k2, n2)
print('  share of the 241 with a score of 7 to 10: %d/241 = %.1f%%; share of the 60 positives: %d/60 = %.1f%%' % (n1, 100 * n1 / 241, k1, 100 * k1 / 60))
print()
print('5. ACUTE BLOCKS OF FIGURE S1 (labelled acute; Table S3 footnote a defines acute as under 28 days)')
blocks = {'Columbia': 39, 'Massachusetts General (consecutive)': 15, 'Massachusetts General (convenience)': 2, 'Liege': 12, 'Paris': 22}
print('  ' + '; '.join('%s %d' % kv for kv in blocks.items()) + '; sum %d (Table 1: 90 assessed under 28 days)' % sum(blocks.values()))
print('  Columbia share of the acute blocks: %d/90 = %.1f%%' % (39, 100 * 39 / 90))
print('  no observable command-following and under 28 days (Table 2): 72, of whom 12 positive; Columbia supplies 39 with 6 positive; the rest %d with %d positive' % (72 - 39, 12 - 6))
cmp('under 28 days: Columbia vs the other sites', 6, 39, 6, 33)
cmp('all without observable command-following: under 28 days vs 28 days or more', 12, 72, 48, 169)
cmp('same, Columbia set aside from the early group', 6, 33, 48, 169)
print()
print('6. HOW MUCH OF THE POOLED DIFFERENCE BETWEEN BEDSIDE GROUPS CAN COME FROM SITE MIX (Tables S7 and S3; main Table 3)')
pooled = 100 * 43 / 112 - 100 * 60 / 241
lo = 100 * 32 / 101 - 100 * 53 / 159; hi = 100 * 43 / 101 - 100 * 53 / 159
print('  pooled: 43/112 - 60/241 = %.1f points' % pooled)
print('  four sites other than Columbia and Paris: observable between 32/101 and 43/101 (Paris positives not reported), no observable 53/159')
print('  difference inside those four sites: between %.1f and %.1f points; so at least %.1f of the %.1f pooled points come from site mix' % (lo, hi, pooled - hi, pooled))
