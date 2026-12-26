---
id: c-mediums-registered-clustered
kind: computed
question: q-anomalies-mediums
statement: If the 50 readings of the registered report that concern only 11 deceased persons succeeded or failed together for each person, with groups as equal in size as possible, a true identification rate of 0.65 would give 34 or fewer correct of 64 with probability about 0.17.
calc:
  script: calc/mediums_registered_sensitivity.py
  key: p_at_most_34_clustered
  value: 0.17189262920092696
  rel_tol: 1.0e-6
depends_on: [r-tressoldi-registered-report, r-tressoldi-100-readings]
created:
  session: 20261226-4c1cec
  by: founder
  date: 2026-12-26
checks:
  - type: recomputed
    result: pass
    of: sf1c4aaba5
    session: 20261226-4c1cec
    by: founder
    date: '2026-12-26'
    fresh_context: true
    note: Fresh reviewer computed 0.1718926 with separate code before reading the script, for six groups of 5, five of 4 and 14 singles. Only a comment in the script changed afterwards.
---

This is one illustration and not a bound. It assumes five or four readings for each of the 11 persons, since the preprint does not report the split, and 14 further readings about 14 different persons. A very uneven split raises the figure to about 0.35, the chance that one dominant person fails.

Together with [the independent case](c-mediums-registered-sensitivity.md) it shows how far the answer depends on the split. The test sits badly with the earlier rate if readings are independent and does not rule it out if they hang together strongly. The count of correct readings for each deceased person would settle which.
