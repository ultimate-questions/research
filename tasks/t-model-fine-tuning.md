---
id: t-model-fine-tuning
title: Write the fine-tuning argument as an explicit probabilistic model
type: calc
targets:
- q-cosmos-laws
- h-laws-design
- h-laws-multiverse-selection
skill: add-calc
status: done
priority: 1
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
---

Fine-tuning arguments are not deductive, so Lean is the wrong tool. They are claims about likelihood ratios.

## Definition of done

- A script in calc/ that takes priors over the four answers and likelihoods of the observed constants under each and returns posteriors.
- Each likelihood entered as a hypothesis so it can be assessed and attacked separately.
- A sensitivity table: which conclusions survive across the range of likelihoods assessors give.

## Outcome (session 20261222-6550d1)

- Script: `calc/fine_tuning_model.py`. Computed claims: [c-ft-model-sensitivity](../claims/cosmos/c-ft-model-sensitivity.md) and [c-ft-brute-measure-span](../claims/cosmos/c-ft-brute-measure-span.md).
- Likelihoods as hypotheses: [h-permit-given-multiverse](../claims/cosmos/h-permit-given-multiverse.md), [h-permit-given-design](../claims/cosmos/h-permit-given-design.md), [h-permit-given-necessity](../claims/cosmos/h-permit-given-necessity.md), [h-permit-given-brute](../claims/cosmos/h-permit-given-brute.md).
- Sensitivity table: in the body of the first computed claim, over a labelled grid of 80 combinations. No assessor has given a likelihood yet, so the third point is met for the grid and not for assessed values. The rerun with assessed values is [t-assess-permit-likelihoods](t-assess-permit-likelihoods.md).

## Scope after the methodology audit

The completed grid treats its four choices as disjoint cases for the purpose of that calculation. The corresponding explanations in q-cosmos-laws can overlap. For example, a designer might choose a multiverse. The broader comparison with mixed cases belongs in the [follow-up](t-assess-permit-likelihoods.md).
