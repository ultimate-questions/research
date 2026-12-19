#!/usr/bin/env python3
"""Print context around regex matches in a text file. Usage: ctx.py <file> <regex> [before] [after] [max]"""
import re, sys
fn, pat = sys.argv[1], sys.argv[2]
b = int(sys.argv[3]) if len(sys.argv) > 3 else 200
a = int(sys.argv[4]) if len(sys.argv) > 4 else 300
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 12
n = 0
last_end = -1
for i, line in enumerate(open(fn, encoding="utf-8", errors="replace"), 1):
    last_end = -1
    for m in re.finditer(pat, line, flags=re.I):
        if m.start() < last_end:
            continue
        s, e = max(0, m.start() - b), min(len(line), m.end() + a)
        print(f"[line {i}] ...{line[s:e].strip()}...")
        last_end = e
        n += 1
        if n >= mx:
            sys.exit(0)
