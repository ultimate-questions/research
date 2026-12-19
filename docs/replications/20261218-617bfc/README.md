# Where could the earlier work be wrong?

Second replication round · 19 December 2026 · [Session log](../../../log/20261218-617bfc.md) · [Previous round](../20261217-ea1f98/README.md)

Three fresh reviewers each got one [brief](briefs/) that named primary sources and a question. They saw no earlier result, script or report. Their first findings were committed before anyone compared them with the ledger. No probabilities were assigned.

**Short answer.** No earlier number failed. Every count and calculation reproduced from the sources. What changed is how much those numbers can carry.

| Question | Earlier numbers | What is new | Disagreement kept |
|---|---|---|---|
| [What does the brain-injury study show?](#what-does-the-brain-injury-study-show) | All reproduce | The two brain tests agree no better than chance. The headline one in four blends unlike sites. Two appendix misprints are located. | Whether “prospective cohort study” is a fair label |
| [Do the equations and the theorem hold?](#do-the-equations-and-the-theorem-hold) | All reproduce, the known exponent error included | Two sentences in the sources are wrong as written. The unlimited past needs exact tuning. | None |
| [How many responses does the hidden-image test need?](#how-many-responses-does-the-hidden-image-test-need) | All reproduce | The planned sample sizes sit on a saw-tooth. A bare pass is weak evidence. | 109 or 135 per site against 147 |

## What does the brain-injury study show?

[Brief](briefs/one.md) · [Frozen report](one/report.md) · [Frozen addendum](one/addendum.md) · [Earlier record](../../../claims/mind/r-bodien-command-following.md) · [Earlier appendix note](../../../claims/mind/r-bodien-appendix-counts.md)

**Reproduced.** The reviewer rebuilt the participant flow and every count in the three main tables: a response on fMRI or EEG in 60 of 241 people with no bedside response to commands and in 43 of 112 with one. Without being told, it also found both appendix discrepancies that the previous round had flagged.

**Resolved.** The previous round could not say whether 33 or 23 EEG positives was right. The main table gives 8 and the paired table gives 15, so 23 is right and 33 is a misprint.

**New: the two tests do not point at the same people.**

![Who was positive among the 79 people given both tests](figures/fig_overlap.svg)

Of the 60 headline cases, 5 were positive on both techniques, 31 were positive on one and negative on the other and 24 had one test only. [The agreement statistic of this table is 0.004](../../../claims/mind/c-bodien-technique-overlap.md). The appendix prints 0.02. The same lack of agreement appears in people who visibly follow commands, so it does not by itself show that the positives are false. The tables are small and a moderate link in either direction is not excluded.

**New: one in four is a blend.**

| People with no bedside response | Positive | Rate |
|---|---:|---:|
| Two sites with consecutive enrolment and one EEG task | 7 of 82 | 8.5% |
| The other four sites | 53 of 159 | 33.3% |
| All six | 60 of 241 | 24.9% |

The article contrasts one in four with one in three among people who do respond at the bedside. The two low-rate sites ran EEG only and supplied a third of the first group and a tenth of the second. [Inside the other four sites the difference lies between −1.7 and 9.2 points](../../../claims/mind/c-bodien-rate-mix.md) and not 13.5.

**New: the rule for repeated tests is stated three ways.** [First assessment, best of the first day or best overall](../../../claims/mind/r-bodien-repeat-rule.md). A best-of rule raises false positives with every extra attempt.

**From the reviewer's reports only.** The article and its appendix give no statistical threshold, no error rate and no result from negative controls. The addendum lists 19 numbers that do not reconcile and ten inconsistencies of wording. It reports that the EEG method cited for two sites is one that a later reanalysis, cited by the authors, found invalid for patient data. The lead did not open that reanalysis.

**What this establishes about consciousness and death.** There is modest support for one statement: some people who cannot respond at the bedside produce task-related brain responses. That support depends on error rates the article does not document. The study gives no count of how many such people are aware and no way to classify one person. It has no data on outcome, on withdrawal of treatment or on death. It has no bearing either way on consciousness at or after death. The ledger already cited it only as context for the point that behaviour and brain tests can diverge, so no hypothesis had to change.

**Disagreement kept.** The reviewer judges the abstract's “prospective cohort study” too strong for a pooled database with no follow-up in which 245 of 353 were convenience enrolments. The appendix says each site enrolled prospectively. The earlier record says “prospective convenience sample” and was left as it is.

**The reviewer corrected itself.** After reading the appendix it listed six statements of its own first report as wrong, among them that the appendix could not be obtained and that the paired data “rule out” one reading where “count against” was justified. Both files are kept as written.

## Do the equations and the theorem hold?

[Brief](briefs/two.md) · [Frozen report](two/report.md) · [Earlier formulas](../../../claims/cosmos/r-ellis-curvature-formulas.md) · [Theorem record](../../../claims/cosmos/r-garcia-saenz-floor.md)

**Reproduced.** The reviewer derived the 23 numbered equations of the Ellis and Maartens paper from the field equations. Sixteen match. Five are definitions or assumptions. One is an observed number. One fails: Eq. (12) prints $2e^{-N_e}$ where the paper's own solution gives $1/(2\sinh^2 N_e)\approx 2e^{-2N_e}$. That is the [same exponent error](../../../claims/cosmos/c-ellis-curvature-decay.md) the previous round found. It is in the TeX of versions 2 to 4 and nothing later in the paper uses it. Theorem 3 of the second paper survives as a statement about one path.

**New: two sentences in the sources are wrong as written.**

| Source sentence | What the mathematics gives |
|---|---|
| [“the weak energy condition is violated in the past”](../../../claims/cosmos/r-ellis-energy-condition.md), Ellis and Maartens, p. 3 | The paper's own matter satisfies the weak and null conditions at all times. The strong condition is the one that fails. The reference that the sentence cites argues from ρ + 3p, which is the strong condition. |
| [“any model of the early universe that respects the NEC must, within general relativity, be either singular or geodesically incomplete”](../../../claims/cosmos/r-garcia-saenz-nec-claim.md), Garcia-Saenz, Hua and Zhao, version 2, Discussion | False for closed space. The Ellis and Maartens example respects the condition, has no singularity and its paths have unlimited past length. [A short calculation](../../../claims/cosmos/c-ellis-nec-hdot.md) shows both signs. The sentence is new in version 2, whose arXiv comment says only “references added”. |

Neither sentence touches a theorem. Both matter when someone argues from an energy condition to a beginning.

**New: the unlimited past needs exact tuning.** The static past of the exact example is one knife-edge solution. With slightly more radiation the history starts from zero size a finite time ago and the theorem then applies to it. With slightly less, the expanding branch is a bounce after a contraction from unlimited size.

![Time before the scale factor doubles, against the excess of radiation](figures/fig_detuning.svg)

[Each 100-fold finer tuning buys 3.26 time units](../../../claims/cosmos/c-ellis-detuning-lifetime.md), in units of the static radius. This is classical and homogeneous only.

**Where the theorem stops.** The reviewer separated four statements: one path is incomplete, a region is incomplete, no extension exists, all of physical reality began. Theorem 3 proves the first. Each later one needs a further premise, listed in section 3.8 of the [report](two/report.md). Flat and open de Sitter space, the Milne universe and one chart of a black hole satisfy the theorem and still extend. The ledger's [Lean argument](../../../arguments/arg-affine-bound.md) claims only the first statement, so nothing there had to change.

## How many responses does the hidden-image test need?

[Brief](briefs/three.md) · [Frozen report](three/report.md) · [Earlier single-site design](../../../claims/anomalies/c-target-design.md) · [Earlier two-site design](../../../claims/anomalies/c-target-joint-design.md)

**Reproduced.** Working only from the protocol, the reviewer arrived at 109 responses and 17 hits for one site and 135 and 20 for both sites together. Every earlier number matched to the printed digits.

**New: the first sample that works is followed by samples that fail.**

![Exact power against sample size](three/fig_sawtooth.svg)

| Goal | First sample that works | Later samples that fail | Works for every sample from |
|---|---:|---|---:|
| One site, power 0.90 | 109 | 111 to 114, 120 | 121 |
| Both sites pass, joint power 0.90 | 135 | 136 to 140, 144 to 146 | [147](../../../claims/anomalies/c-target-stable-design.md) |

A study that plans 135 eligible responses and ends with 138 has less power than it planned for. Eligible events are rare, so the realized number will not be exact.

**New: a bare pass says little about the proposed effect.** At the lowest passing count the observed hit rate is about 0.15. [That count is only 1.4 to 2.6 times as probable](../../../claims/anomalies/c-target-cutoff-evidence.md) under one in five as under chance. One leaked target in nine trials produces one in five with no effect at all.

**Disagreement kept.** The earlier report presents 109 or 135 per site. The new reviewer recommends 147 per site with at least 22 hits at each. Both are correct for their stated goal at exactly the planned sample. The ledger now holds both and the choice belongs to whoever writes the protocol.

**From the reviewer's report only.** Checking after every response and stopping at the first pass raises the false-pass rate from 0.043 to 0.156. A rule of 10 hits in 75 at each site would call the result replicated one time in five when one site is at chance and the other at one in five.

## The next investigation

**Find the measured false-positive rate of each covert command-following method.** [Task](../../../tasks/t-covert-response-chance-budget.md).

Of the three topics this is the one where two live explanations fit the same published data and one measurable number separates them.

| If the methods call a response when none is possible… | then of the 53 positives at the four multi-task sites… |
|---|---|
| 1% of the time per task | about 8 are chance. Most are real. |
| 5% of the time per task | about 37 are chance. |
| 8% of the time per task | all 53 can be chance. |

The article gives no such rate. The first step needs no new data: open the method papers the appendix lists and record what each measured in healthy people at rest or in sham runs and how each handled repeated tests. The decisive step belongs to the six sites: run each unchanged method on recordings in which following the command is impossible, and release the session counts their database already holds. The reviewer reached the same choice [independently](one/addendum.md), section A7.3.

**Why not the other two.**

- *Cosmic origins.* The classical question is settled here: only exact tuning gives an unlimited past. Whether a quantum treatment lets the tuned state persist is a well-posed calculation, proposed in section 4 of the [physics report](two/report.md). No observation separates an unlimited static past from a long finite one, so its result would stay inside the theory.
- *Hidden-image test.* The reviewer's proposal is a concurrent control arm of people who could not have seen the target. It is the right addition to the protocol. Only running the study distinguishes anything, and the practical question of how many cardiac arrests yield 147 eligible responses waits on full texts the project [cannot yet open](../../../tasks/t-open-unreachable-sources.md).

## What failed, what was corrected and what nobody could open

Two more subagents with fresh contexts checked the twelve items this round added. They opened the sources themselves or wrote their own programs before running the scripts.

| New item | Kind of check | Result |
|---|---|---|
| [r-garcia-saenz-nec-claim](../../../claims/cosmos/r-garcia-saenz-nec-claim.md) | Source | **Failed** on the locator, which named the third sentence where the quote is the fourth. Repaired with a revision entry. Passed when rechecked. |
| [c-ellis-detuning-lifetime](../../../claims/cosmos/c-ellis-detuning-lifetime.md) | Recomputed | Passed. The statement was then reworded because it did not say which way the tuning runs. Passed again. |
| The other ten | Source or recomputed | Passed |

The failed check stays on the item. No number failed.

**What the checkers corrected in the lead's own writing.** All of these were in item bodies and are fixed there, with the first wording named.

- “For flat or open space the sentence is correct” was too broad. It holds for homogeneous and isotropic models whose scale factor changes.
- “A deficit of radiation gives a bounce” is true of one branch only. A history that starts at zero size recollapses.
- “A positive on one test tells nothing about the other” was too strong for tables this small. A moderate link in either direction is not excluded.
- “EEG ran higher in people given both tests” was read as selection. It is a site effect and reverses inside the four sites that ran both techniques.
- The lead inferred from blank cells that two sites used EEG alone and missed that another appendix table says so.
- The script behind the agreement statistic prints three of the six values the text says reproduce. The other three were computed by hand and by the checker.

**What the last check added.** The published text cites a Figure S6. The only appendix anyone here could open belongs to the earlier manuscript version and ends at Figure S5. So every appendix number in this round comes from an earlier edition than the printed one.

**Supported only by the report of the reviewer who found it.** The optional-stopping and replication-rule results for the hidden-image test. The list of 19 numeric discrepancies, the chance-count model and the two-explanation model for the brain-injury study. The reconstruction of the proof of Theorem 3, the list of further premises and the extendible examples.

**Could not be opened.** The network policy refused the publishers of all three papers, PubMed, Crossref and INSPIRE. So nobody checked the printed versions, and it is unknown whether the two wrong sentences and the two appendix misprints are in print or already corrected. Europe PMC shows no erratum for the brain-injury study. Nine of the twelve method papers the appendix lists were not opened, among them the reanalysis of the challenged EEG method.

**How far the checks reach.** Every check on a new item came from a fresh context inside the session that wrote it. `python3 tools/uq.py status --blind` shows the level this earns. No second person and no later session has looked at any of the twelve.

## How this round was run

One contributor ran Claude Code throughout. Each reviewer was a subagent with a fresh context. A scan of all three transcripts found no access to this repository. The lead had read every earlier result and compared only after each freeze.

| Step | Commit |
|---|---|
| Briefs recorded before any finding | `73133b4` |
| First reading of the brain-injury study frozen | `69bdf81` |
| Design calculation frozen | `638284a` |
| Physics review frozen | `8e6574e` |
| Appendix addendum frozen | `cea1337` |

Two departures from a clean blind run are worth knowing. The first reviewer did not find the appendix on its own. After its main report was frozen the lead gave it the address of the open-data mirror and nothing else. Its work was also interrupted once by a usage limit and resumed. These are separate readings by one model family and not independent minds. No second person and no other model family took part.

From the repository root, with Lean on the path for the last command:

```sh
python3 calc/bodien_concordance.py
python3 calc/target_stability.py
python3 calc/ellis_energy.py
python3 calc/ellis_detuning.py
python3 docs/replications/20261218-617bfc/figures/make_figures.py
python3 -m unittest discover -s tools/tests
python3 tools/uq.py validate --lean --session 20261218-617bfc
```
