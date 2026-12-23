#!/usr/bin/env python3
"""Count surnames shared between the author list of the article under review and each opened source.
Prints counts only (no names). Surname matches can be coincidental. Run: python3 -I author_overlap.py <work_dir>"""
import re, sys, glob, os
base = sys.argv[1].rstrip('/') + '/'
def surnames(fn):
    front = open(fn, encoding='utf-8').read().split('# BODY')[0]
    return set(re.findall(r"surname : (\S.*)", front))
target = surnames(base + 'article_text.txt')
print("authors of the article under review:", len(target), "distinct surnames")
for fn in sorted(glob.glob(base + 'secondary_txt/*.txt') + glob.glob(base + 'cited_txt/*.txt')):
    s = surnames(fn)
    print(f"{os.path.basename(fn):18} distinct author surnames {len(s):3d}; shared with the article under review: {len(s & target)}")
