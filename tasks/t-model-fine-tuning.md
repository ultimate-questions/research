---
id: t-model-fine-tuning
title: Write the fine-tuning argument as an explicit probabilistic model
type: calc
targets:
- q-cosmos-laws
- h-laws-design
- h-laws-multiverse-selection
skill: add-calc
status: open
priority: 1
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
---

Fine-tuning arguments are not deductive, so Lean is the wrong tool. They are claims about likelihood ratios.

## Definition of done

- A script in calc/ that compares explicit generative models, including mixed cases, and conditions on the same observer selection rule. Normalise only over disjoint and exhaustive model cases. Otherwise report pairwise likelihoods under stated assumptions.
- Each likelihood entered as a hypothesis so it can be assessed and attacked separately.
- A sensitivity table: which conclusions survive across the range of likelihoods assessors give.
