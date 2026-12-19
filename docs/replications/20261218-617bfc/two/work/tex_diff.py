#!/usr/bin/env python3
"""Word-level differences between two TeX files (whitespace-insensitive).
Usage: python3 -I tex_diff.py old.tex new.tex"""
import difflib, re, sys
a = open(sys.argv[1], encoding='utf-8', errors='replace').read()
b = open(sys.argv[2], encoding='utf-8', errors='replace').read()
wa, wb = re.findall(r'\S+', a), re.findall(r'\S+', b)
sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != 'equal':
        n += 1
        print(f"[{n}] {tag.upper()}")
        print("   old:", ' '.join(wa[max(0, i1-6):i2+6])[:900])
        print("   new:", ' '.join(wb[max(0, j1-6):j2+6])[:1100])
print(f"total differing word runs: {n};  words old/new: {len(wa)}/{len(wb)}")
