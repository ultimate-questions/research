#!/usr/bin/env python3
"""Compare the abstract in the Europe PMC/MEDLINE record with the abstract in the PMC JATS XML (PMC7617195.2)."""
import json, re, sys, difflib
import xml.etree.ElementTree as ET
core = json.load(open(sys.argv[1]))
r = core['resultList']['result'][0]
a1 = re.sub(r'<[^>]+>', ' ', r['abstractText'])
a1 = re.sub(r'\s+', ' ', a1).strip()
root = ET.parse(sys.argv[2]).getroot()
def strip(t): return t.split('}')[-1]
a2 = ''
for el in root.iter():
    if strip(el.tag) == 'abstract':
        a2 = re.sub(r'\s+', ' ', ' '.join(el.itertext())).strip(); break
norm = lambda s: re.sub(r'[^a-z0-9%.() ]', '', s.lower().replace('–', '-'))
w1, w2 = norm(a1).split(), norm(a2).split()
print('MEDLINE/Europe PMC abstract words:', len(w1), '| PMC XML abstract words:', len(w2))
sm = difflib.SequenceMatcher(None, w1, w2, autojunk=False)
nd = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != 'equal':
        nd += 1
        print(tag.upper(), '| MEDLINE:', ' '.join(w1[i1:i2]), '| PMC:', ' '.join(w2[j1:j2]))
print('number of differing spans:', nd)
print('\nMEDLINE abstract:\n', a1)
