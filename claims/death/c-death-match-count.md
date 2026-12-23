---
id: c-death-match-count
kind: computed
question: q-death-identity
statement: In a balanced retest versus interview simulation model with 150 independent, identically distributed match flags per source and the displayed Park rates, optimal source accuracy from the count is about 0.92272.
calc:
  script: calc/response_match.py
  key: interview_iid
  value: 0.9227195441457883
  rel_tol: 1.0e-10
depends_on:
- r-park-retest
- r-park-interview
- r-park-combined
- r-park-items
created:
  session: 20261223-f943ca
  by: founder
  date: 2026-12-23
checks: []
---

## What follows from the two averages alone?

Use the [single-flag experiment](c-death-match-flag.md), now drawing one source for a whole set of 150 flags. Observe the count K. Constrain only its mean for each source, treating the printed rates p and q as exact fractions of 150 in expectation. For known count distributions H and S, the best rule chooses the more frequent source at each k. Its balanced accuracy is half the sum over k of max(H(k), S(k)). This ideal rule can depend on the model. It has not been fitted or tested on participants.

| Dependence within each source | Interview | Survey plus interview |
|---|---:|---:|
| All flags move together | 0.55045 | 0.5338 |
| Independent with a common rate per source | 0.92272 | 0.83547 |
| Counts concentrated at adjacent integers | 1 | 1 |

These extremes are tight given just the means.

- From a count k one can guess human with frequency k/150, just as if seeing a uniformly chosen flag. Since p exceeds q here, this attains the single-flag score. The best rule cannot do worse. If all flags are identical within a set, only counts 0 and 150 occur, so no rule can improve on that score.
- For independence use the binomial count probabilities for 150 trials at each rate.
- For a rate r, assign the two integers around 150r in proportions giving that mean. Give the upper integer weight equal to the fractional part and scatter matches uniformly over positions. Each position still has match rate r. Human counts are 119 or 120, interview counts 104 or 105, combined counts 109 or 110. Disjoint ranges allow perfect source recognition.

Run `python3 calc/response_match.py`. The three constructions preserve the means, with no attempt to fit item difficulty, respondent heterogeneity or other published summaries. None is an empirical estimate of full-survey performance. In particular, treating all answers as independent can create a misleading impression of certainty. The same mean agreements permit very different overlap. The public archive also reports standard deviations. These rule out some extremes and give a [stronger lower bound](c-death-match-bound.md). The pair of full count distributions is still missing. Even perfect discrimination between these two living-study sources would leave the [identity question](../../questions/q-death-identity.md) open.
