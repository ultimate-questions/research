---
id: arg-ground-joint-absence
title: When separate possible absences can all occur together
question: q-ground-occupancy
logic: Constructive predicate reasoning on accessible worlds with fixed candidate labels.
premises:
- claim: h-ground-combine-omissions
- claim: h-ground-minimal-inventory
- claim: h-ground-fixed-occupant
  negated: true
conclusion: {claim: h-ground-empty-possible}
formal: {file: formal/UQ/Occupancy.lean, theorem: UQ.Occupancy.joint_absence}
created: {session: 20261220-51291d, by: founder, date: 2026-12-20}
checks: []
---

## Informal statement

1. Any two possible inventories admit a possible inventory contained in both.
2. Some possible inventory M has no possible proper subset.
3. No particular entity exists in every possible world.
4. Therefore there is a possible world with an empty inventory.

Take any possible inventory V. Premise 1 gives an inventory inside both M and V. By premise 2 it must equal M. So M is contained in every V. Each occupant of M would then exist everywhere. Premise 3 leaves M empty.

## How each premise maps to the formal text

| Ledger | Lean in [Occupancy.lean](../formal/UQ/Occupancy.lean) |
|---|---|
| [Combining omissions](../claims/ground/h-ground-combine-omissions.md) | `combine : Combine F w E` |
| [A minimal inventory](../claims/ground/h-ground-minimal-inventory.md) | `minimal : Minimal F w E` |
| Denial of [a fixed occupant](../claims/ground/h-ground-fixed-occupant.md) | `noFixed : ¬ Fixed F w E` |
| [Possible emptiness](../claims/ground/h-ground-empty-possible.md) | `EmptyPossible F w E` |

Here `F.R w v` makes v accessible from w, and `E v x` says x exists at v. The stock of labels X is fixed across worlds. No frame conditions are needed. In classical logic premise 3 is equivalent to each candidate being absent somewhere. The proof itself only uses the negative formulation. No properties of causation, time, physics or the identity of composites are assumed.

## Exactly what the extra premises buy

The intersection of all possible inventories is the set of occupants common to all. The intersection need not itself be possible. Theorem `least_iff` shows that premises 1 and 2 together say exactly that it is possible. Given premise 3, `exact_test` shows that their conjunction is equivalent to possible emptiness. This identifies the logical burden of the step. It gives no independent reason to accept either extra premise.

| Drop | Accessible inventories | Why the conclusion fails |
|---|---|---|
| 1 | {A}, {B} | Both are minimal. There is no possible subset of their intersection. |
| 2 | For every natural n, the integers n, n+1, … | Take the later starting index to combine any two. Every inventory still has a proper possible subset and contains its own starting index. |
| 3 | {A} alone | The same A is present throughout. |

These are `Examples.two_worlds`, `Examples.tails` and `Examples.constant_inventory`. The second even lets us omit any prescribed finite list at once by starting above its largest index (`finite_absences`). `empty_alternative` checks that all three premises can hold together with a populated actual world.

## Two readings to keep separate

**This particular whole.** If losing a particular part rules out this very composite, one possibility without that part is enough to lose the composite (`essential_part`). A world full of other things would still qualify. The [distinction in Carroll](../claims/ground/r-ground-carroll-whole.md) motivates the broader question of losing every occupant.

**An earlier empty time.** The [Third Way passage](../claims/ground/r-ground-aquinas-third-way.md) also invites a temporal test. Let n count ticks before today, with no earliest tick. At n exactly n and n+1 are alive. For any x, at every tick further back than x, x is absent. Yet every tick shares a living occupant with the preceding tick (`overlapping_lives`). For example, today has 0 and 1, yesterday had 1 and 2. This refutes the timing inference from individual past absence alone. It grants an unbounded past for the example and assigns no causes. It leaves arguments against an infinite regress untouched.

The [affine length argument](arg-affine-bound.md) likewise distinguishes bounds that change with each case from one bound that works throughout. Only the logic of that distinction transfers. A length bound on a ray supplies neither premise about possible inventories.
