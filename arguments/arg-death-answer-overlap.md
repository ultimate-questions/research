---
id: arg-death-answer-overlap
title: One shared transcript defeats perfect identification
question: q-death-identity
logic: Constructive predicate logic with equality.
premises:
- claim: h-death-answer-overlap
conclusion:
  claim: h-death-answer-id
  negated: true
formal:
  file: formal/UQ/Identity.lean
  theorem: UQ.Identity.indistinguishable
created:
  session: 20261223-f943ca
  by: founder
  date: 2026-12-23
checks: []
---

## Informal statement

1. Two admissible runs have the same view. In one, the respondent is the original person. In the other, the respondent is different.
2. Therefore no rule on the view is always correct. A correct rule would have to accept the first text and reject the identical second text.

## How each premise maps to the formal text

| Ledger | [Identity.lean](../formal/UQ/Identity.lean) |
|---|---|
| h-death-answer-overlap | `pair : Overlap view same` |
| Denial of h-death-answer-id | `¬ Identifiable view same` |

The parameters are a type W of runs, a type O of observable texts, a function view from W to O and a predicate same on W. Instantiate them with the letter test. The physical possibilities and the grounding of same remain external to Lean. Nothing requires two simultaneous successors. There may be a single respondent in each history.

## Probe and mirror

Drop premise 1 and the guarantee can hold. In `distinctTranscripts` two Boolean labels produce different texts, so accepting only the true text works. See [the converse](arg-death-answer-separation.md). The proof says nothing about relative frequencies. A shared text could be much likelier under one account.
