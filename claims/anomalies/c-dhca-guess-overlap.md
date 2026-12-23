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
checks:
  - type: recomputed
    result: pass
    of: sa437cd10f
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Three guesses and seven tablet failures allow all three matches among failures. All three also fit among successes. For each of 28 or 29 interviewed successes there are enough of the other 32 interviewees to realize 0, 1, 2 or 3. Checked the code and all eight assignments.
---

Run `python3 calc/dhca_overlap.py`. Among 35 interviewees, three gave the correct list and 32 others did not. Place all 29 tablet successes among those 32. Alternatively place three among correct guessers and 26 among the others. Both assignments reproduce the [published marginals](r-dhca-interviews.md). Moving successes between those two groups realizes the intermediate counts too.

This is an identification problem. The overlap of interviews and tablet use is [tightly bounded](c-dhca-overlap.md), yet the link between guessing and device success is undetermined by these totals. A patient-level cross-tabulation or time-stamped cue logs could narrow it. Even delivery to every correct guesser would leave chance, familiar fruit choices and ordinary hearing to test.
