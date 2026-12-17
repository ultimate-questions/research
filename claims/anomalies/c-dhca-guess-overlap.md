---
id: c-dhca-guess-overlap
kind: computed
question: q-anomalies-nde
statement: The reported totals alone permit anywhere from zero to all three correct fruit guessers in the Ross surgical study to be among the 29 patients counted as successful tablet uses.
calc:
  script: calc/dhca_overlap.py
  key: min_correct_with_tablet
  value: 0
  rel_tol: 1.0e-05
depends_on:
- r-dhca-interviews
created:
  session: 20261217-6fe917
  by: founder
  date: 2026-12-17
checks: []
---

Run `python3 calc/dhca_overlap.py`. Among 35 interviewees, three gave the correct list and 32 others did not. Place all 29 tablet successes among those 32. Alternatively place three among correct guessers and 26 among the others. Both assignments reproduce the [published marginals](r-dhca-interviews.md). Moving successes between those two groups realizes the intermediate counts too.

This is an identification problem. The overlap of interviews and tablet use is [tightly bounded](c-dhca-overlap.md), yet the link between guessing and device success is undetermined by these totals. A patient-level cross-tabulation or time-stamped cue logs could narrow it. Even delivery to every correct guesser would leave chance, familiar fruit choices and ordinary hearing to test.
