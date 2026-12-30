---
id: c-first-name-ages-differ
kind: computed
question: q-anomalies-mediums
statement: In the same model, if the two deceased differed by at least 20 years in age at death, the sitter would pick the right reading at a rate of about 0.706.
calc:
  script: calc/first_name_age_rate.py
  key: ages_differ
  value: 0.705978923867491
  rel_tol: 1.0e-6
depends_on: [r-beischel-2015-mediums, r-beischel-schwartz-2007]
created:
  session: 20261226-4c1cec
  by: founder
  date: 2026-12-26
checks:
  - type: recomputed
    result: pass
    of: sba2b51c6e
    session: 20261226-4c1cec
    by: founder
    date: '2026-12-26'
    fresh_context: true
    note: Fresh reviewer computed 0.7060 with separate code from the package data before opening the script, then matched it to about 2e-5 and reproduced the embedded tables from a fresh unpack. Only the docstring changed afterwards.
  - type: recomputed
    result: pass
    of: sba2b51c6e
    session: 20261230-5c0cf3
    by: founder
    date: '2026-12-30'
    note: 'Same independent code as for c-first-name-any-pair, before reading the script. Raw name counts as weights: 0.700 (women 0.733, men 0.666). With the script''s weighting by share of listed names times half of births: 0.705967 (women 0.756080, men 0.655855) against the stated 0.705979. Both are above the 0.65 threshold fixed in advance. A gap of 10 years gives 0.649, as the body says. The gap of 20 years is the ledger''s own choice and no source states one.'
---

The model is that of [the companion entry](c-first-name-any-pair.md). The mean of 0.756 for women and 0.656 for men.

**Why this case.** The American studies chose the two deceased in a pair to differ, age at passing among other features, so that sitters could tell the readings apart. The gap of 20 years is this project's choice. The article states none. The fresh reviewer found about 0.65 for a gap of 10 years.

**Against 38 in 58.** That is 65.5 percent, below this rate. By the rule fixed in advance, 0.65 or above means the name is enough in principle. That does not show it is what happened. To reach 65.5 percent about three quarters of sitters would have to decide by age, and with 58 choices that share is barely constrained.

**What closes the route in part.** The study matched ethnicity or religion where a name showed it. It did not close age.
