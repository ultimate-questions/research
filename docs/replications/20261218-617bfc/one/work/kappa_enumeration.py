#!/usr/bin/env python3
"""What the reported kappa coefficients imply about the unreported fMRI x EEG tables.
Inputs from the main text of PMC7617195.2 only:
  - no observable response, both techniques: n = 79, positive on either = 36, negative on both = 43 (Table 2)
  - observable response, both techniques:    n = 43, positive on either = 25, negative on both = 18 (Table 3)
  - 'Kappa coefficients ranged from 0.09 to 0.15 for agreement between ... CRS-R findings and ... fMRI or EEG findings
     and from 0.02 to 0.04 for agreement between ... fMRI findings and EEG findings (Tables S10 and S11)' (Results > Agreement p1)
The fMRI x EEG tables themselves are in the supplementary appendix (Tables S8-S11), which could not be obtained.
Unknowns per group: a = positive on both, b = fMRI-positive only, c = EEG-positive only, with a + b + c fixed.
Run: python3 -I kappa_enumeration.py > kappa_enumeration_output.txt"""
import math

def kappa(a, b, c, d):
    n = a+b+c+d
    po = (a+d)/n
    pe = ((a+b)*(a+c) + (c+d)*(b+d))/(n*n)
    return (po-pe)/(1-pe) if pe < 1 else float('nan')

def enum(pos, d):
    out = []
    for a in range(pos+1):
        for b in range(pos-a+1):
            c = pos-a-b
            out.append((a, b, c, kappa(a, b, c, d)))
    return out

LO, HI = 0.015, 0.045   # anything that rounds to 0.02, 0.03 or 0.04
print('1. fMRI x EEG tables in the both-technique subgroups that give kappa in [%.3f, %.3f)' % (LO, HI))
for label, pos, d in [('no observable response (n=79; 36 either-positive, 43 double-negative)', 36, 43),
                      ('observable response (n=43; 25 either-positive, 18 double-negative)', 25, 18),
                      ('pooled (n=122; 61 either-positive, 61 double-negative)', 61, 61)]:
    sols = [s for s in enum(pos, d) if LO <= s[3] < HI]
    As = sorted(set(s[0] for s in sols))
    print('  %s' % label)
    print('    feasible tables: %d of %d; double-positive count a ranges over %s' % (len(sols), len(enum(pos, d)), As))
    if As:
        print('    => at most %d of the %d either-positive participants were positive on BOTH techniques; at least %d (%.0f%%) were positive on one and negative on the other' % (max(As), pos, pos-max(As), 100*(pos-max(As))/pos))
    for a in As:
        bs = sorted((s[1], s[2], round(s[3], 3)) for s in sols if s[0] == a)
        print('      a=%2d: %d tables, e.g. (fMRI-only+, EEG-only+, kappa) %s ... %s' % (a, len(bs), bs[0], bs[-1]))
    # kappa range for all tables for context
    allk = [s[3] for s in enum(pos, d)]
    print('    for context, kappa over all conceivable tables ranges from %.2f to %.2f' % (min(allk), max(allk)))

print()
print('2. Joint constraint with the CRS-R kappas (0.09-0.15), under one reading of the text:')
print('   kappa(CRS-R observable response yes/no, fMRI response) over all 215 with fMRI and')
print('   kappa(CRS-R observable response yes/no, EEG response) over all 260 with EEG, each rounding into 0.09..0.15;')
print('   fMRI-vs-EEG kappa in each behavioural group separately rounding into 0.02..0.04.')
# single-technique counts from Tables 2 and 3
f_only = {'nor': (11, 61), 'or': (10, 32)}
e_only = {'nor': (13, 101), 'or': (8, 37)}
count = 0; ranges = {'a1': set(), 'a2': set(), 'x1': set(), 'y1': set(), 'x2': set(), 'y2': set()}
sol1 = [s for s in enum(36, 43) if LO <= s[3] < HI]
sol2 = [s for s in enum(25, 18) if LO <= s[3] < HI]
for a1, b1, c1, k1 in sol1:
    x1, y1 = a1+b1, a1+c1           # fMRI+ and EEG+ counts among NOR with both
    for a2, b2, c2, k2 in sol2:
        x2, y2 = a2+b2, a2+c2
        # CRS-R (rows: OR yes / no) vs fMRI (+/-): OR with fMRI = 32+43 = 75; NOR with fMRI = 61+79 = 140
        kf = kappa(10+x2, 75-(10+x2), 11+x1, 140-(11+x1))
        ke = kappa(8+y2, 80-(8+y2), 13+y1, 180-(13+y1))
        if 0.085 <= kf < 0.155 and 0.085 <= ke < 0.155:
            count += 1
            ranges['a1'].add(a1); ranges['a2'].add(a2); ranges['x1'].add(x1); ranges['y1'].add(y1); ranges['x2'].add(x2); ranges['y2'].add(y2)
