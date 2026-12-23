#!/usr/bin/env python3
"""Fetch a Europe PMC core record (with abstract) by a query; save JSON under ../src/abstracts/ and print."""
import sys, json, subprocess, urllib.parse, hashlib, os, textwrap
q = sys.argv[1]
base = os.path.dirname(os.path.abspath(__file__))
outdir = os.path.join(base, "..", "src", "abstracts"); os.makedirs(outdir, exist_ok=True)
fn = os.path.join(outdir, "core_" + hashlib.sha1(q.encode()).hexdigest()[:10] + ".json")
url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=" + urllib.parse.quote(q) + "&resultType=core&format=json&pageSize=3"
subprocess.run(["curl", "-sL", "--max-time", "90", url, "-o", fn])
j = json.load(open(fn))
sha = hashlib.sha256(open(fn, "rb").read()).hexdigest()
print("FILE", os.path.basename(fn), "sha256", sha, "| query:", q, "| hits", j.get("hitCount"))
for r in j["resultList"]["result"]:
    print("--", r.get("authorString", "")[:120], "|", r.get("title"), "|", r.get("journalInfo", {}).get("journal", {}).get("title"), r.get("pubYear"),
          "PMID", r.get("pmid"), "PMCID", r.get("pmcid"), "OA", r.get("isOpenAccess"))
    print(textwrap.fill(r.get("abstractText", "(no abstract in record)"), 170))
