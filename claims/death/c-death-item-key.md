---
id: c-death-item-key
kind: computed
question: q-death-identity
statement: In the balanced Park retest versus interview comparison, optimal in-sample source accuracy using the question key and one match flag is 0.551686.
calc:
  script: calc/answer_pairing.py
  key: interview_source_revealed
  value: 0.5516856780735108
  rel_tol: 1.0e-10
depends_on:
- r-park-score-grid
- r-park-ideology-input
created:
  session: 20261223-1b1e75
  by: founder
  date: 2026-12-23
checks: []
---

## Reproducing the comparison

Run `python3 calc/answer_pairing.py`. Each condition has 157,800 cells. Counts matching Wave 1 were 125,491 for retest, 109,581 for interview, 95,338 for demographic and 114,837 for combined. These reproduce Table S5 at 79.53%, 69.44%, 60.42% and 72.77%. All 150 keys and denominators agreed. The reservation fixed interview and demographic before comparison. Combined was added afterwards to test a stronger competitor.

Use a uniform question and person, balanced source, and reveal only a yes/no match to their earlier answer. At each item, call a match human if human agreement is higher, otherwise simulated. Reverse the decision for a miss. With a tie either decision works. This gives half of one plus the mean absolute difference of the two rates. If the key is hidden, take the absolute difference of means instead. Exact counts explain the small difference from [the earlier rounded calculation](c-death-match-flag.md).

| Comparator | Key hidden | Key shown |
|---|---:|---:|
| Interview | 55.041% | 55.169% |
| Demographic | 59.554% | 59.702% |
| Survey plus interview | 53.376% | 53.838% |

Interview beats retest on 15 items. The keys are `COMPUSE*`, `EVWORK`, `FUCITZN`, `JEW16*`, `MNTHSUSA`, `PARTFULL`, `POSSLQ/Y`, `RACDIF2`, `SATJOB`, `SPKHOMO/Y`, `USCITZN*`, `USEWWW*`, `WEBMOB`, `WKSUB1` and `WKSUP1`. The script lists the other runs' reversals. Demographic includes [a direct cue](r-park-ideology-input.md).

These are best decisions on the scoring data. In a new study, split by person before fitting, keeping all of each person's observations together. Learn directions only in training, freeze them including tie handling, then compare both rules on untouched people with paired uncertainty by participant. Source recognition from one flag differs from [linking a record to the intended person](c-death-other-person.md).
