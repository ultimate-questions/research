#!/usr/bin/env python3
"""Compare two renderings of version 2: the copy from the PMC OAI service (first report) and the copy from the open-data mirror.
Usage: python3 -I compare_v2_copies.py <oai rendering> <mirror rendering>"""
import sys, re
a = open(sys.argv[1], encoding='utf-8').read().split('\n'); b = open(sys.argv[2], encoding='utf-8').read().split('\n')
print('lines: OAI copy %d, mirror copy %d' % (len(a), len(b)))
exact = sum(1 for x, y in zip(a, b) if x == y)
nows = [(i, x, y) for i, (x, y) in enumerate(zip(a, b), 1) if re.sub(r'\s+', '', x) != re.sub(r'\s+', '', y)]
print('lines identical as they stand: %d' % exact)
print('lines that still differ after all white space is removed: %d' % len(nows))
for i, x, y in nows:
    print('  line %d\n    OAI:    %s\n    mirror: %s' % (i, x[:230], y[:230]))
