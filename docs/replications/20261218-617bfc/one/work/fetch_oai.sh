#!/bin/bash
# Fetch JATS XML for PMC records through the PMC OAI-PMH service (official programmatic interface).
# Usage: fetch_oai.sh <outdir> PMCID [PMCID ...]
out="$1"; shift
for id in "$@"; do
  num="${id#PMC}"
  f="$out/${id}_oai_pmc.xml"
  if [ -s "$f" ]; then echo "$id exists"; continue; fi
  code=$(curl -sL -o "$f" -w "%{http_code}" --max-time 120 "https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:${num}&metadataPrefix=pmc")
  size=$(stat -c %s "$f" 2>/dev/null)
  hasbody=$(grep -c "<body" "$f")
  echo "$id http=$code bytes=$size body=$hasbody sha256=$(sha256sum "$f" | cut -c1-64)"
  sleep 1
done
