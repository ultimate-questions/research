---
id: c-ft-brute-measure-span
kind: computed
question: q-cosmos-laws
statement: For the one stellar window in the ledger, the Bayes factor of design at likelihood 1 against brute fact is 2.6, 5.1 or 4.2 × 10¹³ according to the range and the coordinates chosen for the same curve, a span of 13.2 orders of magnitude.
calc: {script: calc/fine_tuning_model.py, key: bayes_factor_span_orders, value: 13.2061, rel_tol: 1.0e-04}
depends_on: [r-adams-stellar-window, c-stellar-inner-window, c-stellar-window, c-stellar-linear-window]
created: {session: 20261222-6550d1, by: founder, date: 2026-12-22}
revisions:
  - {session: 20261222-6550d1, by: founder, date: 2026-12-22, note: 'The script gained outputs, which changes this item''s stamp. The statement now splits the span between range and coordinates and depends_on names the three stellar claims whose values the script copies, both as the first checker proposed.'}
  - {session: 20261222-6550d1, by: founder, date: 2026-12-22, note: 'After the second check failed: the clause that split the span between range and coordinates was removed from the statement, because the split depends on the order in which the two are changed.'}
checks:
  - type: recomputed
    result: pass
    of: s96842d349
    session: 20261222-6550d1
    by: founder
    date: '2026-12-22'
    fresh_context: true
    note: 'Subagent with a fresh context recomputed from the three ledger areas with its own exact-fraction code before reading the script: 1/f = 2.616, 5.104 and 4.2051e13, span 13.2061 orders, regions needed 1.439, 3.179 and 2.915e13. The inputs match the three c-stellar claims. Body problems: range contributes 0.29 orders and coordinates 12.9, so the spread is not mainly prior width; ''displayed square'' is wrong for the clipped inner range; depends_on omits the three c-stellar claims whose values are copied.'
  - type: recomputed
    result: fail
    of: sc8e269820
    session: 20261222-6550d1
    by: founder
    date: '2026-12-22'
    fresh_context: true
    note: 'Second subagent with a fresh context reproduced 1/f = 2.616, 5.104 and 4.2051e13, the span of 13.2061 orders and the regions needed. The statement fails on its new clause: the split of 0.3 orders from range and 12.9 from coordinates holds only if the range is changed on log axes first. The checker ran the repository''s linear_fraction at half-width 5 for the fourth corner and got f = 1.716e-4; in the other order coordinates account for 3.35 orders and range for 9.86. The body''s ''nearly all of the spread comes from the shape'' fails for the same reason and ''for width and shape alike'' goes beyond the source it links.'
  - type: recomputed
    result: pass
    of: s36ae85080
    session: 20261222-6550d1
    by: founder
    date: '2026-12-22'
    fresh_context: true
    note: 'The second subagent, which had not seen the item being written, reread the revised claim. Statement true exactly as worded: 1/f = 2.616, 5.104 and 4.2051e13 and a span of 13.2061 orders, agreeing with its own recomputation and the script. Every table cell supported (regions needed 1.439, 3.179, 2.915e13). depends_on covers the three copied areas. One body number to correct: with the coordinates changed first they account for 3.3 orders (3.3479), not 3.4. The other body figures hold: 0.2903, 12.9158, 9.8582 and a fourth-corner share of 1.7158e-4.'
---

Run `python3 calc/fine_tuning_model.py`. The Bayes factor of design against brute fact is d/f. With d = 1 it is 1/f, and f is the share of a chosen square of the plane that lies below the standard-burning curve of [Adams's Figure 5](r-adams-stellar-window.md). The full range is the square the figure displays and the central range is that square clipped to −5 to 5 on both log axes. The three shares are copied into the script from the claims linked in the table:

| Measure | Share f | 1/f | Regions needed |
|---|---:|---:|---:|
| Log axes, central range ([c-stellar-inner-window](c-stellar-inner-window.md)) | 0.382 | 2.6 | 1.4 |
| Log axes, full range ([c-stellar-window](c-stellar-window.md)) | 0.196 | 5.1 | 3.2 |
| Linear axes, full range ([c-stellar-linear-window](c-stellar-linear-window.md)) | 2.4 × 10⁻¹⁴ | 4.2 × 10¹³ | 2.9 × 10¹³ |

“Regions needed” is the number of independent regions, each permitting life with probability f, before at least one is as likely as not to permit it: ln 2 / −ln(1 − f).

**What it shows.** The same curve, with no change in the physics, counts mildly or overwhelmingly against brute fact according to a choice that no observation fixes. Bayesian model comparison knows one half of this, the effect of width: [the standing of a model with a spread-out parameter can be made arbitrarily small by broadening its prior](r-trotta-prior-width.md). The remedy given there is a prior range motivated by the underlying theory. Brute fact names no theory.

**The span cannot be divided between range and coordinates.** Along the three points the ledger holds, halving the range on log axes changes the factor by 0.3 orders and changing to linear axes at the full range changes it by 12.9. The second checker of this claim computed the fourth corner, linear axes on the central range, with the function in `calc/stellar_window.py` and got a share of 1.7 × 10⁻⁴. Changing the coordinates first, on the central range, accounts for 3.3 orders and widening the range on linear axes for 9.9. The fourth corner is not a ledger claim and the script does not use it. Over an unbounded range [no flat measure exists at all](r-landsman-flat-measure.md).

**What it does not show.** It does not show that the window is wide or that it is narrow. It covers one two-parameter family of stellar models, not the constants as a whole and not the cosmological constant. The spread says nothing against a measure that comes from a physical theory, which is what a multiverse theory would have to supply. In the [four-answer model](c-ft-model-sensitivity.md) the spread changes how thoroughly brute fact is set aside. Whether it changes anything else depends on whether the other answers share brute fact's likelihood.
