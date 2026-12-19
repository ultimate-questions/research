#!/bin/sh
# Regenerates every number in ../report.md.  Run from anywhere; takes about five minutes.
cd "$(dirname "$0")" || exit 1
mkdir -p out
for s in s1_single_site s2_two_site s3a_rates s3b_chance_rate s3c_dependence s3d_stopping s3e_enrollment s4_evidence s5_worst_cases s6_transfer s7_next_test verify_headlines fig_sawtooth audit_report_numbers; do
    echo "running $s.py"
    python3 "$s.py" > "out/$s.txt" 2>&1 || { echo "FAILED: $s"; exit 1; }
done
echo "all scripts completed; outputs are in work/out/"
