#!/bin/sh
# Count key strings in the three renditions of version 1 and in the version 2 text file.
# Usage: sh key_string_counts.sh  (run from the review directory)
for f in work/addendum/article_v1_pdf_layout.txt src/opendata/PMC7617195.1/PMC7617195.1.txt work/addendum/article_v1_text.txt src/opendata/PMC7617195.2/PMC7617195.2.txt; do
  echo "== $f"
  for pat in "232" "30% who had both" "one in three" "Sixty-six" "13\.8" "0\.1 to 14\.4" "40\.2" "unable to determine" "best performance" "best response" "first assessment" "Figure 2" "0\.02" "26% within" "cannot be used in place" "task-basked"; do
    printf "%-28s %s\n" "$pat" "$(grep -c -- "$pat" "$f")"
  done
done
