#!/usr/bin/env python3
"""Convert the PMC OAI JATS XML to a plain-text rendering with section/paragraph locators.
Usage: python3 -I xml2txt.py <in.xml> <out.txt>"""
import sys, re
import xml.etree.ElementTree as ET
src, out = sys.argv[1], sys.argv[2]
tree = ET.parse(src)
root = tree.getroot()
def strip(tag): return tag.split('}')[-1]
art = None
for el in root.iter():
    if strip(el.tag) == 'article':
        art = el; break
lines = []
def text_of(el):
    return re.sub(r'\s+', ' ', ''.join(el.itertext())).strip()
def walk(el, path):
    t = strip(el.tag)
    if t == 'sec':
        title = None
        for c in el:
            if strip(c.tag) == 'title':
                title = text_of(c); break
        newpath = path + [title or '(untitled sec)']
        lines.append('\n## SEC: ' + ' > '.join(newpath))
        pi = 0
        for c in el:
            ct = strip(c.tag)
            if ct == 'title': continue
            if ct == 'p':
                pi += 1
                lines.append('[%s | p%d] %s' % (' > '.join(newpath), pi, text_of(c)))
                for sub in c:
                    if strip(sub.tag) in ('fig','table-wrap','supplementary-material'):
                        walk(sub, newpath)
            else:
                walk(c, newpath)
    elif t == 'fig':
        lines.append('\n## FIG id=%s: %s' % (el.get('id'), text_of(el)))
    elif t == 'table-wrap':
        lines.append('\n## TABLE-WRAP id=%s' % el.get('id'))
        for c in el:
            ct = strip(c.tag)
            if ct in ('label','caption'):
                lines.append('  %s: %s' % (ct, text_of(c)))
            elif ct == 'table':
                for tr in c.iter():
                    if strip(tr.tag) == 'tr':
                        cells = []
                        for td in tr:
                            if strip(td.tag) in ('td','th'):
                                span = ''
                                if td.get('colspan'): span += '{colspan=%s}' % td.get('colspan')
                                if td.get('rowspan'): span += '{rowspan=%s}' % td.get('rowspan')
                                cells.append(span + text_of(td))
                        lines.append('  ROW: ' + ' | '.join(cells))
            elif ct == 'table-wrap-foot':
                for fn in c.iter():
                    if strip(fn.tag) == 'p':
                        lines.append('  FOOT: ' + text_of(fn))
            elif ct == 'alternatives':
                for cc in c:
                    if strip(cc.tag) == 'table':
                        for tr in cc.iter():
                            if strip(tr.tag) == 'tr':
                                cells = []
                                for td in tr:
                                    if strip(td.tag) in ('td','th'):
                                        span = ''
                                        if td.get('colspan'): span += '{colspan=%s}' % td.get('colspan')
                                        if td.get('rowspan'): span += '{rowspan=%s}' % td.get('rowspan')
                                        cells.append(span + text_of(td))
                                lines.append('  ROW: ' + ' | '.join(cells))
                    else:
                        lines.append('  ALT %s attrs=%s' % (strip(cc.tag), dict(cc.attrib)))
            else:
                lines.append('  OTHER %s: %s' % (ct, text_of(c)[:300]))
    elif t == 'supplementary-material':
        lines.append('\n## SUPPLEMENTARY-MATERIAL attrs=%s text=%s' % (dict(el.attrib), text_of(el)))
        for c in el.iter():
            if c is not el and c.attrib:
                lines.append('   child %s attrs=%s' % (strip(c.tag), dict(c.attrib)))
    elif t == 'p':
        lines.append('[%s | p] %s' % (' > '.join(path) if path else '(top)', text_of(el)))
    else:
        for c in el:
            walk(c, path)
front = body = back = None
for c in art:
    if strip(c.tag) == 'front': front = c
    if strip(c.tag) == 'body': body = c
    if strip(c.tag) == 'back': back = c
lines.append('# ARTICLE attrs=%s' % dict(art.attrib))
lines.append('\n# FRONT')
def dump_front(el, depth=0):
    t = strip(el.tag)
    kids = list(el)
    txt = (el.text or '').strip()
    if t in ('abstract',):
        lines.append('ABSTRACT attrs=%s' % dict(el.attrib))
        walk_abs(el)
        return
    if not kids:
        lines.append('%s%s %s: %s' % ('  '*depth, t, dict(el.attrib) if el.attrib else '', txt))
    else:
        lines.append('%s%s %s%s' % ('  '*depth, t, dict(el.attrib) if el.attrib else '', (': '+txt) if txt else ''))
        for k in kids: dump_front(k, depth+1)
def walk_abs(el):
    for c in el:
        ct = strip(c.tag)
        if ct == 'sec':
            title = ''
            for cc in c:
                if strip(cc.tag) == 'title': title = text_of(cc)
            pi = 0
            for cc in c:
                if strip(cc.tag) == 'p':
                    pi += 1
                    lines.append('[Abstract > %s | p%d] %s' % (title, pi, text_of(cc)))
        elif ct == 'p':
            lines.append('[Abstract | p] %s' % text_of(c))
dump_front(front)
lines.append('\n# BODY')
walk(body, [])
lines.append('\n# BACK')
def dump_back(el, depth=0):
    t = strip(el.tag)
    if t == 'ref-list':
        n = 0
        for r in el:
            if strip(r.tag) == 'ref':
                n += 1
                lines.append('REF %s: %s' % (r.get('id'), text_of(r)))
        return
    if t in ('sec','supplementary-material','fig','table-wrap'):
        walk(el, ['BACK']); return
    kids = list(el)
    if t in ('p',):
        lines.append('%s[back p] %s' % ('  '*depth, text_of(el))); return
    lines.append('%s<%s %s>' % ('  '*depth, t, dict(el.attrib) if el.attrib else ''))
    if t in ('title','label'):
        lines.append('%s  %s' % ('  '*depth, text_of(el)))
    for k in kids: dump_back(k, depth+1)
if back is not None: dump_back(back)
# floats-group
for c in art:
    if strip(c.tag) == 'floats-group':
        lines.append('\n# FLOATS-GROUP')
        for k in c: walk(k, ['FLOATS'])
open(out,'w').write('\n'.join(lines)+'\n')
print('wrote', out, len(lines), 'lines')
