#!/usr/bin/env python3
"""Europe PMC REST search helper. Usage: epmc_search.py "<query>" [pageSize] [tag]
Saves raw JSON under ../src/searches/ and appends the query to search_log.tsv."""
import sys, json, subprocess, urllib.parse, hashlib, os, datetime
q = sys.argv[1]
n = sys.argv[2] if len(sys.argv) > 2 else "25"
base = os.path.dirname(os.path.abspath(__file__))
outdir = os.path.join(base, "..", "src", "searches")
os.makedirs(outdir, exist_ok=True)
tag = hashlib.sha1(q.encode()).hexdigest()[:10]
url = ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=" + urllib.parse.quote(q)
       + "&resultType=lite&pageSize=" + n + "&format=json")
fn = os.path.join(outdir, "q_" + tag + ".json")
r = subprocess.run(["curl", "-sL", "--max-time", "90", url, "-o", fn])
try:
    j = json.load(open(fn))
except Exception as e:
    print("FAILED to parse", fn, e); sys.exit(1)
hits = j.get("hitCount")
with open(os.path.join(base, "search_log.tsv"), "a") as f:
    f.write("\t".join([datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), q, str(hits), "q_" + tag + ".json"]) + "\n")
print("QUERY:", q, "| hits:", hits)
for r in j.get("resultList", {}).get("result", []):
    print(" -", r.get("pmid") or r.get("id"), r.get("pmcid") or "-", "OA:" + str(r.get("isOpenAccess")),
          r.get("pubYear"), (r.get("authorString") or "")[:40], "|", (r.get("title") or "")[:130], "|", r.get("journalTitle"))
