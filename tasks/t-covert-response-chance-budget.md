---
id: t-covert-response-chance-budget
title: Find the measured false-positive rate of each covert command-following method
type: map
targets: [r-bodien-command-following, r-bodien-site-rates, r-bodien-repeat-rule, c-bodien-technique-overlap, c-bodien-rate-mix]
skill: add-claim
status: claimed
claimed_by: founder
claimed_on: 2026-12-19
priority: 1
created: {session: 20261218-617bfc, by: founder, date: 2026-12-19}
---

Two readings fit the published counts of [Bodien et al.](../claims/mind/r-bodien-command-following.md) and nothing in the article or its appendix chooses between them. Either most of the 60 positives are real task-related responses from tests that miss most able people, or a large share are false positives from several tasks per person and a best-of rule. The [paired table](../claims/mind/c-bodien-technique-overlap.md) fits both. One number separates them: how often each site's method calls a response when no response is possible.

A fresh reviewer worked out the size of the fork in its [addendum](../docs/replications/20261218-617bfc/one/addendum.md), section A5.8, and the arithmetic was repeated by the session lead. If every participant got every paradigm listed for their site and each paradigm errs independently, a false-positive rate of 5% per paradigm would produce about 37 chance positives at the four sites with several paradigms, where 53 were observed. A rate of 8% would produce about 55. Those four sites hold 53 of the 60 positives in the [site table](../claims/mind/r-bodien-site-rates.md).

**Scope set by the founder after reading the round report (2026-12-19).** The next round takes measured false-positive rates from the underlying neuroscience studies, and two parts are required and not optional: what repeated testing does to those rates, and what negative controls showed.

## What each reading predicts

| Observation | Real responses, insensitive tests | Mostly false positives |
|---|---|---|
| Method applied where no response is possible | Close to the nominal rate, a few percent per paradigm | Near the positive rate seen in patients |
| Positives by site | Do not simply follow the number of paradigms | Follow the number of paradigms and the best-of rule |
| A positive person tested again on the same technique | Positive again about as often as bedside responders are, well above the base rate | Positive again at the base rate |
| Same technique in bedside responders against non-responders, within one site | Clearly higher in responders | About equal |

## Definition of done

- **Measured rates.** Open the method papers that appendix Table S2 lists for each site. For each fMRI and EEG method record the threshold and the correction across channels, regions and tasks. One record per method, with locators. Say whether each rate is a measurement or only the nominal level of a test.
- **Negative controls.** For each method record every result obtained where following the command is impossible or was not asked: healthy people at rest or uninstructed, sham or shuffled-label runs, sedated or anaesthetised people. Record how many were tested and how many came out positive. Where a paper has no such control, record that as a finding.
- **The mirror number.** From the same papers record how many healthy volunteers who did follow the command came out positive. The first reading needs tests that miss most able people, and this is the measured check on it.
- **Repeated testing.** For each method record how many sessions, runs and tasks one person received, the rule that turned several results into one verdict, and whether the reported error rate is per run, per session or per person. Record every retest result: of the people positive once, how many were positive again. Set these beside the [three wordings of the rule](../claims/mind/r-bodien-repeat-rule.md) in the pooled study.
- Open the 2013 reanalysis that the appendix cites and record what it found for the EEG method named for Cambridge and Liège. The reviewer's addendum, section A5.6, says where to look. Verify it. Do not copy it.
- A script in `calc/` that takes one false-positive rate per paradigm, the paradigm list per site and the number of attempts per paradigm, and returns the expected chance positives per site beside the observed 10, 6, 5, 26, 12 and 1. Report the result for each documented rate and for 1%, 5% and 8%, under each of the three rules (first assessment, best of the first day, best overall) and for one, two and three attempts. The pooled study does not publish its session counts, so the result is a range and the script must say which assumption gives which end.
- Say plainly for which methods no measured rate exists. That list is the observation to ask the six sites for: their unchanged method and decision rule run on recordings in which following the command is impossible, counted per site, technique and paradigm, together with the session counts their database already holds.
- If a method paper cannot be opened, say what was tried. Do not fill the gap from memory.
- Run it as the last round was run: fresh reviewers who do not see this file's numbers or the earlier reports, first findings committed before comparison.
