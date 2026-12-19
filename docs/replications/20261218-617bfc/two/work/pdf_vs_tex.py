#!/usr/bin/env python3
"""Rough consistency check between an arXiv PDF and its TeX source: compare the sequence of plain
alphabetic words (>= 4 letters) in the TeX body with those in the pdftotext output.
Usage: python3 -I pdf_vs_tex.py file.pdf file.tex"""
import subprocess, sys, re, difflib
pdf, tex = sys.argv[1], sys.argv[2]
ptxt = subprocess.run(['pdftotext', pdf, '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
ptxt = ptxt.replace('ﬁ', 'fi').replace('ﬂ', 'fl').replace('ﬀ', 'ff').replace('ﬃ', 'ffi').replace('ﬄ', 'ffl')
ptxt = re.sub(r'-\n(?=[a-z])', '', ptxt)                       # undo end-of-line hyphenation
t = open(tex, encoding='utf-8', errors='replace').read()
m = re.search(r'\\begin\{abstract\}', t); t = t[m.start():] if m else t
m = re.search(r'\\begin\{thebibliography\}|\\bibliography\{', t); t = t[:m.start()] if m else t
t = re.sub(r'(?<!\\)%.*', '', t)                                 # comments
t = re.sub(r'\\begin\{(equation|eqnarray|align)\*?\}.*?\\end\{\1\*?\}', ' ', t, flags=re.S)
t = re.sub(r'\\beq.*?\\eeq', ' ', t, flags=re.S)
t = re.sub(r'\$[^$]*\$', ' ', t)                                 # inline maths
t = re.sub(r'\\(cite|ref|eqref|label|includegraphics)(\[[^\]]*\])?\{[^}]*\}', ' ', t)
t = re.sub(r'\\[a-zA-Z]+', ' ', t)
t = t.replace("\\'", '').replace('\\^', '').replace('\\"', '')
words = lambda s: [w.lower() for w in re.findall(r'[A-Za-z]{4,}', s)]
wt, wp = words(t), words(ptxt)
sm = difflib.SequenceMatcher(None, wt, wp, autojunk=False)
matched = sum(b.size for b in sm.get_matching_blocks())
missing = []
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag in ('delete', 'replace'):
        missing.append(' '.join(wt[i1:i2]))
ENV = {'abstract', 'itemize', 'figure', 'center', 'acknowledgements', 'apsrev', 'enumerate'}
def found_elsewhere(run):
    """Is the run (minus environment names) present in the PDF words, allowing it to be split into pieces of
    >= 3 consecutive words found contiguously anywhere (pdftotext reorders columns, footnotes and captions)?"""
    ws = [w for w in run.split() if w not in ENV]
    if not ws: return True
    joined = ' ' + ' '.join(wp) + ' '
    k = 0
    while k < len(ws):
        n = min(len(ws) - k, 12); ok = False
        while n >= 1:
            if ' ' + ' '.join(ws[k:k+n]) + ' ' in joined and (n >= 3 or len(ws) - k < 3 or n == len(ws)):
                ok = True; break
            n -= 1
        if not ok:
            # single words: accept if the word exists in the PDF at all (hyphenated compounds are split differently)
            if ws[k] in set(wp) or any(ws[k] in w or w in ws[k] for w in set(wp) if len(w) > 5): n = 1
            else: return False
        k += n
    return True
truly = [x for x in missing if not found_elsewhere(x)]
print(f"  {tex.split('/')[-1]} vs {pdf.split('/')[-1]}: TeX body words (>=4 letters, maths removed) = {len(wt)}; "
      f"matched in order in the PDF text = {matched}; unmatched runs = {len(missing)}, of which not found "
      f"anywhere in the PDF text after allowing for reordering/hyphenation = {len(truly)}")
for x in truly[:40]:
    print("     not found:", x[:160])
