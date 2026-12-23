---
id: arg-affine-bound
title: When a bound on accumulated expansion limits the length of one light ray
question: q-cosmos-origin
logic: Constructive first-order reasoning with the order of natural numbers.
premises:
- claim: h-null-expansion-bound
- claim: h-sustained-past-expansion
conclusion:
  claim: h-finite-null-past
formal:
  file: formal/UQ/AffineBound.lean
  theorem: UQ.affine_bound
created: {session: 20261217-6fe917, by: founder, date: 2026-12-17}
checks:
  - type: faithfulness
    result: pass
    of: s21f8a6d14
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Compared the frozen Lean-first translation in packet B with both linked hypotheses and conclusion. Printed @UQ.affine_bound and definitions and rebuilt in Lean 4.37.0. Positive s and k, one ray and k for every reached n ≥ s, and the existential natural bound match. Finite examples satisfy both premises. No axioms.
  - type: red-team
    result: pass
    of: s21f8a6d14
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Tested empty and singleton samples, dropping either premise, changing k with n and the converse. The reached s prevents an empty witness. A mean 0.75 at n = 2 can satisfy the integer test yet violate the integral bound. Only the integer implication is claimed. The proof leaves maximality, geometry and extensions external.
---

## Informal statement

1. If a ray reaches length n and its mean expansion over that length is at least 1/k, then n ≤ k.
2. On one ray, some positive length s is reached and the same positive floor 1/k holds at every reached length n ≥ s.
3. Every reached length on that ray is at most k. In particular there exists a ray with a finite upper bound.

Lengths and k here are positive integers in fixed units. A light ray is followed back from one fixed event in the classical region under discussion. A choice of affine parameter fixes the scale of length along it. Each average runs back from that same endpoint. For a continuous interval of affine lengths, an upper bound on reached integer lengths also rules out arbitrarily large real lengths. It need not be an attained last point.

| Ledger | Lean |
|---|---|
| Ray reaches length n | `reaches r n` |
| Mean to n is at least 1/k | `above r n k` |
| [Bound from the normalized integral](../claims/cosmos/h-null-expansion-bound.md) | `budget` |
| [One sustained positive floor](../claims/cosmos/h-sustained-past-expansion.md) | `sustained` |
| [Bounded lengths on some ray](../claims/cosmos/h-finite-null-past.md) | `Bounded reaches` |

## What the proof tests

Apply premise 1 at s to get s ≤ k. Shorter lengths are covered by transitivity. At longer lengths use the same k again. The calculation turning a normalized integral bound into premise 1 is external to Lean. So are the geometry, choice of reference observers and the empirical applicability of both premises. The proof treats the two relations as arbitrary.

**Could a finite set of measurements decide this?** For any positive cutoff N, take one abstract ray. Give it mean 1/n at each positive integer n it reaches. Stopping it at N satisfies both premises. Continuing it indefinitely preserves the same observations through N and the same integral bound. Every mean remains positive, yet no one positive floor survives. This tests the order of quantifiers. These are logical models without any claim that a particular spacetime realizes them.

Conversely, with the bound in place, indefinite reach on every ray rules out premise 2. Dropping the bound instead permits an indefinite ray with constant mean one. The Lean file checks both counterexamples and the finite case. Dropping the sustained floor does not force indefinite reach either. A ray ending at N with zero mean suffices.

The [source](../claims/cosmos/r-bgv-affine-bound.md) treats more cases than this argument. [The critique](../claims/cosmos/r-lesnefsky-averages.md) motivates fixing the averaging rule. [The later amendment](../claims/cosmos/r-garcia-saenz-floor.md) uses a common positive bound on every positive real length in the domain. Here only integer lengths from s onward are constrained. Even the finite conclusion concerns one path within one description. To infer [a first moment of all physical reality](../claims/cosmos/h-universe-began-to-exist.md) would require excluding extensions, other phases and histories without a common first time.
