#!/usr/bin/env python3
"""Report the PDF page on which each search string occurs (pdftotext output, pages split on form feed).
Usage: python3 -I page_locator.py file.pdf 'string1' 'string2' ...   (whitespace-insensitive match)"""
import subprocess, sys, re
pdf = sys.argv[1]
txt = subprocess.run(['pdftotext', pdf, '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
pages = txt.split('\f')
norm = lambda s: re.sub(r'\s+', '', s)
for s in sys.argv[2:]:
    hits = [i + 1 for i, p in enumerate(pages) if norm(s) in norm(p)]
    print(f"  {pdf.split('/')[-1]}: {s!r}: page(s) {hits if hits else 'NOT FOUND'}")
