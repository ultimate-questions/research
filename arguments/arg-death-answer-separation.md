---
id: arg-death-answer-separation
title: Disjoint transcripts suffice for a perfect rule in principle
question: q-death-identity
logic: Classical predicate logic with equality and proof by contradiction.
premises:
- claim: h-death-answer-overlap
  negated: true
conclusion:
  claim: h-death-answer-id
formal:
  file: formal/UQ/Identity.lean
  theorem: UQ.Identity.separation
created:
  session: 20261223-f943ca
  by: founder
  date: 2026-12-23
checks: []
---

## Informal statement

1. No possible text occurs both when the respondent is the original person and when the respondent is different.
2. Therefore a perfect rule exists. Accept exactly those texts produced in some run where the respondent is the original. Such a run witnesses acceptance of its own text. A false acceptance would give the forbidden pair.

## How each premise maps to the formal text

| Ledger | [Identity.lean](../formal/UQ/Identity.lean) |
|---|---|
| Denial of h-death-answer-overlap | `disjoint : ¬ Overlap view same` |
| h-death-answer-id | `Identifiable view same` |

W is the set of admissible runs of the letter test, O the possible texts, view the visible text and same the independently specified identity predicate. Classical reasoning turns impossibility of a false acceptance into a positive identity judgment. The rule is a mathematical predicate. The proof gives no procedure for finding the list of possible texts or testing membership in it.

## Probe and mirror

Drop premise 1 and `sharedTranscript` supplies a countermodel with two different labels and one fixed text of any length. Apply [the overlap argument](arg-death-answer-overlap.md). A single success in an actual trial does not demonstrate disjointness. If only one label is possible, classification is trivial and carries no evidence of contact.
