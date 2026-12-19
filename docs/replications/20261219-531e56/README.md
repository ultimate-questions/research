# How often do the tests call a response when none is possible?

Third replication round · 19 December 2026 · [Session log](../../../log/20261219-531e56.md) · [Previous round](../20261218-617bfc/README.md) · [Task](../../../tasks/t-covert-response-chance-budget.md)

The founder asked for measured false-positive rates from the studies behind the pooled brain-injury study of Bodien et al., with repeated testing and negative controls. Two fresh reviewers, one for EEG and one for fMRI, each got a [brief](briefs/) that named the appendix and its method papers. They saw no earlier result. Their reports were committed before any comparison and the lead froze its own calculation before either reported. No probabilities were assigned.

**Short answer.** Nobody has measured the false-positive rate of any site's method on data where a response was impossible. The few rates measured for the same families of tests, on random data or task-free scans, sit at or above the rate at which chance alone could produce every positive. The chance reading of the pooled study gained support but was not shown. The real-response reading also survives: the one published not-following control came out clean and EEG positives predicted recovery in one acute cohort.

![How many of the 53 positives chance can explain](figures/fig_budget.svg)

The [chance calculation](../../../claims/mind/c-covert-chance-budget.md) covers the four sites that list several paradigms, which hold 53 of the 60 positives. Whether chance explains a few of them or all of them turns on two numbers the pooled study did not publish: the error rate of one test and how many tests each person had. The grey band is the only measured rate found for one of these families of tests, on random data. It is not a measurement of any site's pipeline.

## What was measured

| Kind of evidence | Result | Ledger item |
|---|---|---|
| A site's own pipeline run on patient data with no command | **Not found** for any of the six sites by either reviewer. A 2026 review says such checks “have not been directly tested” | [r-young-untested-checks](../../../claims/mind/r-young-untested-checks.md) |
| People told not to follow | 0 of 6 healthy people positive when told to mind-wander. The same six: 5 positive when following | [r-cruse2012-nofollow-control](../../../claims/mind/r-cruse2012-nofollow-control.md) |
| Random data, binomial test on a cross-validated accuracy | 8 to 10% positive at a nominal 5% with leave-one-out, 0 to 1% with 2-fold. A permutation test stays at 4 to 5% | [r-noirhomme-binomial-null](../../../claims/mind/r-noirhomme-binomial-null.md) |
| Task-free fMRI with a dummy design | No noise model near the nominal 5%. Whole brain, Cambridge patients' resting scans: about 21% with FSL and 38% with SPM (the reviewer's readings from a figure, not verified) | [r-olszowy-null-rates](../../../claims/mind/r-olszowy-null-rates.md) |
| Reanalysis of a published patient cohort | Cruse 2011: 3 of 16 positive, then 1 with a permutation test that respects the blocks and 0 after correction. Lulé 2013: 3 of 16, then 1 | [r-goldfine-reanalysis](../../../claims/mind/r-goldfine-reanalysis.md), [r-noirhomme-binomial-null](../../../claims/mind/r-noirhomme-binomial-null.md) |
| Retest of the same patients | fMRI: five patients with two or more visits, none positive twice. EEG: three of six positive at every visit, all three able to follow commands at the bedside | [r-jain-repeat-visits](../../../claims/mind/r-jain-repeat-visits.md) |
| Outcome at one year | GOS-E 4 or higher in 7 of 16 EEG-positive and 12 of 84 EEG-negative acute patients (odds ratio 4.6, 1.2 to 17.1). Abstract only | [r-claassen-outcome](../../../claims/mind/r-claassen-outcome.md) |

The lead opened every source in this table and checked each quote in the ledger against it, except the two figure readings marked as not verified.

**The mirror number.** Healthy volunteers who did follow the command were positive in roughly 70 to 100% of tests in the papers the reviewers opened. That is sensitivity in healthy people. It says nothing about false positives.

![A negative control has to be large to say anything](figures/fig_control.svg)

The one published not-following control leaves a rate per person anywhere below 39% ([size calculation](../../../claims/mind/c-null-control-size.md)). To tell a nominal 5% from the 7.6% at which chance explains all 53 positives takes about 750 independent null recordings.

## What repeated testing does

The pooled study counts a person as positive when at least one paradigm is positive and states the rule for repeats [three ways](../../../claims/mind/r-bodien-repeat-rule.md). Each extra attempt lowers the error rate per test at which chance accounts for everything:

| Tests per person | 1 attempt | Best of 2 | Best of 3 |
|---|---:|---:|---:|
| Every listed paradigm | 7.6% | 3.9% | 2.6% |
| One test | 33% | 18% | 13% |

Neither reviewer found the number of sessions per person in any source. The pooled database holds it.

## Where the reviewers and the ledger differ

