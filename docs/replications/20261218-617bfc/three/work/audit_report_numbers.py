#!/usr/bin/env python3
"""Cross-check: every decimal number written in ../report.md should be a
(possibly rounded) copy of a number printed in out/*.txt.  Prints the decimal
numbers in the report that have no match so they can be reviewed by hand."""
import glob
import os
import re
from decimal import Decimal, ROUND_HALF_EVEN, ROUND_HALF_UP, ROUND_DOWN

here = os.path.dirname(os.path.abspath(__file__))
num = re.compile(r'(?<![\w.])\d[\d,]*\.\d+(?:e-?\d+)?|(?<![\w.])\d+e-\d+')
outs = set()
for fn in glob.glob(os.path.join(here, 'out', '*.txt')):
    if fn.endswith('run_all.log') or fn.endswith('audit_report_numbers.txt'):
        continue
    for m in num.findall(open(fn).read()):
        try:
            outs.add(Decimal(m.replace(',', '')))
        except Exception:
            pass
report = open(os.path.join(here, '..', 'report.md')).read()
missing = []
checked = 0
for m in sorted(set(num.findall(report))):
    try:
        d = Decimal(m.replace(',', ''))
    except Exception:
        continue
    checked += 1
    q = Decimal(1).scaleb(d.as_tuple().exponent) if d.as_tuple().exponent < 0 else Decimal(1)
    ok = False
    for o in outs:
        for mode in (ROUND_HALF_EVEN, ROUND_HALF_UP, ROUND_DOWN):
            try:
                if o.quantize(q, rounding=mode) == d:
                    ok = True
                    break
            except Exception:
                pass
        if ok:
            break
    if not ok:
        missing.append(m)
print(f"decimal numbers in report: {checked}; matched to script output (after rounding): {checked - len(missing)}")
print("not matched (review by hand):", missing)
