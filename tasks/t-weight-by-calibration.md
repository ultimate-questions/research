---
id: t-weight-by-calibration
title: Weight pooled credences by measured calibration
type: infra
targets:
- h-calibration-transfers
skill: null
status: open
priority: 3
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
---

Pooling is an unweighted median. Once enough forecasts have resolved, assessors can be weighted by how well calibrated they proved to be, as in Cooke's classical model (sources `cooke1991`, `colson2018`).

## Definition of done

- `uq.py pool --weighted` reports a performance-weighted pool next to the median.
- docs/credences.md says when to prefer which, with the evidence.
- Not before at least thirty forecasts have resolved.
