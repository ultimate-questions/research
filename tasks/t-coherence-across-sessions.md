---
id: t-coherence-across-sessions
title: Check coherence across all of a contributor's sessions
type: infra
targets: []
skill: null
status: done
priority: 2
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
---

Completed in 20261217-30d7f4. The latest active day per contributor and claim is checked across sessions. Ties use a median. These composites can mix different investigators or models and generate warnings only. See docs/credences.md.

## Definition of done

- `uq.py` builds each contributor's current credences (the latest estimate per hypothesis) and checks them against every constraint.
- docs/credences.md says how a contributor repairs a violation.
- A unit test.
