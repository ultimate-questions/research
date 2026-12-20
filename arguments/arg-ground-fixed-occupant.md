---
id: arg-ground-fixed-occupant
title: When necessary existence entails one necessary occupant
question: q-ground-occupancy
logic: Classical predicate reasoning on accessible worlds with fixed candidate labels.
premises:
- claim: h-ground-combine-omissions
- claim: h-ground-minimal-inventory
- claim: h-ground-empty-possible
  negated: true
conclusion: {claim: h-ground-fixed-occupant}
formal: {file: formal/UQ/Occupancy.lean, theorem: UQ.Occupancy.fixed_occupant}
created: {session: 20261220-51291d, by: founder, date: 2026-12-20}
checks: []
---

## Informal statement

1. For any two possible inventories, some possible inventory is contained in both.
2. Some possible inventory has no possible proper subset.
3. No possible inventory is empty.
4. Therefore at least one particular entity exists in every possible world.

Under 1 and 2, a minimal inventory lies inside every inventory. Premise 3 guarantees an occupant of that inventory in classical logic. The same occupant therefore exists throughout.

## How each premise maps to the formal text

| Ledger | Lean in [Occupancy.lean](../formal/UQ/Occupancy.lean) |
|---|---|
| [Combining omissions](../claims/ground/h-ground-combine-omissions.md) | `combine : Combine F w E` |
| [A minimal inventory](../claims/ground/h-ground-minimal-inventory.md) | `minimal : Minimal F w E` |
| Denial of [possible emptiness](../claims/ground/h-ground-empty-possible.md) | `noEmpty : ¬ EmptyPossible F w E` |
| [A fixed occupant](../claims/ground/h-ground-fixed-occupant.md) | `Fixed F w E` |

`E v x` says candidate x exists at world v. Accessibility is measured from a fixed w under F, with no frame conditions. The theorem uses classical contradiction and [the joint absence argument](arg-ground-joint-absence.md). The two formulations express one constraint on belief. Counting them as independent support would count the same proof twice.

## What could defeat the inference?

Dropping 1 permits two disjoint singletons. Dropping 2 permits the infinite tails of the natural numbers. In both examples every world is occupied, yet every individual can be absent. Dropping 3 permits the two inventories {A} and {}, which have a least inventory and no fixed occupant. The Lean examples check all three cases.

The distinction is between “for every world there is an occupant” and “there is an occupant for every world”. The conclusion specifies no unique occupant, creator, mind, fundamental cause or reason for existence. A theory could accept necessary occupancy and reject both the fixed witness and the structural premises that would force one.
