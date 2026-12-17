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
checks: []
---

## Informal statement

If metaphysical modality is reflexive and symmetric and maximal greatness entails necessary existence, then "possibly there is such a being" and "possibly there is not" cannot both be true.

## Why it matters

This turns a proof into a constraint on credences. Anyone who assesses all five premises must leave at least one unit of doubt spread across them. tools/uq.py enforces that for every session. It is a small example of what validation can mean here: the checker cannot say which premise is false but it can say that confidence in all of them at once is incoherent.