- **The EEG gap between bedside followers and non-followers.** The EEG reviewer calls 23 of 80 against 28 of 180 (p = 0.018) real evidence of signal. The ledger's [rate-mix calculation](../../../claims/mind/c-bodien-rate-mix.md) shows the gap is mostly site mix: Columbia and Paris ran EEG alone, found few positives and supplied most of the non-followers tested by EEG alone. Inside the other four sites the gap lies between −4.0 and 11.9 points. Both readings stay open.
- **The fMRI reductio.** If the fMRI rule rarely errs, the rate among followers (26 of 75) is its sensitivity, and then 37 of 140 among non-followers means about three quarters of them follow covertly. The fMRI reviewer finds that implausible and reads it as a sign of chance positives. The step assumes equal sensitivity in both groups. It is kept as the reviewer's argument and has no ledger item.
- **Different models, one conclusion.** The reviewers modelled each technique alone. The lead modelled both together at the four sites. All three find that a nominal 5% per test explains between a third and three quarters of the positives, and that a rate near 8% or a second attempt explains all of them where sites list many paradigms.

**Found again without being told.** Two reference numbers in appendix Table S2 point at the wrong papers. The 33 EEG positives in Table S9 is a misprint for 23. Weill Cornell's counts in Figure S1 add up to 50 where the tables give 49. All three were flagged in the last round. **New and unresolved:** the EEG reviewer reads Figure S1 as listing 35 participants from Cruse 2011, whose abstract reports 16 patients and 12 healthy controls. The lead did not check this.

## What this changes

No hypothesis changed. The ledger cites the pooled study only as context, for the point that behaviour and brain tests can diverge.

Inside the study, the reading that most positives are chance moved from an untested possibility to one that fits every measured rate found. The reading that many are real responses survives on three things: the clean not-following control, the outcome association and, weakly, the follower gap. What stays unknown is the one number that separates them, the rate of each site's own pipeline on patient recordings in which no response was possible, together with the number of tests each person had.

## The next investigation

Both reviewers named the same observation without seeing each other: **run each site's unchanged pipeline on command-free recordings of the same patients with sham command timing, and count positives per test and per person under the site's own rule for repeats.** According to the EEG reviewer, the Massachusetts General protocol interleaved rest blocks with the tasks, so the recordings exist for at least one site. Only the sites can run it.

What the ledger can still do on its own is narrower. Open the eight method papers no one could read and search the literature after 2019 for any sham-timing run on patient data. The [task](../../../tasks/t-covert-response-chance-budget.md) says how and when to stop.

## Checks, failures and what nobody could open

Two subagents with fresh contexts checked the ten items this round added. They opened every source themselves and the first wrote its own programs before running the scripts.

| New item | Kind of check | Result |
|---|---|---|
| [r-noirhomme-binomial-null](../../../claims/mind/r-noirhomme-binomial-null.md) | Source | **Failed** on the locator of the abstract quote, which named the fifth and sixth sentences where it is the eighth. Repaired with a revision entry. A second fresh checker passed it. |
| [r-bodien-site-paradigms](../../../claims/mind/r-bodien-site-paradigms.md) | Source | Passed, with a note that three single entries carry no bullet mark. The words “as bullet entries” were taken out of the statement with a revision entry. The second checker passed the new wording. |
| The other eight | Source or recomputed | Passed |

**What the checker corrected in the lead's writing.** All in item bodies and fixed there.

- “The most exposure the published tables allow” was slightly too strong. If “Hand (act,img)” at Weill Cornell is two paradigms, the break-even with one attempt is 7.4% and not 7.6%.
- The healthy controls of Cruse 2012 were called still. In the run in which they followed, they really squeezed their hands, so their positives measure attempted movement.
- In the 2026 review “they have not been directly tested” refers to the outcomes of the proposed checks. The record's paraphrase was left as it is.

**How far the checks reach.** Every check came from a fresh context inside the session that wrote the items. `python3 tools/uq.py status --blind` shows the level this earns. No second person and no later session has looked at them.

**Could not be opened.** Eight of the twelve method papers the appendix lists were readable only as abstracts: Bardin 2011, Edlow 2017, Monti 2010, Curley 2018, Claassen 2019, Cruse 2011, Lulé 2013 and Lesenfants 2018. The Europe PMC full-text service returned server errors, the PMC and Europe PMC web pages demanded a bot check and the publishers' sites were refused or did the same. The original authors' reply to the Goldfine reanalysis was not opened.

## How this round was run

One contributor ran Claude Code throughout. Each reviewer was a subagent with a fresh context. A scan of both transcripts (159 and 155 tool calls) found no access to this repository or to any other folder. The lead had read every earlier result and compared only after each freeze. It then fetched its own copies of the central sources, which matched the reviewers' files byte for byte, and checked every quote in the ledger against them.

| Step | Commit |
|---|---|
| Briefs recorded before any finding | `a77aebd` |
| Lead's chance calculation frozen | `00105c2` |
| fMRI report frozen | `6c13c13` |
| EEG report frozen | `25a80fa` |
| Records and the size calculation | `6936b21` |

Both reviewers were stopped by a usage limit partway and resumed about ten hours later from where they were. Three text extractions of the pooled study's appendix that the EEG reviewer made are not committed. The appendix itself is linked from the ledger. These are two readings by one model family and not independent minds. No second person and no other model family took part.

From the repository root, with Lean on the path for the last command:

```sh
python3 calc/covert_chance_budget.py
python3 calc/null_control_size.py
python3 docs/replications/20261219-531e56/figures/make_figures.py
python3 -m unittest discover -s tools/tests
python3 tools/uq.py validate --lean --session 20261219-531e56
```
