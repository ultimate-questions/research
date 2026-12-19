#!/bin/bash
# Usage: mirror_fetch.sh <PMCID> <subdir-name>
# Lists the PMC open-data mirror for a PMCID, downloads every non-image file of the newest listed version
# into ../src/<subdir-name>/ and prints SHA-256 checksums. Appends to fetch_log.tsv.
set -u
P="$1"; D="$2"
BASE="$(cd "$(dirname "$0")" && pwd)"
OUT="$BASE/../src/$D"
mkdir -p "$OUT"
curl -sL --max-time 90 "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=$P." -o "$OUT/list_$P.xml"
KEYS=$(python3 -I -c "
import re,sys
s=open(sys.argv[1]).read()
for k in re.findall(r'<Key>(.*?)</Key>',s): print(k)
" "$OUT/list_$P.xml")
if [ -z "$KEYS" ]; then echo "$P: NOT IN MIRROR (0 keys)"; printf "%s\t%s\tnot-in-mirror\n" "$(date -u +%FT%TZ)" "$P" >> "$BASE/fetch_log.tsv"; exit 0; fi
echo "$KEYS" | sed 's/^/  listed: /'
for K in $KEYS; do
  case "$K" in
    *.jpg|*.gif|*.png|*.tif|*.tiff|*.mp4|*.mov|*.avi|*.zip) continue;;
  esac
  F="$OUT/$(echo "$K" | tr '/' '_')"
  curl -sL --max-time 180 "https://pmc-oa-opendata.s3.amazonaws.com/$K" -o "$F"
  S=$(sha256sum "$F" | cut -d' ' -f1)
  echo "  got: $K  bytes=$(stat -c %s "$F")  sha256=$S"
  printf "%s\t%s\thttps://pmc-oa-opendata.s3.amazonaws.com/%s\t%s\t%s\n" "$(date -u +%FT%TZ)" "$P" "$K" "$(stat -c %s "$F")" "$S" >> "$BASE/fetch_log.tsv"
done
