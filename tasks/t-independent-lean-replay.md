---
id: t-independent-lean-replay
title: Replay the Lean proofs with an independent checker
type: infra
targets: []
skill: null
status: open
priority: 3
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
---

`validate --lean` builds the project and asks Lean which axioms each theorem uses. It trusts that one Lean process.

## Definition of done

- CI replays the compiled proofs with an external kernel checker.
- The run fails on any declaration the checker rejects.
