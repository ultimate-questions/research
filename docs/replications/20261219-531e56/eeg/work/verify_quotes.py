#!/usr/bin/env python3
"""Check that each quoted passage used in report.md occurs verbatim (after whitespace
normalisation) in the named downloaded file, and print the line number of the first
line that contains the start of the passage.
Run:  python3 -I verify_quotes.py quotes.tsv   (tab-separated: relative path under src/ or work/, quote)"""
import re, sys, os
BASE = "/tmp/claude-0/s/175749385865/scratchpad/round3/eeg"
def norm(s):
    s = s.replace("\u00a0", " ").replace("\u2009", " ").replace("\u202f", " ")
    return re.sub(r"\s+", " ", s).strip()
ok = bad = 0
for raw in open(sys.argv[1], encoding="utf-8"):
    raw = raw.rstrip("\n")
    if not raw or raw.startswith("#"):
        continue
    path, quote = raw.split("\t", 1)
    full = os.path.join(BASE, path)
    text = open(full, encoding="utf-8", errors="replace").read()
    if path.endswith(".json"):
        # Europe PMC record: compare against the abstract with HTML tags and entities removed
        import json, html
        recs = json.loads(text).get("resultList", {}).get("result", [])
        text = "\n".join(html.unescape(re.sub(r"<[^>]+>", " ", r.get("abstractText") or "")) for r in recs)
    lines = text.split("\n")
    q = norm(quote)
    whole = norm(text)
    if q in whole:
        # locate first line containing the first 25 characters
        head = q[:25]
        ln = next((i + 1 for i, l in enumerate(lines) if head in norm(l)), None)
        ok += 1
        print(f"OK   {path} line {ln}: {q[:70]}...")
    else:
        bad += 1
        print(f"MISS {path}: {q[:110]}...")
print(f"\n{ok} found, {bad} missing")
