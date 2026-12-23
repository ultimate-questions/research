#!/usr/bin/env python3
"""Check every count and percentage in Tables 1 to 3 of version 1 (EMS197475) and compare the counts with version 2.
Usage: python3 -I v1_table_checks.py <v1 text> <v2 text>"""
import sys, re
from decimal import Decimal, ROUND_HALF_UP
def rhu(x, nd): return float(Decimal(repr(x)).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP))
def tables(path):
    T = {}; cur = None
    for i, l in enumerate(open(path, encoding='utf-8').read().split('\n'), 1):
        m = re.match(r'^## TABLE-WRAP id=(T\d)', l)
        if m: cur = m.group(1); T[cur] = []; continue
        if cur and l.startswith('  ROW: '):
            cells = [re.sub(r'\{[a-z]+=\d+\}', '', c).strip() for c in l[7:].split(' | ')]
            T[cur].append((i, cells))
        elif l.startswith('## ') or l.startswith('# '): cur = None
    return T
v1 = tables(sys.argv[1]); v2 = tables(sys.argv[2])
Ns = {'T1': [353], 'T2': [241, 60, 181], 'T3': [112, 43, 69]}
fails = 0; checked = 0
for t in ('T1', 'T2', 'T3'):
    print('== version 1, Table %s' % t[1])
    for ln, cells in v1[t]:
        label = cells[0]
        for ci, cell in enumerate(cells[1:]):
            for k, p in re.findall(r'(\d+) \((\d+(?:\.\d+)?)%?\)', cell):
                if ci >= len(Ns[t]): continue
                n = Ns[t][ci]; k = int(k); pv = float(p); nd = len(p.split('.')[1]) if '.' in p else 0
                comp = 100 * k / n; checked += 1
                ok = abs(rhu(comp, nd) - pv) < 1e-9
                if not ok:
                    fails += 1
                    alt = ''
                    if t == 'T1': alt = '; with 351 (non-missing) as denominator %.1f%%' % (100 * k / 351)
                    print('   FAIL L%d row "%s" column %d: %d/%d = %.2f%%; printed %s%%%s' % (ln, label or '(blank label)', ci + 1, k, n, comp, p, alt))
print('version 1: %d count-percentage pairs checked, %d do not reproduce' % (checked, fails))
# counts v1 vs v2
def counts(T):
    out = []
    for t in ('T1', 'T2', 'T3'):
        for ln, cells in T[t]:
            for cell in cells[1:]:
                out += [int(k) for k, p in re.findall(r'(\d+) ?\((\d+(?:\.\d+)?)%?\)', cell)]
    return out
c1 = counts(v1); c2 = counts(v2)
print('counts followed by a percentage: v1 %d, v2 %d; identical multisets: %s' % (len(c1), len(c2), sorted(c1) == sorted(c2)))
if sorted(c1) != sorted(c2):
    from collections import Counter
    a = Counter(c1); b = Counter(c2); print('   only v1:', sorted((a - b).elements()), ' only v2:', sorted((b - a).elements()))
