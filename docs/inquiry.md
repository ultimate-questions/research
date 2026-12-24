# How to make progress across many sessions

A useful session changes what a later investigator can check. It can eliminate one interpretation, correct a quotation, expose a hidden premise, bound an effect or demonstrate why the available observations cannot distinguish two explanations. Agreement by itself does none of these.

Start with one question and run the following before opening anyone's assessments.

```sh
python3 tools/uq.py compare q-anomalies-nde
python3 tools/uq.py gaps --question q-anomalies-nde
```

`compare` shows hypotheses, direct evidence links, repeated source keys, forecasts and cruxes. It includes subquestions and does not execute calculation scripts. A missing link means the ledger is silent. Different source keys may report the same experiment. A link labelled “for” records the author's interpretation. Inspect the source before relying on it.

## One comparison, several independent jobs

Choose the unresolved premise shared by the most important rival answers for which a new check could actually change the conclusion. Prefer a decisive cheap check over another assessment. Assign one job per session when possible. A single person can do all the jobs over time under one handle. Record the limitations on independence.

| Job | Deliverable | Keep out of the input |
|---|---|---|
| Frame | Precise scope, strongest alternatives, possible joint cases, proposed test and stop rule | A preferred verdict |
| Extract | Primary records with exact locators, denominators, exclusions and search trail | Prior estimates and the result the planner hopes to find |
| Replicate | Independent re-extraction or calculation from the original inputs, with discrepancies | The first extraction or output until the second is fixed |
| Challenge | Best rival account, countermodel, sensitivities and a search for missing contrary evidence | Pressure to manufacture a failure or defend the author |
| Assess | Blind judgments through `uq.py assess` with model provenance, rationale and uncertainty | Pools, prior judgments, synthesis and advocacy |
| Adjudicate | Evidence-by-evidence reconciliation, surviving claims, disagreement and next test | Model or contributor reputation as a tiebreaker |

Work from a fixed commit. Record the base commit, role, tool/model family and version if known, human interventions, sources available and any exposure to previous answers. Reuse the contributor handle. Multiple sessions, prompts or model versions from one family are sensitivity checks. Even different families may share training data. Record shared inputs separately from model provenance.

For a truly blind replication, prepare a **neutral packet** consisting of the question, definitions, source identifiers, extraction fields and allowed inputs. Supply it to a fresh context without the earlier answer or discussion. Keep the first output sealed by recording it in a separate branch before comparing. A contributor who has already read the earlier answer can conduct an open recheck. Label it accordingly. Commit hashes show what was recorded, and cannot prove what was unseen.

## Plan before looking

Copy these lines under **Goal** in a new session log. Commit a prospective plan before the testing session sees outcomes. Reference that commit in the next log. An earlier plan with hindsight is exploratory. A later amendment gets its own log, rationale and new held-out test. Never edit the old plan.

```text
Question ID, exact proposition, population/domain and time window
Base revision, role, model family/version and prior exposure
Rival explanations, strongest ordinary alternative, overlap or missing cases
Shared assumptions and the one disputed bridge
Observable or theorem, predicted direction under each rival and why
Source/sample lineage, inclusion and exclusion rules, missing data
Controls, search terms, stopping rule, outcome that would change each view
Null or ambiguous result, sensitivity checks, independent replication plan
What this test cannot answer, next reviewer and permitted inputs
```

Use the ledger tools for numerical estimates, checks and dated forecasts. Keep individual probabilities out of plans and logs. Do not invent a likelihood to fill an empty cell.

## Match the question to a test

| Kind of question | A useful test | Limit on the conclusion |
|---|---|---|
| Empirical | Specify observations, controls, exposure, effect size worth detecting, analysis, error tolerance and independent replication in advance. Track every search and exclusion, including null studies. | A null with low sensitivity may leave both rivals viable. |
| Deductive | Read the elaborated theorem first. Match each quantifier, premise, negation, frame condition and goal to the linked statements. Try a countermodel to each converse and to the conclusion after dropping each premise. | Validity is conditional. Include a model of the premises or explain why contradiction is the intended result. |
| Conceptual or metaphysical | Translate rival views into shared terms. Try a case separating them. Vary definitions and check for consistency, circularity and hidden assumptions. | If every accessible observation fits both, report the equivalence under those assumptions and specify what new premise or instrument could break it. |
| Evaluative | Identify whose welfare, which time horizon and what goods, rights or duties matter. Compare actions under competing value premises and uncertain factual scenarios. | Report robust choices and value-dependent reversals. No frequency of belief can supply a missing moral premise. |

