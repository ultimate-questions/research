#!/bin/bash
# usage: mirror_ls.sh PMCID...   lists keys in the PMC open-data mirror
for p in "$@"; do
  echo "== $p"
  curl -sL "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=$p." | python3 -I -c "
import sys,re
d=sys.stdin.read()
ks=re.findall(r'<Key>([^<]+)</Key>.*?<Size>(\d+)</Size>',d)
if not ks: print('   (no keys)', re.findall(r'<KeyCount>(\d+)</KeyCount>',d))
for k in ks: print('  ',k[0],k[1])
"
done
