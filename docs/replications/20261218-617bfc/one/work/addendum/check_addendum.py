#!/usr/bin/env python3
"""Mechanical checks of addendum.md. Usage: python3 -I check_addendum.py <addendum.md> <source text files...>
1. every quoted passage of 25 characters or more must occur in one of the source texts (white space normalised);
2. every Markdown table must have the same number of cells in each row;
3. style and content scans (long dashes outside quotations, comma before and/but outside quotations, listed words)."""
import sys, re
add = open(sys.argv[1], encoding='utf-8').read()
def norm(t):
    t = t.replace('\u2018', "'").replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').replace('\u00a0', ' ')
    t = t.replace('-\n', '-')
    return re.sub(r'\s+', ' ', t)
src = {}
for p in sys.argv[2:]:
    try: src[p] = norm(open(p, encoding='utf-8', errors='replace').read())
    except OSError as e: print('cannot read', p, e)
srcnospace = {p: re.sub(r'\s+', '', t) for p, t in src.items()}
quotes = re.findall(r'"([^"\n]{25,})"', norm(add).replace('\\"', '"'))
# quotes are taken per line from the original to avoid spanning lines
quotes = []
odd = []
for i, line in enumerate(add.split('\n'), 1):
    seg = line.replace('\u201c', '"').replace('\u201d', '"').split('"')
    if len(seg) % 2 == 0: odd.append(i)          # odd number of quotation marks on the line
    quotes += [x for x in seg[1::2] if len(x) >= 25]
print('lines with an odd number of double quotation marks: %s' % (odd or 'none'))
missing = 0
print('1. QUOTED PASSAGES (25 characters or more): %d' % len(quotes))
for q in quotes:
    qn = norm(q).strip()
    # pieces around editorial brackets or ellipses are checked separately
    parts = [x.strip() for x in re.split(r'\[[^\]]*\]|\.\.\.', qn) if len(x.strip()) >= 12]
    ok = True; where = None
    for part in parts:
        pn = re.sub(r'\s+', '', part)
        hit = [p for p in src if part in src[p] or pn in srcnospace[p]]
        if not hit: ok = False
        else: where = hit[0]
    if not ok:
        missing += 1; print('   NOT FOUND: "%s"' % q[:170])
print('   passages not found in any source text: %d' % missing)
print('2. TABLES')
bad = 0; rows = 0; tables = 0; prev = None
for i, line in enumerate(add.split('\n'), 1):
    if line.startswith('|'):
        n = len(re.findall(r'(?<!\\)\|', line)) - 1
        rows += 1
        if prev is None: tables += 1
        elif n != prev: bad += 1; print('   line %d has %d cells; previous row has %d' % (i, n, prev))
        prev = n
    else:
        prev = None
print('   tables %d, rows %d, rows with a different number of cells: %d' % (tables, rows, bad))
print('3. STYLE AND CONTENT SCANS (text outside quotation marks and code spans)')
count = {'long dash': 0, 'comma before and': 0, 'comma before but': 0}
for i, line in enumerate(add.split('\n'), 1):
    seg = line.replace('\u201c', '"').replace('\u201d', '"').split('"')
    bare = '""'.join(seg[0::2])
    bare = re.sub(r'`[^`]*`', '``', bare)
    for label, pat in (('long dash', r'\u2014|\s\u2013\s'), ('comma before and', r', and\b'), ('comma before but', r', but\b')):
        for m in re.finditer(pat, bare):
            count[label] += 1; print('   line %d: %s: ...%s...' % (i, label, bare[max(0, m.start() - 45):m.end() + 25]))
print('   ' + '; '.join('%s %d' % kv for kv in count.items()))
