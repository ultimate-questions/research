---
id: t-bind-premises-to-theorem
title: Tie each premise of an argument to a hypothesis of its Lean theorem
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

An argument file lists ledger hypotheses as premises and names a Lean theorem. Whether the two match is judged by the faithfulness review alone. Until that review passes from another session the argument constrains nobody, which is the present safeguard.

## Definition of done

- The argument file maps each premise to a named hypothesis of the theorem and the tool checks, through Lean, that the theorem has exactly those hypotheses.
- `uq.py brief` prints the statement of the theorem as Lean elaborates it, so that notation cannot disguise it.
