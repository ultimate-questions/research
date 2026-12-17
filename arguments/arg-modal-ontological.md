---
id: arg-modal-ontological
title: The modal ontological argument
question: q-agency-creator
logic: Propositional modal logic by semantic embedding. Needs a symmetric accessibility relation (axiom B).
premises:
- claim: h-metaphysical-modality-symmetric
- claim: h-greatness-entails-necessity
- claim: h-maximally-great-being-possible
conclusion:
  claim: h-maximally-great-being-exists
formal:
  file: formal/UQ/Ontological.lean
  theorem: UQ.ontological
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
checks:
  - type: faithfulness
    result: fail
    of: s9877bc5b6
    session: 20261217-30d7f4
    by: founder
    date: '2026-12-17'
    note: 'Lean 4.37.0, #check @UQ.ontological. The listed forward inference with hB is correct, but the prose also claims equivalence given the remaining premises. On a singleton with empty accessibility and G true, symmetry and the nested necessity hold and possibility fails. Verified this model in Lean. Remove the converse or add reflexivity for that direction only.'
---

## Informal statement

1. Necessarily, if a maximally great being exists, it exists necessarily.
2. Possibly, a maximally great being exists.
3. So a maximally great being exists.

## How each premise maps to the formal text

| Ledger | Lean hypothesis |
|---|---|
| h-metaphysical-modality-symmetric | `hB : Symmetric F` |
| h-greatness-entails-necessity | `necessary_if_actual` |
| h-maximally-great-being-possible | `possible` |
| h-maximally-great-being-exists | the goal `G w` |

## What the checker established

- The argument is valid on any symmetric frame. It needs neither reflexivity nor transitivity.
- It is invalid without symmetry. `UQ.ontological_needs_symmetry` gives a two-world countermodel on a reflexive, transitive frame, so the argument fails in S4.
- The proof uses no axioms at all, classical or otherwise.

## What it did not establish

Whether premise 2 is true. Given the other premises, premise 2 is equivalent to the conclusion and the mirror argument arg-reverse-ontological is equally valid. See arg-ontological-symmetry.

## Known objections

The possibility premise cannot be granted on the ground that the being is conceivable, because its absence is equally conceivable. Proponents reply with independent arguments for possibility. Those belong in the ledger as separate arguments for h-maximally-great-being-possible.
