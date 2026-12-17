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
checks:
  - type: faithfulness
    result: fail
    of: sedf7a3737
    session: 20261217-30d7f4
    by: founder
    date: '2026-12-17'
    note: 'Lean 4.37.0, #check @UQ.logical_problem_of_evil. The negation and modus tollens are correct for one Evil. The bridge refers to permitting any evil, while h-evil-exists asserts bad suffering. The text needs a premise that such suffering is an evil this being would prevent, or a bridge explicitly ruling out that same suffering. No valuation of the two atoms supplies this interpretation.'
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
