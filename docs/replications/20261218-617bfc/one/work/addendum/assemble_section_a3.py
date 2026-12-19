#!/usr/bin/env python3
"""Assemble the tables of addendum section A3 from files produced by the other addendum scripts.
Usage: python3 -I assemble_section_a3.py <rebuilt_tables.md> <supp_checks_output.txt> <text_bars_addendum.txt>
Writes Markdown to standard output. Table names: R1 to R8 (R7 is built here from the back-calculated counts)."""
import sys, re
rebuilt, checks, bars = sys.argv[1:4]
blocks = re.split(r'(?m)^#### ', open(rebuilt, encoding='utf-8').read())
blocks = [b for b in blocks if b.strip()]
titles = {
 'A1': 'Table R1. Bedside category by fMRI result (everyone with an fMRI assessment)',
 'A2': 'Table R2. Bedside category by EEG result (everyone with an EEG assessment)',
 'A3': 'Table R3. Paired fMRI by EEG result in participants with both techniques (Table S11, Supp p19)',
 'A4': 'Table R4. Complete breakdown by technique received (main Tables 2 and 3 plus Table S11)',
 'A5': 'Table R5. Bedside result by imaging result (Table S10, Supp p18)',
 'A6': 'Table R6. Sites (Figure S1 Supp p3, Table S3 Supp p11, Table S7 Supp p15)',
 'A7': 'Table R8. Items requested that no opened file reports',
}
out = {}
for b in blocks:
    key = b[:2]
    body = b.split('\n', 1)[1].strip('\n')
    out[key] = '#### ' + titles[key] + '\n\n' + body + '\n'
# Table R7 from the back-calculated counts printed by supp_checks.py
rows = []
grab = False
for line in open(checks, encoding='utf-8'):
    if 'back-calculated counts by CRS-R total score' in line:
        grab = True; continue
    if grab:
        m = re.match(r'\s+(\d+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\d+)\s*(.*)$', line)
        if m and not line.strip().startswith('score'):
            rows.append(m.groups())
        elif rows and not m:
            break
def cell(x):
    return 'blank' if x == '.' else x
r7 = ['#### Table R7. Counts by CRS-R total score, back-calculated from the percentages of Table S6 (Supp p14)', '',
      '| CRS-R total | No observable response, imaging positive | Observable response, imaging positive | No observable response, imaging negative | Observable response, imaging negative | All | Positive rate, no observable response |',
      '|---|---|---|---|---|---|---|']
tot = [0, 0, 0, 0, 0]
for s, a, b, c, d, t, rate in rows:
    for i, x in enumerate((a, b, c, d)):
        if x != '.': tot[i] += int(x)
    tot[4] += int(t)
    r7.append('| %s | %s | %s | %s | %s | %s | %s |' % (s, cell(a), cell(b), cell(c), cell(d), t, rate.strip() or 'no participant in this group'))
r7.append('| **Sum** | %d | %d | %d | %d | %d | 60/241 = 24.9%% |' % tuple(tot))
out['R7'] = '\n'.join(r7) + '\n'
for k in ('A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'R7', 'A7'):
    print(out[k])
print('#### Display. Rates with 95% score intervals (plain text)\n')
print('```')
print(open(bars, encoding='utf-8').read().rstrip('\n'))
print('```')
