#!/usr/bin/env python3
"""Small additional figures quoted in report.md. Inputs: main-text counts of PMC7617195.2; healthy-participant counts as stated in the
abstracts or full texts of the cited validation studies that could be opened (see report section 3.2).
Run: python3 -I extra_numbers.py > extra_numbers_output.txt"""
from scipy import stats
import math
print('uninterpretable 16 of 374 (= 353 + 16 + 5) = %.1f%%' % (100*16/374))
print('no CRS-R score 61/478 = %.1f%%; no task-based data 43/478 = %.1f%%; all exclusions 125/478 = %.1f%%' % (100*61/478, 100*43/478, 100*125/478))
print('MCS-minus share of the 60: 32/60 = %.1f%%; coma/VS share 28/60 = %.1f%%' % (100*32/60, 100*28/60))
print('overlap stated by the 2026 individual-participant meta-analysis: 170/353 = %.1f%%' % (100*170/353))
s_or = 1-math.sqrt(1-25/43); s_nor = 1-math.sqrt(1-36/79)
print('per-technique positive rate implied by the either-positive rate if the two techniques were independent and equal:')
print('   observable response, both techniques: solve 1-(1-s)^2 = 25/43 -> s = %.3f' % s_or)
print('   no observable response, both techniques: solve 1-(1-s)^2 = 36/79 -> s = %.3f' % s_nor)
print('   ratio no-observable/observable: single-technique %.3f/%.3f = %.2f ; both-technique %.3f/%.3f = %.2f' % (24/162, 18/69, (24/162)/(18/69), s_nor, s_or, s_nor/s_or))
print('   expected double positives under independence: no observable response 79*s^2 = %.1f ; observable response 43*s^2 = %.1f' % (79*s_nor**2, 43*s_or**2))
print()
print('Healthy-participant response counts in opened sources (exact binomial 95% intervals):')
for lab, k, n in [('motor imagery, lower figure, 2017 acute TBI study abstract (68.8% of 16)', 11, 16), ('motor imagery, upper figure, same abstract (75.0% of 16)', 12, 16),
                  ('2011 EEG cohort study as described in the 2015 diagnostic-error paper (75%, n = 9 of 12)', 9, 12), ('2018 EEG characterisation study abstract (all 15)', 15, 15),
                  ('2022 acute EEG cohort full text (all 14)', 14, 14), ('2011 EEG spectral analysis study full text (5 of 5)', 5, 5)]:
    lo = 0.0 if k == 0 else stats.beta.ppf(0.025, k, n-k+1); hi = 1.0 if k == n else stats.beta.ppf(0.975, k+1, n-k)
    print('   %-92s %2d/%-2d = %5.1f%%  interval %4.1f-%5.1f' % (lab, k, n, 100*k/n, 100*lo, 100*hi))
print()
print('How many negative-control participants would be needed to bound the false-positive rate (zero positives observed):')
for n in [5, 16, 50, 100, 300]:
    print('   0 of %3d positive -> one-sided 95%% upper bound on the per-participant false-positive rate = %.1f%%' % (n, 100*(1-0.05**(1/n))))
