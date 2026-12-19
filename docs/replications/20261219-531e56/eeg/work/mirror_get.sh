#!/bin/bash
# usage: mirror_get.sh PMCID [version]   fetches json, txt, xml of a PMCID from the PMC open-data mirror into src/<PMCID>/
SRC=/tmp/claude-0/s/175749385865/scratchpad/round3/eeg/src
B=https://pmc-oa-opendata.s3.amazonaws.com
p="$1"; v="${2:-1}"
mkdir -p "$SRC/$p"
for e in json txt xml; do
  curl -sL -o "$SRC/$p/$p.$v.$e" -w "%{http_code} %{size_download} $p.$v/$p.$v.$e\n" "$B/$p.$v/$p.$v.$e"
done
