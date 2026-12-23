---
id: arg-kalam
title: The kalam cosmological argument, first stage
question: q-agency-creator
logic: First-order logic.
premises:
- claim: h-whatever-begins-has-cause
- claim: h-universe-began-to-exist
conclusion:
  claim: h-universe-has-cause
formal:
  file: formal/UQ/Kalam.lean
  theorem: UQ.kalam
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
checks:
  - type: faithfulness
    result: fail
    of: s7222920db
    session: 20261223-c4e105
    by: founder
    date: '2026-12-17'
    note: 'Lean 4.37.0, #check @UQ.kalam. The universal premise specialises to HasCause cosmos. The conclusion h-universe-has-cause adds “outside itself”, absent from both the general causal principle and the predicate as used in the prose. A one-object model with both predicates true needs no external object. Split off externality or state and defend the stronger bridge.'
---

## Informal statement

1. Whatever begins to exist has a cause.
2. The universe began to exist.
3. So the universe has a cause.

## How each premise maps to the formal text

| Ledger | Lean hypothesis |
|---|---|
| h-whatever-begins-has-cause | `whatever_begins_has_a_cause` |
| h-universe-began-to-exist | `the_universe_began` |
| h-universe-has-cause | the goal `HasCause cosmos` |

## What the checker established

Validity, trivially. The value of writing it down is seeing what the conclusion is: a cause. That the cause is timeless, immaterial or a mind is a second stage with its own premises, which are not yet in the ledger. See task t-formalize-kalam-second-stage.