For each proposed partition, exhibit how every case is covered and why no case can satisfy two members. Test a mixed explanation and a residual case. An “other” option can address incompleteness, but it cannot remove overlap. For a conditional comparison keep the same condition throughout. A chain rule requires the joint claim to be the exact conjunction.

## Weigh the evidence once

Trace each claim back to the original observation, shared dataset, argument premise or calculation input. Group dependent publications and reanalyses together. Draw a line from each hypothesis to what it predicts, through any auxiliary assumptions, to the observed result. An observation equally expected under both accounts gives no preference. Record the direction under each account before summarising.

Where defensible, compare the likelihood of the **same data** under explicit models with the same selection rule. Use conditional likelihoods for dependent observations. Show the conclusion across plausible nuisance parameters, selection assumptions and prior ranges. Remove each source family in turn and repeat. If the preference reverses, name the controlling assumption. If the likelihoods cannot be defended, report qualitative discriminators. Never multiply a paper, a review quoting it and an AI restatement as independent discoveries.

Check recruitment, missing observations, preregistration, measurement error, incentives, failed replications and multiple comparisons. Apply all three [symmetry tests](evidence.md). State what would disconfirm the favoured account with the same precision as what would support it.

## Worked example — awareness during resuscitation

This example is **retrospective**. [The AWARE abstract](../claims/anomalies/r-aware1-awareness.md) describes reported experiences and recall. Whether those participants had a functioning hidden target in view remains open. The counts of arrests, interviewees and eligible target exposures answer different questions.

| Observation | Ordinary perception, reconstruction or chance | Perception without ordinary sensory access |
|---|---|---|
| A participant recalls events around resuscitation | Compatible through hearing, inference or timing | Also compatible. Recall alone does not distinguish the accounts. |
| A prespecified series identifies random concealed targets above chance at independent sites | Test leakage, scoring flexibility, target predictability and timing first. | Supports the specified effect to the extent these routes were excluded. |
| No target was available or exposure is unknown | No interpretable target test | Same result. Exclude from the tested denominator and report the missing data. |
| No excess hits with adequate exposure and sensitivity | Consistent with the baseline | Bounds the rate detectable under those conditions. A rarer effect remains possible. |

A subsequent study review must extract the number of active displays, timing, eligible attempts, interview attrition, exact scoring rule, chance mechanism, blinding and site dependence. With one independent forced choice among equally likely targets per exposure, the chance of at least one hit in *n* trials with *k* choices is `1 − (1 − 1/k)^n`. This formula does not apply to arbitrary free descriptions. A single hit might satisfy [the posted forecast](../forecasts/fc-hidden-target-hit-2035.md) while falling far short of the [research question](../questions/q-anomalies-nde.md). Even a reproducible effect in resuscitation would leave survival after irreversible death a separate question.

## How to tell if the method helps

Before collecting more judgments, register a matched comparison on cases with independently recoverable answers. Include correct controls, planted errors, plausible alternatives and cases that warrant abstention. Keep the answers and scoring rubric with a separate custodian until both outputs are committed. Use unpublished or future outcomes when public benchmark answers may have entered training. Separate tuning and test cases by underlying dataset or event.

Compare one careful session with the multi-session procedure on the same packet, comparable total effort and the same available tools. Randomise order, blind the adjudicator to the workflow, and record model, cost, exclusions and deviations. Count true and false alarms separately, report coverage and errors among answered cases, and score prospective probabilities on the same resolved events. Report paired differences and uncertainty by independent case group. Do not discard hard cases, failed runs or ties. Choose the sample size, improvement threshold and stopping rule before seeing results. A tiny pilot tests feasibility.

If a step adds cost without improving held-out performance, simplify it or limit it to the domains where it helped. Reassess after a model change. Performance here can justify trust in a specific task such as source extraction. Transfer to metaphysical truth remains [a separate hypothesis](../claims/access/h-calibration-transfers.md).

## Close or reopen

Report the narrowest finding, its exact dependencies, strongest surviving objection, sensitivity, what remains unknown and the cheapest discriminating next step. Preserve minority arguments with their evidence. If a new session would only repeat the same data and assumptions, pause and name the trigger for reopening. For examples of real failures see [the first cross-tool audit](audit-20261217.md).
