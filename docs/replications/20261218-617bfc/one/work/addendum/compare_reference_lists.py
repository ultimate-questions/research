#!/usr/bin/env python3
"""Compare the numbered reference lists of version 1 and version 2 of the main text.
Usage: python3 -I compare_reference_lists.py <v1 text> <v2 text>
Prints, for each reference number, the journal-year fragment found in each version and whether the entries match.
Author names are not printed."""
import sys, re
def refs(path):
    d = {}
    for l in open(path, encoding='utf-8'):
        m = re.match(r'^REF R(\d+): (.*)$', l.rstrip('\n'))
        if m: d[int(m.group(1))] = m.group(2)
    return d
def key(s):
    m = re.search(r'10\.\d{4,9}/[^\s]+', s)
    t = re.sub(r'[^a-z]', '', s.lower())
    return t
def title_fragment(s):
    # keep a neutral fragment: text after the author block, cut at 70 characters
    m = re.search(r'(Cognitive|Detecting|Willful|Recovery|Assessment|Preserved|Characterization|Dissociations|Covert|Early|Detection|Diagnostic|Talking|European|Practice|Prolonged|Large|The JFK|Updated|A French|A Spanish|Determination|Bedside|The REDCap|Minimally|Cluster|Comparing|Reanalysis|.Look|When thoughts|Risk|The motor|The repetition|.Fluctuation|The minimally|Rights)', s)
    return s[m.start():m.start() + 70] if m else s[:70]
a = refs(sys.argv[1]); b = refs(sys.argv[2])
print('reference entries: v1 %d, v2 %d' % (len(a), len(b)))
same = 0
for k in range(1, max(len(a), len(b)) + 1):
    fa = title_fragment(a.get(k, '')); fb = title_fragment(b.get(k, ''))
    eq = re.sub(r'[^a-z]', '', fa.lower())[:30] == re.sub(r'[^a-z]', '', fb.lower())[:30]
    same += eq
    print('%2d %s | v1: %-70s | v2: %s' % (k, 'same     ' if eq else 'DIFFERENT', fa, fb))
print('same position and same work: %d of %d' % (same, max(len(a), len(b))))
