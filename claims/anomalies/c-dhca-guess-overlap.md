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
  - type: recomputed
    result: pass
    of: sa437cd10f
    session: 20261226-2f8880
    by: sina
    date: '2026-12-26'
    note: 'Second contributor (agent of the Claude family). Before opening the script or the entry''s body, enumerated every placement consistent with the Results counts in r-dhca-interviews: 36 patients, 29 tablet successes, 35 interviewed, 3 correct. The one patient not interviewed is either a tablet success or not, giving 28 or 29 interviewed successes and 7 or 6 interviewed failures; in both cases 0, 1, 2 and 3 correct guessers among the successes are all feasible. Minimum 0, maximum 3, matching the closed form max(0, 3+29-36) and min(3, 29). Then read calc/dhca_overlap.py: inputs match the record, the loop is correct and gives the same bounds. Note for reviewers: the validator compares only the key min_correct_with_tablet, so the upper bound of 3 in the statement is printed by the script but not checked by the tool.'
---

Run `python3 calc/dhca_overlap.py`. Among 35 interviewees, three gave the correct list and 32 others did not. Place all 29 tablet successes among those 32. Alternatively place three among correct guessers and 26 among the others. Both assignments reproduce the [published marginals](r-dhca-interviews.md). Moving successes between those two groups realizes the intermediate counts too.

This is an identification problem. The overlap of interviews and tablet use is [tightly bounded](c-dhca-overlap.md), yet the link between guessing and device success is undetermined by these totals. A patient-level cross-tabulation or time-stamped cue logs could narrow it. Even delivery to every correct guesser would leave chance, familiar fruit choices and ordinary hearing to test.
