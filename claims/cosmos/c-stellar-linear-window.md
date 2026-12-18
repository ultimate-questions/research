---
id: c-stellar-linear-window
kind: computed
question: q-cosmos-laws
statement: Uniform area in the original ratios α/α₀ and G/G₀, each from 10⁻¹⁰ to 10¹⁰, gives about 2.38 × 10⁻¹⁴ below the standard-burning curve traced from Adams (2008) Figure 5.
calc:
  script: calc/stellar_window.py
  key: linear_full
  value: 2.37806e-14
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
    of: scd241458d
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Numerically integrated each segment with d(10^x) and subtracted the lower edge. Ledger vertices give 2.37806369e−14 against 2.37777137e−14 for packet C. Relative trace difference 0.000123 exceeds the script tolerance. Both algorithms agree on the same inputs and both round to 2.38e−14.
---

Run `python3 calc/stellar_window.py`. Keep the [original box and the same curve](c-stellar-window.md) in log coordinates x and y. Set u = 10ˣ and v = 10ʸ. For a segment from a to b with top y(x), integrate `(10^y(x) − 10^-10) d(10^x)`. Divide the sum by `(10^10 − 10^-10)^2`. The top is linear in x, so each integral is exponential, with the constant-exponent limit handled separately. Joining transformed vertices by straight lines in u and v would change the assumed boundary.

A uniform weighting of the ratios places much more area at large values. A tiny fraction under this weighting gives no reason on its own to choose that weighting. [Barnes, p. 40](https://arxiv.org/pdf/1112.4647#page=40) also changes the upper limit on gravity. This calculation holds the original limits fixed. It does not attempt to reproduce his number.
