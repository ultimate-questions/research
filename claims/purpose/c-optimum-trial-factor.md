---
id: c-optimum-trial-factor
kind: computed
question: q-purpose-optimal
statement: If six quantities are named in advance and a universe's constants are set with no regard to any of them, the chance that it falls in the top twentieth for at least one is at most 0.30, and 0.265 if the six rankings are independent. To hold that chance to one in twenty, near the optimum has to mean the top 1 part in 120 for each quantity.
calc:
  script: calc/optimum_trials.py
  key: independent_named
  value: 0.2649
  rel_tol: 0.001
depends_on: []
created:
  session: 20261223-ccb977
  by: founder
  date: '2026-12-23'
checks: []
---

Run `python3 calc/optimum_trials.py`.

The model. A universe's constants are drawn in some way that takes no account of any of the K quantities. Rank our universe on one quantity among the universes it could have been. Under the model that rank is uniform, so the chance of the top fraction f is f. The chance of the top fraction for at least one of K quantities is at most K times f whatever the dependence between them, and 1 − (1 − f)^K if the K ranks are independent.

| Quantities named | top 1/20 | top 1/100 | top 1/1000 |
|---|---|---|---|
| 1 | 0.05 | 0.01 | 0.001 |
| 2 | 0.10 | 0.02 | 0.002 |
| 6 | 0.26 | 0.06 | 0.006 |
| 10 | 0.40 | 0.10 | 0.010 |
| 20 | 0.64 | 0.18 | 0.020 |
| 50 | 0.92 | 0.39 | 0.049 |

With independent ranks and the top twentieth, fourteen named quantities give even odds of at least one hit.

The inputs are conventions and not measurements. Six is the number of candidates listed in q-purpose-optimal on the day of this session. The top twentieth and one in twenty are the customary thresholds and nothing more.

What the result does not show:

- Where our universe falls on any quantity. No rank has been computed.
- The right comparison when observers are taken into account. Then the rank has to be taken among universes with observers, and a quantity tied to the number of observers will rank high for that reason alone.
- That the six are independent. Black holes, habitable planets and entropy production all depend on stars. Dependence lowers the chance below the independent figure and never above the bound of 0.30.
- A count for quantities nobody wrote down. With no list at all the chance of some hit is one ([argument](../../arguments/arg-optimum-of-some-quantity.md)).

The same correction is standard wherever many places are searched for one signal. No source for it was opened this session.
