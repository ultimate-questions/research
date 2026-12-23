---
id: c-stellar-inner-window
kind: computed
question: q-cosmos-laws
statement: Clipping the same standard-burning curve from Adams (2008) Figure 5 to the central square from −5 to 5 on both log axes gives an area fraction of about 0.382.
calc:
  script: calc/stellar_window.py
  key: log_inner
  value: 0.382265
  rel_tol: 1.0e-05
depends_on:
- r-adams-stellar-window
created:
  session: 20261217-6fe917
  by: founder
  date: 2026-12-17
checks:
  - type: recomputed
    result: pass
    of: s292663b64
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Clipped the ledger polygon to ±5 before applying shoelace area divided by 100. Got 0.3822650768. The 174-point trace gives 0.3822608030. Cross-running both codes agrees on each trace. The input change exceeds the script tolerance but preserves the stated 0.382.
---

Run `python3 calc/stellar_window.py`. Use the [same digitization and logarithmic measure](c-stellar-window.md). For each segment, clip its x range, split at crossings with the upper and lower y limits and sum the resulting trapezoid areas. Divide by the area of the smaller square. The new range tests a centered width of ten orders on each axis. It is an analyst's choice. The paper does not say to center such a range.

The change with the box is a sensitivity result. The same stellar physics can occupy a larger fraction simply because we discard parts of the comparison class. Neither square has been established as a physical ensemble.
