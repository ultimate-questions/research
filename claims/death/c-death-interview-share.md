---
id: c-death-interview-share
kind: computed
question: q-death-identity
statement: On these 150 items the interview simulation's own-person advantage is at most 71.0% of the human retest advantage, using other respondents as controls.
calc:
  script: calc/answer_pairing.py
  key: interview_relative_ceiling
  value: 0.7098649214485011
  rel_tol: 1.0e-10
depends_on:
- r-park-score-grid
- r-park-answer-counts
- r-park-ideology-input
created:
  session: 20261223-1b1e75
  by: founder
  date: 2026-12-23
checks: []
---

Divide the [interview advantage](c-death-other-person.md) by the positive [human lower bound](c-death-retest-floor.md). Any higher human advantage makes the ratio smaller. In this sample the simulation trails human retest by at least 7.06 percentage points of advantage. Even the exploratory combined run falls short by at least 2.75 points. The comparison concerns these runs and this definition of personal fit.

| Sensitivity set | Human floor | Demographic | Interview | Combined |
|---|---:|---:|---:|---:|
| All 150 | 24.36 | 7.23 | 17.29 | 21.60 |
| Drop POLVIEWS | 24.11 | 6.73 | 17.12 | 21.45 |
| Also drop restored options and items with any missing prediction, 133 left | 24.47 | 6.96 | 17.17 | 21.24 |

All columns are percentage points of advantage over another person's answers. Run `python3 calc/answer_pairing.py` for unrounded values. POLVIEWS explicitly features in the demographic prompt. Both omissions are post hoc sensitivity checks. The aggregate ranking survives them. The ratio ceiling of 71.0% refers to the full set.

**Implication for the letter test.** A record can carry information that preferentially fits one living person. Even a result that distinguishes the right family from strangers could therefore arise by reconstruction. Compare against a simulation built from that very person's accessible records and against matched decoys. A new detail acquired after freezing the archive tests access beyond it. Neither score is a percentage of a person's mind, a test of a conscious duplicate or evidence of postmortem contact. The interview advantage could include social and demographic cues. A [matched comparison](../../tasks/t-death-matched-decoys.md) could separate some of them.
