#!/usr/bin/env python3
"""Plain-text display of rates with 95% score intervals for the addendum (no plotting library is installed).
Usage: python3 -I text_bars_addendum.py"""
import math
from decimal import Decimal, ROUND_HALF_UP
def hup(k, n):
    """100*k/n to one decimal, halves rounded up (exact arithmetic, so 23/80 gives 28.8 and 33/80 gives 41.3)."""
    return (Decimal(100 * k) / Decimal(n)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
Z = 1.959963984540054
def wilson(k, n):
    p = k / n; d = 1 + Z * Z / n; c = (p + Z * Z / (2 * n)) / d
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d; return max(0, c - h), min(1, c + h)
def bar(label, k, n, width=50, scale=0.8):
    p = k / n; lo, hi = wilson(k, n)
    cells = [' '] * (width + 1)
    ip = round(p / scale * width); ilo = round(lo / scale * width); ihi = min(width, round(hi / scale * width))
    for i in range(0, ip): cells[i] = '#'
    for i in range(ip, ihi): cells[i] = ' ' if cells[i] == ' ' else cells[i]
    cells[ilo] = '['; cells[ihi] = ']'
    return '  %-44s %3d/%-3d %5s%% |%s' % (label, k, n, hup(k, n), ''.join(cells).rstrip())
L = []
prefix = len('  %-44s %3d/%-3d %5.1f%% |' % ('', 0, 0, 0.0))
hdr = [' '] * (prefix + 56)
for frac, lab in ((0.0, '0%'), (0.2, '20%'), (0.4, '40%'), (0.6, '60%'), (0.8, '80%')):
    pos = prefix + round(frac / 0.8 * 50)
    for j, ch in enumerate(lab): hdr[pos + j] = ch
L.append(''.join(hdr).rstrip())
L.append('NO OBSERVABLE RESPONSE, POSITIVE ON fMRI OR EEG, BY SITE (Table S7)')
for nm, k, n in [('Weill Cornell (convenience, chronic)', 10, 22), ('Cambridge (convenience, chronic)', 26, 70), ('Massachusetts General (mixed)', 5, 15), ('Liege (convenience, mostly chronic)', 12, 52), ('Columbia (consecutive, acute, EEG only)', 6, 39), ('Paris (consecutive, EEG only)', 1, 43)]:
    L.append(bar(nm, k, n))
L.append('EACH TECHNIQUE BY BEHAVIOURAL GROUP (Tables S8, S9, S10)')
for nm, k, n in [('fMRI, no observable response', 37, 140), ('fMRI, observable response', 26, 75), ('EEG, no observable response', 28, 180), ('EEG, observable response (23 per Table S10c)', 23, 80)]:
    L.append(bar(nm, k, n))
L.append('TESTED WITH BOTH TECHNIQUES (Table S11)')
for nm, k, n in [('no observable: positive on either', 36, 79), ('no observable: positive on fMRI', 26, 79), ('no observable: positive on EEG', 15, 79), ('no observable: positive on both', 5, 79), ('observable: positive on either', 25, 43), ('observable: positive on fMRI', 16, 43), ('observable: positive on EEG', 15, 43), ('observable: positive on both', 6, 43)]:
    L.append(bar(nm, k, n))
print('\n'.join(L))
print('  # marks the rate; [ and ] mark the 95% score interval')
