#!/usr/bin/env python3
"""Compare the v1 (EMS197475) and v2 (NIHMS2018757) main texts paragraph by paragraph.
Usage: python3 -I compare_versions.py <v1_text> <v2_text>
Inputs are the plain-text renderings made by work/xml2txt.py. Output: word-level differences
for the abstract, body paragraphs, figure legend and table rows."""
import sys, re, difflib
v1 = open(sys.argv[1], encoding='utf-8').read().split('\n')
v2 = open(sys.argv[2], encoding='utf-8').read().split('\n')
def keyed(lines):
    d = {}; order = []
    for i, l in enumerate(lines, 1):
        m = re.match(r'^\[(.+?) \| p(\d+)\] (.*)$', l)
        if m:
            k = (m.group(1), int(m.group(2)))
            d[k] = (i, m.group(3)); order.append(k)
    return d, order
d1, o1 = keyed(v1); d2, o2 = keyed(v2)
print('body paragraphs: v1 %d, v2 %d' % (len(o1), len(o2)))
print('keys only in v1:', [k for k in o1 if k not in d2])
print('keys only in v2:', [k for k in o2 if k not in d1])
def worddiff(a, b):
    aw = a.split(); bw = b.split()
    sm = difflib.SequenceMatcher(None, aw, bw, autojunk=False)
    out = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != 'equal':
            out.append((tag, ' '.join(aw[max(0,i1-4):i1]), ' '.join(aw[i1:i2]), ' '.join(bw[j1:j2])))
    return out
nd = 0
for k in o1:
    if k in d2:
        l1, t1 = d1[k]; l2, t2 = d2[k]
        if t1 != t2:
            w = worddiff(t1, t2)
            if w:
                nd += 1
                print('\n=== %s | p%d (v1 L%d, v2 L%d)' % (k[0], k[1], l1, l2))
                for tag, ctx, a, b in w:
                    print('  %s after "...%s": v1 [%s] -> v2 [%s]' % (tag, ctx, a, b))
print('\nbody paragraphs with word-level differences:', nd)
# non-paragraph lines: figure, tables, abstract, supplementary material
def others(lines):
    return [(i, l) for i, l in enumerate(lines, 1) if l.strip() and not re.match(r'^\[(.+?) \| p(\d+)\] ', l)]
x1 = others(v1); x2 = others(v2)
t1 = [l for _, l in x1]; t2 = [l for _, l in x2]
sm = difflib.SequenceMatcher(None, t1, t2, autojunk=False)
print('\n=== other lines (front matter, abstract, figure, tables, references) ===')
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    A = x1[i1:i2]; B = x2[j1:j2]
    if len(A) == len(B):
        for (la, a), (lb, b) in zip(A, B):
            if re.sub(r'\s+', '', a) == re.sub(r'\s+', '', b): continue
            w = worddiff(a, b)
            print('\n-- v1 L%d vs v2 L%d: %s' % (la, lb, a[:60]))
            for tg, ctx, p, q in w[:12]:
                print('    %s after "...%s": v1 [%s] -> v2 [%s]' % (tg, ctx, p[:300], q[:300]))
    else:
        print('\n-- %s: v1 lines %s ; v2 lines %s' % (tag, [la for la, _ in A][:6], [lb for lb, _ in B][:6]))
        for la, a in A[:400]: print('   v1 L%d: %s' % (la, a[:160]))
        for lb, b in B[:60]: print('   v2 L%d: %s' % (lb, b[:160]))
