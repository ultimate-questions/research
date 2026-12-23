---
id: arg-pessimum-of-some-quantity
title: Every universe with an unshared history is the pessimum of some quantity
question: q-purpose-optimal
logic: Classical higher-order logic. Quantities are integer-valued functions of outcomes.
premises:
- claim: h-outcome-unshared
conclusion:
  claim: h-pessimum-of-some-quantity
formal:
  file: formal/UQ/Optimum.lean
  theorem: UQ.Optimum.pessimum_of_some
created:
  session: 20261223-ccb977
  by: founder
  date: '2026-12-23'
checks: []
---

## Informal statement

1. No universe that differs from ours in a dimensionless constant has the same physical history as ours.
2. Therefore some quantity that depends only on physical history is strictly smaller for our universe than for every other.

Take the quantity that is 0 for exactly our history and 1 for every other history.

## How each premise maps to the formal text

| Ledger | Lean in [Optimum.lean](../formal/UQ/Optimum.lean) |
|---|---|
| [An unshared history](../claims/purpose/h-outcome-unshared.md) | `sep : Separated out u` |
| [Pessimum of some quantity](../claims/purpose/h-pessimum-of-some-quantity.md) | `PessimumOfSome out u` |

The symbols are as in [the forward argument](arg-optimum-of-some-quantity.md). `PessimumOfSome out u` says that for some `g : O → Int`, every `v` other than `u` has `g (out u) < g (out v)`.

## What the checker established

- The step from premise to conclusion (`pessimum_of_some`) and its converse (`separated_of_pessimum`).
- That this conclusion and the forward one are equivalent (`optimum_iff_pessimum`).

## Why it is entered

It is the mirror of the forward argument and uses the same premise and the same logic. An inference from "optimal for some quantity" to a favourable purpose has an exact twin from "worst for some quantity" to an unfavourable one. Neither has force while the quantity is unrestricted.

## Known objections

As for the forward argument.
