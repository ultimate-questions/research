---
id: t-coherence-across-sessions
title: Check coherence across all of a contributor's sessions
type: infra
targets: []
skill: null
status: open
priority: 2
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
---

Coherence is checked inside each session. A contributor can assess one member of a partition in each of several sessions and never be checked.

## Definition of done

- `uq.py` builds each contributor's current credences (the latest estimate per hypothesis) and checks them against every constraint.
- docs/credences.md says how a contributor repairs a violation.
- A unit test.
