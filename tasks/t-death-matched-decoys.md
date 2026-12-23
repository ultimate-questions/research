---
id: t-death-matched-decoys
title: Test whether interview answers distinguish people with the same demographic profile
type: calc
targets:
- q-death-identity
- c-death-other-person
skill: add-calc
status: open
priority: 1
created:
  session: 20261223-1b1e75
  by: founder
  date: 2026-12-23
---

## Definition of done

Does a recorded interview track more than shared age, party, gender, race and ideology? Start with park_osf_2026, its DATA_TERMS.md, public aggregate README, analysis/individuation_bootstrap.py and r-park-ideology-input. A generic simulation answers a different question from a real person with a similar background.

1. Seek authorised, public, **aggregate** first-answer counts, model option counts and own hits by the same predeclared demographic strata, for identical interview and demographic runs. Require stratum sizes of at least two and report coverage. Exclude directly supplied answers. Keep missing predictions in the denominator.
2. If present, use c-death-other-person separately within strata, weight by eligible people and compare with the unconditional advantage on exactly those people. Apply c-death-retest-floor only with compatible stratum retest totals. Record any residual differences as conditional association.
3. If absent, stop with an explicit inventory of missing aggregates and a publicly releasable pooled statistic that the data holders could compute. Do not retrieve individual answers. Describe how a matched archive control could change interpretation of a successful letter test in q-death-identity.
