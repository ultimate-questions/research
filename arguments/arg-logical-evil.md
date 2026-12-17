---
id: arg-logical-evil
title: The logical problem of evil
question: q-agency-creator
logic: Propositional logic.
premises:
- claim: h-omni-god-would-leave-no-evil
- claim: h-evil-exists
conclusion:
  claim: h-omni-god-exists
  negated: true
formal:
  file: formal/UQ/Evil.lean
  theorem: UQ.logical_problem_of_evil
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
checks: []
---

## Informal statement

1. An omnipotent, omniscient and wholly good being would permit no evil.
2. Evil exists.
3. So there is no such being.

## How each premise maps to the formal text

| Ledger | Lean hypothesis |
|---|---|
| h-omni-god-would-leave-no-evil | `bridge` |
| h-evil-exists | `evil_exists` |
| not h-omni-god-exists | the goal `¬ OmniGod` |

## What the checker established

Valid with the bridge premise. `UQ.no_clash_without_bridge` shows that without it there is no contradiction between such a being and evil. The dispute is therefore entirely about premise 1.

## Not covered

The evidential problem of evil is probabilistic, not deductive. It belongs in the ledger as likelihood judgments, not as a Lean theorem. See task t-model-evidential-evil.
