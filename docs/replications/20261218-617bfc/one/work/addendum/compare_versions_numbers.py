#!/usr/bin/env python3
"""Compare the numbers in version 1 (EMS197475) and version 2 (NIHMS2018757) of the main text, section by section.
Usage: python3 -I compare_versions_numbers.py <v1 text> <v2 text>
Inputs are the renderings made by work/xml2txt.py. Reference-citation superscripts are run together with words in
these renderings, so tokens are taken only where a digit starts after a space, bracket or dash."""
import sys, re
from collections import Counter
def load(p):
    L = open(p, encoding='utf-8').read().split('\n'); sec = {}
    for i, l in enumerate(L, 1):
        m = re.match(r'^\[(.+?) \| p(\d*)\] (.*)$', l)
        if not m: continue
        k = m.group(1).upper()
        if k.startswith('ABSTRACT'): g = 'Abstract'
        elif k.startswith('INTRODUCTION') or k.startswith('(TOP)'): g = 'Introduction'
        elif k.startswith('METHODS'): g = 'Methods'
        elif k.startswith('RESULTS'): g = 'Results'
        elif k.startswith('DISCUSSION'): g = 'Discussion'
        else: continue
        sec.setdefault(g, []).append((i, m.group(3)))
    return sec
def nums(text):
    text = re.sub(r'(?<=[a-z\)\.,;])\d+(?:[,–-]\d+)*(?=[\s\.,;]|$)', ' ', text)   # drop citation superscripts glued to words
    toks = re.findall(r'(?<![\w.])\d+(?:\.\d+)?%?', text)
    return Counter(toks)
a = load(sys.argv[1]); b = load(sys.argv[2])
for g in ('Abstract', 'Introduction', 'Methods', 'Results', 'Discussion'):
    ta = ' '.join(t for _, t in a.get(g, [])); tb = ' '.join(t for _, t in b.get(g, []))
    na = nums(ta); nb = nums(tb)
    print('== %s: v1 %d paragraphs (%d words), v2 %d paragraphs (%d words)' % (g, len(a.get(g, [])), len(ta.split()), len(b.get(g, [])), len(tb.split())))
    only_a = sorted((na - nb).elements(), key=lambda x: float(x.rstrip('%')))
    only_b = sorted((nb - na).elements(), key=lambda x: float(x.rstrip('%')))
    print('   number tokens only in v1:', only_a)
    print('   number tokens only in v2:', only_b)
