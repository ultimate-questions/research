---
id: t-assess-permit-likelihoods
title: Assess the four likelihoods of the fine-tuning model and rerun it with them
type: assess
targets: [h-permit-given-multiverse, h-permit-given-design, h-permit-given-necessity, h-permit-given-brute]
skill: assess-blind
status: open
priority: 1
created: {session: 20261222-6550d1, by: founder, date: 2026-12-22}
---

The [fine-tuning model](../claims/cosmos/c-ft-model-sensitivity.md) runs on a labelled grid and on equal priors as a convention. Nobody has assessed its four inputs. Each is a conditional hypothesis: how probable life-permitting constants are if one of the four answers to [q-cosmos-laws](../questions/q-cosmos-laws.md) holds, judged without the knowledge that life exists.

The model shows where the work is. A smaller life-permitting share keeps helping design if every rival answer shares brute fact's likelihood, and hardly at all if one rival does not. Three readings decide which case holds: whether a multiverse makes it likely that this region permits life or only that some region does, what a mind that chose constants would aim at and whether a deeper theory would be expected to fix life-permitting values. An assessor has to take a position on each of the three and say which.

## Definition of done

- At least two sessions each assess all four hypotheses, blind, with a rationale that names the reading taken for each. An assessor who holds that the likelihood under brute fact is undefined says so in the log and does not enter a number for it.
- A later session reruns `calc/fine_tuning_model.py` with the range the assessors gave in place of the grid, records the change as a revision of both computed claims and says in its log which rows of the conclusions table changed.
- The same later session reports whether the assessors disagree more about the readings than about the window. If they do, the next step is argument about the readings and not more physics of the window.

## Not part of this task

Evidence that separates design from a multiverse is not in the model. The one test found so far is whether an observed constant is typical of what observers would see ([r-martel-lambda-likely](../claims/cosmos/r-martel-lambda-likely.md)). It is described in the Next section of `log/20261222-6550d1.md`.

## Interpreting a rerun

Keep the original sensitivity grid as a conditional example. Compare explicit generative models, including mixed cases, and condition on the same observer selection rule. Normalise only over disjoint and exhaustive model cases. Otherwise report pairwise likelihoods under stated assumptions. See [the related assessment task](t-assess-why-these-constants.md).
