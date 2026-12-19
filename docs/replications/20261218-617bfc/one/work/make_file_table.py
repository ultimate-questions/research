#!/usr/bin/env python3
"""Build the table of downloaded files (URL, version, SHA-256) for report.md.
Run: python3 -I make_file_table.py <src_dir> > file_table.md   Standard library only."""
import sys, os, re, json, hashlib, glob
import xml.etree.ElementTree as ET

src = sys.argv[1].rstrip('/')
OAI = "https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:{}&metadataPrefix=pmc"
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/"

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

def strip(tag):
    return tag.split('}')[-1]

def xml_info(p):
    b = open(p, 'rb').read()
    if b'<error' in b and b'<article' not in b:
        m = re.search(rb'<error code="([^"]+)"', b)
        return None, 'no full text: OAI error ' + (m.group(1).decode() if m else 'unknown')
    root = ET.fromstring(b)
    info = {}
    for el in root.iter():
        t = strip(el.tag)
        if t == 'article-id':
            info.setdefault(el.attrib.get('pub-id-type'), (el.text or '').strip())
        elif t == 'article-title' and 'title' not in info:
            info['title'] = re.sub(r'\s+', ' ', ''.join(el.itertext())).strip()
        elif t == 'journal-id' and el.attrib.get('journal-id-type') == 'nlm-ta' and 'journal' not in info:
            info['journal'] = (el.text or '').strip()
        elif t == 'pub-date' and 'year' not in info:
            y = [c.text for c in el if strip(c.tag) == 'year']
            if y: info['year'] = y[0]
    m = re.search(rb'<datestamp>([^<]*)</datestamp>', b)
    info['datestamp'] = m.group(1).decode() if m else ''
    m = re.search(rb'<responseDate>([^<]*)</responseDate>', b)
    info['retrieved'] = m.group(1).decode() if m else ''
    return info, None

rows = []
print("| File (under src/) | What it is | URL requested | Version or record state | Bytes | SHA-256 |")
print("|---|---|---|---|---|---|")
paths = [src + '/PMC7617195_oai_pmc.xml'] + sorted(glob.glob(src + '/cited/*.xml')) + sorted(glob.glob(src + '/secondary/*.xml'))
for p in paths:
    rel = os.path.relpath(p, src)
    num = re.search(r'PMC(\d+)', rel).group(1)
    info, err = xml_info(p)
    if err:
        what = "PMC" + num + ": " + err
        ver = "not obtained"
    else:
        what = "{} {}; PMID {}; \"{}\"".format(info.get('journal', '?'), info.get('year', '?'), info.get('pmid', '?'), info.get('title', '?'))
        ver = "{}; OAI datestamp {}; retrieved {}".format(info.get('pmcid-ver', 'version id not given'), info.get('datestamp'), info.get('retrieved'))
    print("| {} | {} | {} | {} | {} | `{}` |".format(rel, what.replace('|', '/'), OAI.format(num), ver, os.path.getsize(p), sha(p)))

for p in sorted(glob.glob(src + '/epmc_*.json')):
    rel = os.path.relpath(p, src)
    d = json.load(open(p))
    req = d.get('request', {}) or {}
    q = req.get('queryString') or req.get('query')
    if q:
        url = EPMC + "search?query=" + q + "&resultType=" + str(req.get('resultType')) + "&pageSize=" + str(req.get('pageSize')) + "&format=json"
        what = "Europe PMC search, hitCount {}".format(d.get('hitCount'))
    elif 'citationList' in d:
        url = EPMC + "MED/39141852/citations?pageSize={}&format=json".format(req.get("pageSize"))
        what = "Europe PMC list of citing records, hitCount {}".format(d.get('hitCount'))
    elif 'referenceList' in d:
        url = EPMC + "MED/39141852/references?pageSize={}&format=json".format(req.get("pageSize"))
        what = "Europe PMC reference list, hitCount {}".format(d.get('hitCount'))
    else:
        url = "?"; what = "?"
    url = re.sub(r'Bodien', '[first-author surname]', url)
    if len(url) > 330:
        url = url[:330] + " ... (full query string is echoed in the file's request block)"
    ver = "service version {}; retrieved 2026-12-18".format(d.get('version'))
    print("| {} | {} | `{}` | {} | {} | `{}` |".format(rel, what, url.replace('|', '%7C'), ver, os.path.getsize(p), sha(p)))
