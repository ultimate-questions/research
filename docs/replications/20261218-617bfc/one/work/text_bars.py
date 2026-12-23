#!/usr/bin/env python3
"""Plain-text display of response rates with 95% score intervals. Counts from Tables 2-3 of PMC7617195.2.
Scale: one character = 2 percentage points; '#' = point estimate bar; '[' and ']' = interval limits.
Run: python3 -I text_bars.py > text_bars.txt"""
import math
def si(k, n, z=1.959963984540054):
    p = k/n; d = 1+z*z/n; c = (p+z*z/(2*n))/d; h = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return c-h, c+h
rows = [('BEDSIDE CATEGORY (any technique received)', None, None),
        ('Coma or vegetative state', 28, 140), ('Minimally conscious state-minus', 32, 101), ('Minimally conscious state-plus', 26, 77), ('Emerged from minimally conscious', 17, 35),
        ('NO OBSERVABLE RESPONSE, BY TECHNIQUE RECEIVED', None, None),
        ('fMRI only', 11, 61), ('EEG only', 13, 101), ('fMRI and EEG (either positive)', 36, 79),
        ('OBSERVABLE RESPONSE, BY TECHNIQUE RECEIVED', None, None),
        ('fMRI only', 10, 32), ('EEG only', 8, 37), ('fMRI and EEG (either positive)', 25, 43),
        ('NO OBSERVABLE RESPONSE, BY ETIOLOGY', None, None),
        ('Brain trauma', 39, 108), ('Cardiac arrest or hypoxia', 4, 45), ('SAH, IVH, ICH or stroke', 9, 48), ('Other', 8, 40),
        ('NO OBSERVABLE RESPONSE, BY TIMING OF CRS-R', None, None),
        ('<28 days after injury', 12, 72), ('>=28 days after injury', 48, 169)]
W = 40
print('%-34s %-9s %-6s 0%%       20%%       40%%       60%%       80%%' % ('', 'count', 'rate'))
for lab, k, n in rows:
    if k is None:
        print(lab); continue
    p = k/n; lo, hi = si(k, n)
    line = [' ']*(W+1)
    for i in range(int(round(p*100/2))): line[i] = '#'
    a, b = int(round(lo*100/2)), int(round(hi*100/2))
    line[min(a, W)] = '['; line[min(b, W)] = ']'
    print('  %-32s %3d/%-5d %5.1f%% |%s' % (lab, k, n, 100*p, ''.join(line).rstrip()))
