---
id: arg-optimum-of-some-quantity
title: Every universe with an unshared history is the optimum of some quantity
question: q-purpose-optimal
logic: Classical higher-order logic. Quantities are integer-valued functions of outcomes.
premises:
- claim: h-outcome-unshared
conclusion:
  claim: h-optimum-of-some-quantity
formal:
  file: formal/UQ/Optimum.lean
  theorem: UQ.Optimum.optimum_of_some
created:
  session: 20261223-ccb977
  by: founder
  date: '2026-12-23'
checks: []
---

## Informal statement

1. No universe that differs from ours in a dimensionless constant has the same physical history as ours.
2. Therefore some quantity that depends only on physical history is strictly greater for our universe than for every other.

Take the quantity that is 1 for exactly our history and 0 for every other history. By premise 1 every other universe has another history and scores 0. Ours scores 1.

## How each premise maps to the formal text

| Ledger | Lean in [Optimum.lean](../formal/UQ/Optimum.lean) |
|---|---|
| [An unshared history](../claims/purpose/h-outcome-unshared.md) | `sep : Separated out u` |
| [Optimum of some quantity](../claims/purpose/h-optimum-of-some-quantity.md) | `OptimumOfSome out u` |

Here `U` is the stock of universes compared, `O` the stock of physical histories, `out v` the history of universe `v` and `u` our universe. A quantity is a function `g : O → Int`, read off the history alone. `Separated out u` says that every `v` other than `u` has `out v ≠ out u`. `OptimumOfSome out u` says that for some `g`, every `v` other than `u` has `g (out v) < g (out u)`.

The ledger's universes are settings of the dimensionless constants. That reading of `U` is not in the formal text, which holds for any stock of alternatives. Nothing is assumed about which universe is actual, about time, causes or how a universe comes to be.

## What the checker established

- The step from premise to conclusion (`optimum_of_some`).
- The converse (`separated_of_optimum`), so the two are equivalent (`optimum_iff_separated`). Being the unique optimum of some quantity says exactly that no other universe has the same history. It says no more.
- The premise is needed. With two universes and one shared history, neither is the unique optimum of anything (`Examples.shared_outcome_blocks`).
- A quantity named beforehand restores content. In a model with two universes, one is the optimum of some quantity and still not the optimum of a given count (`Examples.named_quantity_can_fail`).
- The proof uses classical logic to compare histories. Lean reports the three standard axioms and no others.

It did not establish that the premise is true, that the formal text matches the English, or anything about a named quantity such as the number of black holes.

## The mirror

[The same premise proves that our universe is the unique minimum of some quantity](arg-pessimum-of-some-quantity.md). The two conclusions are equivalent (`optimum_iff_pessimum`).

## What this does to the question

"Our universe is optimal for some quantity" cannot be evidence of anything while "some quantity" is unrestricted, because it holds of every universe with an unshared history. All the content of q-purpose-optimal is in the restriction: which quantities may be named and when they were named. That restriction is not a property of a quantity that logic can test. It is a fact about how the quantity was picked.

One further reading, which is this project's judgment and is not proved here: the quantity "1 for exactly our history" takes as long to state as our history itself. A quantity such as the number of black holes is short to state. If our constants were the peak of a quantity that is short to state, the constants would be compressible to that short statement, and that would be the finding. So a useful limit on quantities is that they are much shorter to state than the constants they are meant to explain.

## A related result from another field

[Work on inferring what an agent wants from what it does](../claims/purpose/r-armstrong-reward-unidentifiable.md) uses the same construction: the reward that is 1 for the agent's own actions and 0 otherwise makes any behaviour look optimal. The logical step carries over. The paper's further claims about simplicity do not, for the reasons given in q-purpose-optimal-aim.

## Known objections

- Nobody defends the unrestricted reading. True. The ledger's hypothesis h-universe-optimized-beyond-observers says "some quantity" with no restriction, and the proof shows what has to be added to it.
- The premise could fail for constants that change nothing observable. Then those constants drop out of every physical quantity and the argument applies to the rest.
