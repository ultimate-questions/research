---
id: c-dhca-overlap
kind: computed
question: q-anomalies-nde
statement: From the reported totals alone, at least 28 and at most 29 patients in the Ross surgical study were both interviewed and counted as successful tablet uses.
calc:
  script: calc/dhca_overlap.py
  key: min_interviewed_with_tablet
  value: 28
  rel_tol: 1.0e-05
depends_on:
- r-dhca-interviews
created:
  session: 20261217-6fe917
  by: founder
  date: 2026-12-17
checks:
  - type: recomputed
    result: pass
    of: sbd4678565
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Independent inclusion-exclusion on the Results counts. Lower bound 35 + 29 − 36 = 28 and upper bound min(35,29) = 29. The three matching guesses fit at either endpoint. Confirmed by inspecting and running the allocation script.
---

Run `python3 calc/dhca_overlap.py`. [The Results](r-dhca-interviews.md) give 36 people, 35 interviews and 29 tablet successes. If the one person without an interview had a successful tablet, 28 successes remain among interviewees. Otherwise all 29 remain. The script enumerates both possibilities while also respecting the three correct guesses.

This is a bound on membership in two reported groups. Device success does not certify the particular image, audio playback, timing or the opportunity to perceive it. A missed upload could conceal an actual delivery. Conversely, a working app could start without a scheduled audio cue being reached. Those definitions require event logs. These counts belong to elective surgery only.
