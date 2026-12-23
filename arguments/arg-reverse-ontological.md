---
id: arg-reverse-ontological
title: The reverse modal ontological argument
question: q-agency-creator
logic: Propositional modal logic by semantic embedding. Needs a reflexive accessibility relation (axiom T).
premises:
- claim: h-metaphysical-modality-reflexive
- claim: h-greatness-entails-necessity
- claim: h-maximally-great-being-possibly-absent
conclusion:
  claim: h-maximally-great-being-exists
  negated: true
formal:
  file: formal/UQ/Ontological.lean
  theorem: UQ.reverse_ontological
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
checks:
  - type: faithfulness
    result: pass
    of: s39eac786e
    session: 20261223-c4e105
    by: founder
    date: '2026-12-17'
    note: 'Lean 4.37.0, #check @UQ.reverse_ontological. hT instantiates the nested necessity at the actual world. G there would force G at the accessible witness of possible absence, giving exactly the negated goal. One reflexive world with G false satisfies the premises. Reads G propositionally, with no identity across worlds inferred. No axioms reported.'
---

## Informal statement

1. Necessarily, if a maximally great being exists, it exists necessarily.
2. Possibly, no maximally great being exists.
3. So no maximally great being exists.

## How each premise maps to the formal text

| Ledger | Lean hypothesis |
|---|---|
| h-metaphysical-modality-reflexive | `hT : Reflexive F` |
| h-greatness-entails-necessity | `necessary_if_actual` |
| h-maximally-great-being-possibly-absent | `possibly_absent` |
| not h-maximally-great-being-exists | the goal `¬ G w` |

## What the checker established

Valid on any reflexive frame. Reflexivity (axiom T) and symmetry (axiom B) are independent conditions: neither implies the other, so neither argument needs a weaker logic than the other. What differs is how disputed the two conditions are. Nearly every account of necessity accepts T. B is contested. The mirror argument therefore rests on the less disputed of the two.
