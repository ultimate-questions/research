---
id: c-ft-brute-measure-span
kind: computed
question: q-cosmos-laws
statement: For the one stellar window in the ledger, the Bayes factor of design at likelihood 1 against brute fact is 2.6, 5.1 or 4.2 × 10¹³ according to the range and the coordinates chosen for the same curve, a span of 13.2 orders of magnitude.
calc: {script: calc/fine_tuning_model.py, key: bayes_factor_span_orders, value: 13.2061, rel_tol: 1.0e-04}
depends_on: [r-adams-stellar-window]
created: {session: 20261222-6550d1, by: founder, date: 2026-12-22}
checks:
  - type: recomputed
    result: pass
    of: s96842d349
    session: 20261222-6550d1
    by: founder
    date: '2026-12-22'
    fresh_context: true
    note: 'Subagent with a fresh context recomputed from the three ledger areas with its own exact-fraction code before reading the script: 1/f = 2.616, 5.104 and 4.2051e13, span 13.2061 orders, regions needed 1.439, 3.179 and 2.915e13. The inputs match the three c-stellar claims. Body problems: range contributes 0.29 orders and coordinates 12.9, so the spread is not mainly prior width; ''displayed square'' is wrong for the clipped inner range; depends_on omits the three c-stellar claims whose values are copied.'
---

Run `python3 calc/fine_tuning_model.py`. The Bayes factor of design against brute fact is d/f. With d = 1 it is 1/f, and f is the share of the displayed square that lies below the standard-burning curve of [Adams's Figure 5](r-adams-stellar-window.md):

| Measure | Share f | 1/f | Regions needed |
|---|---:|---:|---:|
| Log axes, central range ([c-stellar-inner-window](c-stellar-inner-window.md)) | 0.382 | 2.6 | 1.4 |
| Log axes, full range ([c-stellar-window](c-stellar-window.md)) | 0.196 | 5.1 | 3.2 |
| Linear axes, full range ([c-stellar-linear-window](c-stellar-linear-window.md)) | 2.4 × 10⁻¹⁴ | 4.2 × 10¹³ | 2.9 × 10¹³ |

“Regions needed” is the number of independent regions, each permitting life with probability f, before at least one is as likely as not to permit it: ln 2 / −ln(1 − f).

**What it shows.** The same curve, with no change in the physics, counts mildly or overwhelmingly against brute fact according to a choice that no observation fixes. This is the dependence on prior width known from Bayesian model comparison: [the standing of a model with a spread-out parameter can be made arbitrarily small by broadening its prior](r-trotta-prior-width.md). The remedy there is a range motivated by the underlying theory. Brute fact names no theory. Over an unbounded range [no flat measure exists at all](r-landsman-flat-measure.md).

**What it does not show.** It does not show that the window is wide or that it is narrow. It covers one two-parameter family of stellar models, not the constants as a whole and not the cosmological constant. The spread says nothing against a measure that comes from a physical theory, which is what a multiverse theory would have to supply. In the [four-answer model](c-ft-readings-outweigh-window.md) the spread matters less than it looks: it changes how thoroughly brute fact is set aside and not which of the other answers leads.
