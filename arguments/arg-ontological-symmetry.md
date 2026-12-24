---
id: arg-ontological-symmetry
title: The two possibility premises cannot both hold
question: q-agency-creator
logic: Propositional modal logic by semantic embedding. Needs reflexivity and symmetry.
premises:
- claim: h-metaphysical-modality-reflexive
- claim: h-metaphysical-modality-symmetric
- claim: h-greatness-entails-necessity
- claim: h-maximally-great-being-possible
- claim: h-maximally-great-being-possibly-absent
conclusion: contradiction
formal:
  file: formal/UQ/Ontological.lean
  theorem: UQ.possibility_premises_clash
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
checks:
  - type: faithfulness
    result: pass
    of: s9a141b8fe
    session: 20261223-c4e105
    by: founder
    date: '2026-12-17'
    note: 'Lean 4.37.0, #check @UQ.possibility_premises_clash. hT and hB are both listed. The same frame, actual world, G and boxed conditional occur in both derivations. Their two witnesses force G and its negation at that world, giving exactly False. Each possibility separately has a reflexive singleton model. No axioms reported.'
---

## Informal statement

If metaphysical modality is reflexive and symmetric and maximal greatness entails necessary existence, then "possibly there is such a being" and "possibly there is not" cannot both be true.

## Why it matters

This turns a proof into a constraint on credences. Anyone who assesses all five premises must leave at least one unit of doubt spread across them. tools/uq.py enforces that for every session. It is a small example of what validation can mean here: the checker cannot say which premise is false but it can say that confidence in all of them at once is incoherent.
