#!/usr/bin/env python3
"""For each JATS XML given, find the reference whose text mentions the target DOI/PMID/title,
then print every paragraph that cites it (xref rid match), trimmed to the sentences around the citation.
Usage: python3 -I citing_context.py <xml> [<xml> ...]"""
import sys, re
import xml.etree.ElementTree as ET
TARGET = ('NEJMoa2400645', '39141852')
def strip(t): return t.split('}')[-1]
def text_of(el): return re.sub(r'\s+',' ',''.join(el.itertext())).strip()
for path in sys.argv[1:]:
    try:
        root = ET.parse(path).getroot()
    except Exception as e:
        print('PARSE FAIL', path, e); continue
    rids = set()
    for el in root.iter():
        if strip(el.tag) == 'ref':
            t = text_of(el)
            if any(k.lower() in t.lower() for k in TARGET) or ('Cognitive Motor Dissociation in Disorders of Consciousness' in t and '391' in t):
                rids.add(el.get('id'))
    title = ''
    for el in root.iter():
        if strip(el.tag) == 'article-title':
            title = text_of(el); break
    print('\n' + '='*100); print(path.split('/')[-1], '|', title); print('target ref ids:', rids)
    # map paragraphs
    parent = {c: p for p in root.iter() for c in p}
    seen = set()
    for el in root.iter():
        if strip(el.tag) == 'xref' and el.get('ref-type') == 'bibr':
            rid = el.get('rid') or ''
            if any(r in rid.split() for r in rids):
                p = el
                while p is not None and strip(p.tag) not in ('p','td','caption'):
                    p = parent.get(p)
                if p is None or id(p) in seen: continue
                seen.add(id(p))
                # section title chain
                chain = []
                q = parent.get(p)
                while q is not None:
                    if strip(q.tag) == 'sec':
                        for c in q:
                            if strip(c.tag) == 'title': chain.append(text_of(c)); break
                    q = parent.get(q)
                print('--- [%s]' % ' > '.join(reversed(chain)))
                print(text_of(p)[:2500])
