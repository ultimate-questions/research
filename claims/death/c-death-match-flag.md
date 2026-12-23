---
id: c-death-match-flag
kind: computed
question: q-death-identity
statement: Using Park et al.'s displayed rates as exact inputs, optimal source accuracy from one match flag in a balanced retest versus interview simulation comparison is 0.55045.
calc:
  script: calc/response_match.py
  key: interview_one_flag
  value: 0.55045
  rel_tol: 1.0e-10
depends_on:
- r-park-retest
- r-park-interview
- r-park-combined
created:
  session: 20261223-f943ca
  by: founder
  date: 2026-12-23
checks: []
---

## What is the judge told?

Pick either a living person's retest or a simulation with equal frequency by design. Show a single bit telling whether the response matches that person's first-wave response. Hide the person, item, answer, timing and all other cues. Use the published person-averaged rates as the two match frequencies, as if sampling a person uniformly and then a scored item uniformly for that person. The score is the proportion of correct **source** decisions across both kinds of trial.

Let p be human agreement and q simulation agreement. There are four deterministic rules. The two constant rules each score 1/2. Calling a match human and a mismatch simulated scores (p + 1 − q)/2. Reversing this rule gives the complementary score. Randomising mixes these rules, so the maximum is (1 + |p − q|)/2.

| Simulation | p | q | Best correct fraction |
|---|---:|---:|---:|
| Interview | 0.7953 | 0.6944 | 0.55045 |
| Survey plus interview | 0.7953 | 0.7277 | 0.5338 |

Run `python3 calc/response_match.py` for both. These digits reproduce arithmetic on rounded inputs. Sampling uncertainty and performance on new people are unestimated. The paper measured agreement, and this hypothetical comparison changes the question. The score is neither the chance a particular matching reply is human nor a probability of survival. Seeing more evidence changes the task. See [many answers](c-death-match-count.md).
