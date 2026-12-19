#!/bin/bash
# usage: epmc_search.sh <slug> <query> [pageSize] [resultType]
# Runs a Europe PMC REST search, saves raw JSON in src/epmc/q_<slug>.json, logs the query, prints a short listing.
D=/tmp/claude-0/s/175749385865/scratchpad/round3/eeg
slug="$1"; q="$2"; ps="${3:-50}"; rt="${4:-lite}"
out="$D/src/epmc/q_$slug.json"
code=$(curl -sL --get "https://www.ebi.ac.uk/europepmc/webservices/rest/search" --data-urlencode "query=$q" --data-urlencode "resultType=$rt" --data-urlencode "pageSize=$ps" --data-urlencode "format=json" -o "$out" -w "%{http_code}")
hc=$(python3 -I -c "
import json,sys
try:
    d=json.load(open(sys.argv[1])); print(d.get('hitCount'))
except Exception as e: print('ERR',e)
" "$out")
echo "$(date -u +%FT%TZ) | http $code | hits $hc | slug $slug | query: $q" >> "$D/work/queries.log"
echo "http $code hits $hc :: $q"
python3 -I -c "
import json,sys
try:
    d=json.load(open(sys.argv[1]))
except Exception as e:
    print('ERR',e); sys.exit()
for r in d.get('resultList',{}).get('result',[]):
    print(' ', r.get('pubYear'), r.get('pmcid') or '-', r.get('pmid') or r.get('id'), 'OA' if r.get('isOpenAccess')=='Y' else 'na', '|', (r.get('authorString') or '')[:30], '|', (r.get('title') or '')[:150], '|', r.get('journalTitle') or (r.get('journalInfo',{}).get('journal',{}).get('medlineAbbreviation')))
" "$out"
