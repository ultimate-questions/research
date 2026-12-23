---
id: arg-copy-independent
title: Why a second possible reconstruction bears on waking as the only one
question: q-mind-copy
logic: Constructive propositional reasoning over three fixed histories and two sites.
premises:
- claim: h-copy-equal-sites
- claim: h-copy-independent
- claim: h-copy-exclusive
conclusion:
  claim: h-copy-alone
  negated: true
formal:
  file: formal/UQ/Successor.lean
  theorem: UQ.Successor.single_copy
created:
  session: 20261223-45fadc
  by: founder
  date: 2026-12-23
checks: []
---

## Informal statement

1. A alone would be the original if and only if B alone would be.
2. Any identity achieved alone is preserved when the other isolated site also runs.
3. In Both the original cannot be both distinct people.
4. Therefore the original does not wake at A even in A alone.

Assume the opposite of 4. By 1 the second site also succeeds alone. By 2 both succeed together, contradicting 3. No symmetry of the outcomes in Both is required.

## How each premise maps to the formal text

| Ledger | [Successor.lean](../formal/UQ/Successor.lean) |
|---|---|
| h-copy-equal-sites | `sites : EqualSites same` |
| h-copy-independent | `keep : Independent same` |
| h-copy-exclusive | `one : Exclusive same` |
| Denial of h-copy-alone | `¬ Alone same` |

The function same labels a site within a history. False names A and true names B. Each label says whether the subject at the site is that history's original. All three histories are stipulated available for comparison. Lean does not establish their physical possibility, the existence of consciousness, or any particular causal account of it.

## Where the argument can fail

| Drop | Assignment in Lean | Result |
|---|---|---|
| 1 | privileged | Only A is ever the original, even when B runs alone. |
| 2 | unbranched | A sole successor succeeds at either site. When both run, neither succeeds. |
| 3 | active | Every active site succeeds. This could model psychological inheritance. |

Each row preserves the other two premises and permits A alone to succeed. The [mirror argument](arg-copy-unique.md) develops the second row. Theorem `crux` also proves that with 1 and 3 fixed, 2 is equivalent to the negative conclusion. If neither site succeeds alone, the preservation requirement holds vacuously. The substantive work is defending 2 independently. The count of premises is no evidence for it.
