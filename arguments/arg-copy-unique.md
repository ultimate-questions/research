---
id: arg-copy-unique
title: How a sole archive successor could be the original
question: q-mind-copy
logic: Constructive propositional reasoning over three fixed histories and two sites.
premises:
- claim: h-copy-qualifies
- claim: h-copy-unique-rule
conclusion:
  claim: h-copy-alone
formal:
  file: formal/UQ/Successor.lean
  theorem: UQ.Successor.sole_successor
created:
  session: 20261223-45fadc
  by: founder
  date: 2026-12-23
checks: []
---

## Informal statement

1. In A alone there is exactly one successor with the right causal psychological connection, at A.
2. In each of the three histories any such unique successor is the original.
3. Therefore in A alone the original wakes at A.

## How each premise maps to the formal text

| Ledger | [Successor.lean](../formal/UQ/Successor.lean) |
|---|---|
| h-copy-qualifies | `qualifies : Unique q (.solo false) false` |
| h-copy-unique-rule | `rule : UniqueRule q same` |
| h-copy-alone | `Alone same` |

Functions q and same label psychological qualification and identity respectively, within each history. False names A and true names B. Only the two candidate sites are in scope. The proof applies the proposed rule. It does not derive psychological qualification from the mere existence of memories.

## What the countermodel buys

In `rival`, each active site qualifies but only a lone activation continues the original. This satisfies both premises and preserves equal sites and exclusivity. It violates the preservation premise of [the negative argument](arg-copy-independent.md). The change in the identity relation requires no physical signal from the second site.

Without 1, no one may qualify and the rule can hold vacuously. Without 2, every active site may qualify while no site continues the original. The final two examples implement these tests. The rule gives a coherent rival without deciding which sense of persistence we should value.
