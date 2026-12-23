---
id: q-ground-occupancy
title: Which pattern of existence holds across the ways reality could have been?
parent: q-ground-options
type: conceptual
decidability: no-known-method
status: mapped
priority: 1
resolution: A defensible account of metaphysical possibility that selects one of the three patterns below. A model shows logical consistency only.
---

## Terms

An **inventory** lists everything that exists in a possible world. Consider all worlds possible from here, including actuality. Use the same candidates throughout, including possible replacements for actual things. Each label identifies a candidate whose presence or absence is specified separately in each world. Unused labels make no difference. Compare inventories by inclusion, even for infinite lists.

Count entities of every kind a theory treats as real, including space, laws or abstract structures if the theory grants them existence in their own right. The model's world labels and mathematical apparatus do not automatically count. An empty inventory has no entities in this sense. An ordinary vacuum still contains spacetime. A theory that rejects this way of talking about worlds or identity can decline the question.

## The three answers

[Download the interactive example](../docs/examples/occupancy.html) and open the file in a browser. Toggle the possible worlds or move the starting point of an infinite list.

| Pattern | Example inventories | What follows |
|---|---|---|
| [Emptiness is possible](../claims/ground/h-ground-empty-possible.md) | {A}, {} | Every candidate can be absent. |
| [A fixed occupant](../claims/ground/h-ground-fixed-occupant.md) | {A}, {A, B} | A exists in every world. |
| [Only varying occupants](../claims/ground/h-ground-varying-occupants.md) | {A}, {B} | Something always exists, yet each thing can be absent. |

In the last row, both worlds are possible from either world. This access relation is reflexive, symmetric and transitive. To make both candidates actual, add a world {A, B}. The same inference still fails.

The [Lean theorem](../formal/UQ/Occupancy.lean) `trichotomy` proves that exactly one row applies in the model. The joint assessment rule in [ground.yaml](../constraints/ground.yaml) concerns only these three hypotheses. Accepting the model is a condition for assessing any of them.

## Why it matters

If we ask whether *this very composite* could have failed to exist, the possible absence of one essential part suffices. A different composite could take its place. To ask whether *anything at all* must exist, all possible replacements matter too. The second question motivates this project.

The [joint absence argument](../arguments/arg-ground-joint-absence.md) and [its contrapositive](../arguments/arg-ground-fixed-occupant.md) test two premises about possible inventories. Neither premise concerns what caused a universe. Compare the [first stage of the kalam](../arguments/arg-kalam.md), which requires a beginning.

This partition classifies existence across worlds. It leaves the [explanation of existence](q-ground-options.md) open. Even a necessary entity might depend on another. Its necessity alone gives no agency, explanatory power or priority.
