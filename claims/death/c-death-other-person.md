---
id: c-death-other-person
kind: computed
question: q-death-identity
statement: In the Park sample, interview simulations match their intended respondent's initial answer 17.294 percentage points more often than another respondent's answer to the same item.
calc:
  script: calc/answer_pairing.py
  key: interview_advantage
  value: 0.17293880292653868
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

## What changes when the name changes?

Keep every prediction fixed. Compare it to the same person's first answer and to each of the other 1,051 people's first answers, on the same question. All people and questions have equal weight. Report the difference in match rates. Any rule giving everybody the same answer to a question scores exactly zero advantage there, however popular the answer.

| Public run | Intended person | Other person | Advantage in percentage points |
|---|---:|---:|---:|
| Demographic | 60.42% | 53.19% | 7.23 |
| Interview | 69.44% | 52.15% | 17.29 |
| Survey plus interview | 72.77% | 51.17% | 21.60 |

For a question let f and g count original and predicted responses by option. The sum of fᵢgᵢ counts all matching ordered pairs, including the C correct own-person pairs. Subtract C and divide by N(N−1) for the other-person rate. Subtract that rate from C/N and average across questions. Missing predictions score zero either way. Run `python3 calc/answer_pairing.py`. Differences use unrounded inputs.

On USEWWW* the simulation answered Yes for everyone. It beat the real retest 1,039 to 1,032 yet gained zero from correct pairing. On POSSLQ/Y (partner and living arrangement), it matched 1,008 times and gained about 63 percentage points from correct pairing. Thus a high hit rate can mean very different things on two questions.

This is an aggregate re-pairing calculation. The comparison in Park et al. v4 pp. 11–12 and the archive's analysis/individuation_bootstrap.py instead uses a generic simulation with 200 participants. The advantage here includes group membership and any cues already available in the prompt. The many comparisons share respondents and are not independent observations. See [the human comparison](c-death-interview-share.md).
