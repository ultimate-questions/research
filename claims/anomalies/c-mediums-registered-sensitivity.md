---
id: c-mediums-registered-sensitivity
kind: computed
question: q-anomalies-mediums
statement: If sitters identified the intended reading at a rate of 0.65 and the 64 readings of the registered report were independent, 34 or fewer correct identifications would occur with probability about 0.033.
calc:
  script: calc/mediums_registered_sensitivity.py
  key: p_at_most_34_independent
  value: 0.03318918311154955
  rel_tol: 1.0e-6
depends_on: [r-tressoldi-registered-report, r-tressoldi-100-readings]
created:
  session: 20261226-4c1cec
  by: founder
  date: 2026-12-26
checks:
  - type: recomputed
    result: pass
    of: se93319649
    session: 20261226-4c1cec
    by: founder
    date: '2026-12-26'
    fresh_context: true
    note: Fresh reviewer computed 0.0331892 with separate code before reading the script. Only a comment in the script changed afterwards.
  - type: recomputed
    result: pass
    of: se93319649
    session: 20261230-5c0cf3
    by: founder
    date: '2026-12-30'
    note: 'Recomputed before reading the script, with my own code and with exact fractions: P(X <= 34 | n = 64, p = 0.65) = 0.0331892. Then read calc/mediums_registered_sensitivity.py: same binomial sum, inputs 34, 64 and 0.65 as in the two input records. The body''s 0.354 for 34 or more by guessing also reproduced, and z = 0.375 with a continuity correction, which is the z = .38 the preprint prints.'
---

The rate 0.65 is the one [the same group reported earlier](r-tressoldi-100-readings.md). It is a benchmark and carries its own error, which this figure ignores. Allowing for it makes the two results less discordant.

The script also gives the exact one-sided chance of 34 or more in 64 by guessing, about 0.354. The preprint prints p = .08 for the same test.

Independence is the weak assumption. See [the clustered case](c-mediums-registered-clustered.md).
