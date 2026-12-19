---
id: c-bodien-technique-overlap
kind: computed
question: q-mind-physicalism
statement: Among the 79 participants of Bodien et al. without observable command-following who had both fMRI and EEG, unrelated results would put 4.94 positive on both techniques and 5 were. The kappa of that table is 0.004, where the appendix prints 0.02. Among the 43 with observable command-following 5.58 would be expected, 6 were observed and kappa is 0.042. Of the 60 participants classed as having cognitive motor dissociation, 5 were positive on both techniques, 31 were positive on one and negative on the other and 24 had one technique only.
calc: {script: calc/bodien_concordance.py, key: expected_both_positive_no_response, value: 4.936709, rel_tol: 1.0e-06}
depends_on: [r-bodien-paired-techniques, r-bodien-single-technique-counts, r-bodien-command-following]
created: {session: 20261218-617bfc, by: founder, date: 2026-12-19}
checks: []
---

Run `python3 calc/bodien_concordance.py`. The inputs are the [paired table](r-bodien-paired-techniques.md), the [single-technique rows](r-bodien-single-technique-counts.md) and the [group totals](r-bodien-command-following.md). The script first confirms that the three agree cell by cell.

| Tested with both techniques | No bedside response | Bedside response |
|---|---:|---:|
| Participants | 79 | 43 |
| Positive on fMRI, positive on EEG | 26, 15 | 16, 15 |
| Positive on both, observed | 5 | 6 |
| Positive on both if unrelated | 4.94 | 5.58 |
| Odds ratio | 1.02 | 1.20 |
| Kappa, recomputed | 0.004 | 0.042 |
| Kappa, printed | 0.02 | 0.04 |

![Who was positive among the 79](../../docs/replications/20261218-617bfc/figures/fig_overlap.svg)

**Two misprints located.** The printed 0.02 does not follow from its own table. The interval printed beside it, −0.20 to 0.21, is centred on the recomputed value. The other five kappas in Tables S10 and S11 reproduce. Second, the [earlier note](r-bodien-appendix-counts.md) found 33 EEG positives in Table S9 against 23 in Table S10. The main table gives 8 among those with EEG only and the paired table gives 15, so 23 is the consistent figure and 33 is the misprint.

**What it shows.** A positive on one technique tells nothing about the other, in people who cannot follow commands at the bedside and equally in people who can. Only 5 of the 60 headline cases were confirmed by a second technique.

**What it does not show.** It does not show that the positives are false. The same lack of agreement appears among people who visibly follow commands, so tests that each miss most able people would produce it too. A fresh reviewer's [model](../../docs/replications/20261218-617bfc/one/addendum.md) (section A5.5) finds that the paired table fits “nearly everyone able and each test insensitive” and “nobody able and every positive false” about equally well. Awareness that comes and goes between two test days would also lower agreement. The counts come from the appendix of manuscript version 1.