print('   jointly feasible table pairs:', count)
for k, lab in [('a1', 'no observable response: positive on both techniques'), ('x1', 'no observable response, both-technique subgroup: fMRI-positive'), ('y1', 'no observable response, both-technique subgroup: EEG-positive'),
               ('a2', 'observable response: positive on both techniques'), ('x2', 'observable response, both-technique subgroup: fMRI-positive'), ('y2', 'observable response, both-technique subgroup: EEG-positive')]:
    v = sorted(ranges[k])
    print('   %-66s min %s max %s' % (lab, v[0] if v else None, v[-1] if v else None))
print('   The reported kappas therefore do not pin the tables down; they bound the double-positive counts.')

print()
print('3. What a latent-class account predicts for fMRI-vs-EEG kappa')
print('   Model: a fraction pi of the both-technique subgroup can follow commands; each technique detects it with sensitivity s')
print('   (independently given status) and has false-positive probability f in those who cannot.')
print('   Constraint used: P(either positive) = 36/79 = %.3f (no observable response, both techniques).' % (36/79))
target = 36/79
print('   pi     f      s(solved)  P(f+)   P(both+)  expected double-positives of 79   kappa')
for f in [0.0, 0.05, 0.10, 0.15, 0.20, 0.262]:
    for pi in [0.25, 0.456, 0.60, 0.80, 1.00]:
        # solve s in [0,1]: pi*(1-(1-s)^2) + (1-pi)*(1-(1-f)^2) = target
        rest = target - (1-pi)*(1-(1-f)**2)
        if pi == 0: continue
        q = rest/pi
        if q < 0 or q > 1:
            continue
        s = 1-math.sqrt(1-q)
        p1 = pi*s + (1-pi)*f
        p11 = pi*s*s + (1-pi)*f*f
        po = p11 + (1 - 2*p1 + p11)
        pe = p1*p1 + (1-p1)**2
        k = (po-pe)/(1-pe)
        print('   %.3f  %.3f  %.3f      %.3f   %.3f     %5.1f                            %5.2f' % (pi, f, s, p1, p11, 79*p11, k))
print('   Reading: with perfectly specific tests (f = 0), kappa near zero requires pi near 1 (nearly everyone tested with both')
print('   techniques able to follow commands, each technique detecting about a quarter of them); with pi well below 1, a kappa')
print('   of 0.02-0.04 requires f close to the single-technique positive rate, i.e. positives that are mostly not shared signal.')
print('   A third account, real but fluctuating capacity tested on different occasions, also lowers kappa; the counts cannot separate these.')

print()
print('4. Robustness of the double-positive bound to the kappa value assumed (in case the reported range was computed differently)')
print('   group                         kappa < 0.045   kappa < 0.10   kappa < 0.155   kappa < 0.25')
for label, pos, d in [('no observable response (36+43)', 36, 43), ('observable response (25+18)   ', 25, 18), ('pooled (61+61)                ', 61, 61)]:
    row = []
    for hi in [0.045, 0.10, 0.155, 0.25]:
        row.append(max(s[0] for s in enum(pos, d) if s[3] < hi))
    print('   %s   max a = %2d      max a = %2d     max a = %2d      max a = %2d' % (label, row[0], row[1], row[2], row[3]))
print('   (max a = largest number positive on BOTH techniques compatible with a kappa below the stated value)')
