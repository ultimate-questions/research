---
id: t-covert-response-chance-budget
title: Find the measured false-positive rate of each covert command-following method
type: map
targets: [r-bodien-command-following, r-bodien-site-rates, r-bodien-repeat-rule, c-bodien-technique-overlap, c-bodien-rate-mix]
skill: add-claim
status: open
priority: 1
created: {session: 20261218-617bfc, by: founder, date: 2026-12-19}
---

Two readings fit the published counts of [Bodien et al.](../claims/mind/r-bodien-command-following.md) and nothing in the article or its appendix chooses between them. Either most of the 60 positives are real task-related responses from tests that miss most able people, or a large share are false positives from several tasks per person and a best-of rule. The [paired table](../claims/mind/c-bodien-technique-overlap.md) fits both. One number separates them: how often each site's method calls a response when no response is possible.

A fresh reviewer worked out the size of the fork in its [addendum](../docs/replications/20261218-617bfc/one/addendum.md), section A5.8, and the arithmetic was repeated by the session lead. If every participant got every paradigm listed for their site and each paradigm errs independently, a false-positive rate of 5% per paradigm would produce about 37 chance positives at the four sites with several paradigms, where 53 were observed. A rate of 8% would produce about 55. Those four sites hold 53 of the 60 positives in the [site table](../claims/mind/r-bodien-site-rates.md).

## What each reading predicts

| Observation | Real responses, insensitive tests | Mostly false positives |
|---|---|---|
| Method applied where no response is possible | Close to the nominal rate, a few percent per paradigm | Near the positive rate seen in patients |
| Positives by site | Do not simply follow the number of paradigms | Follow the number of paradigms and the best-of rule |
| A positive person tested again on the same technique | Positive again about as often as bedside responders are, well above the base rate | Positive again at the base rate |
| Same technique in bedside responders against non-responders, within one site | Clearly higher in responders | About equal |

## Definition of done

- Open the method papers that appendix Table S2 lists for each site. For each fMRI and EEG method record the threshold, the correction across channels, regions and tasks, and every result in healthy people at rest, in sham or shuffled-label runs or in sedated patients. One record per method, with locators.
- Open the 2013 reanalysis that the appendix cites and record what it found for the EEG method named for Cambridge and Liège. The reviewer's addendum, section A5.6, says where to look. Verify it. Do not copy it.
- A script in `calc/` that takes one false-positive rate per paradigm and the paradigm list per site and returns the expected chance positives per site beside the observed 10, 6, 5, 26, 12 and 1. Report the result for each documented rate and for 1%, 5% and 8%.
- Say plainly for which methods no measured rate exists. That list is the observation to ask the six sites for: their unchanged method and decision rule run on recordings in which following the command is impossible, counted per site, technique and paradigm, together with the session counts their database already holds.
- If a method paper cannot be opened, say what was tried. Do not fill the gap from memory.
