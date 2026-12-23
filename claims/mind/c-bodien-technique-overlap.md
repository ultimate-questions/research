---
id: c-bodien-technique-overlap
kind: computed
question: q-mind-physicalism
statement: Among the 79 participants of Bodien et al. without observable command-following who had both fMRI and EEG, unrelated results would put 4.94 positive on both techniques and 5 were. The kappa of that table is 0.004, where the appendix prints 0.02. Among the 43 with observable command-following 5.58 would be expected, 6 were observed and kappa is 0.042. Of the 60 participants classed as having cognitive motor dissociation, 5 were positive on both techniques, 31 were positive on one and negative on the other and 24 had one technique only.
calc: {script: calc/bodien_concordance.py, key: expected_both_positive_no_response, value: 4.936709, rel_tol: 1.0e-06}
depends_on: [r-bodien-paired-techniques, r-bodien-single-technique-counts, r-bodien-command-following]
created: {session: 20261218-617bfc, by: founder, date: 2026-12-19}
checks:
  - type: recomputed
    result: pass
    of: s7984bbd78
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Second fresh checker typed the tables from the appendix itself and computed in exact fractions before running the script: expected both-positive 390/79 = 4.936709 against 5 observed, kappa 10/2459 = 0.004067; 240/43 = 5.581395 against 6, kappa 0.042204; of the 60, 5 on both, 31 contradicted, 24 with one technique. The other five kappas of Tables S10 and S11 reproduce and the printed interval for panel b fits 0.004 and not 0.02. Moving one participant between cells cannot give 0.02 without breaking the 36 of 79 in Table 2. Body points, since corrected: the script computes only three of the six kappas, and ''tells nothing'' was stronger than exact odds-ratio intervals of 0.24 to 3.8 and 0.27 to 5.2 allow.'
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

**Two misprints located.** The printed 0.02 does not follow from its own table. The interval printed beside it, −0.20 to 0.21, is centred on the recomputed value. The other five kappas in Tables S10 and S11 reproduce. The script prints the three of Table S11. The three of Table S10 (0.14, 0.09 and 0.15) were computed separately by the lead and by the second fresh checker and are not in the script. The checker also found that the three printed intervals of Table S11 follow from the standard large-sample formula at the recomputed values, and that no single participant moved between cells gives 0.02 without breaking the 36 of 79 printed in main Table 2. Second, the [earlier note](r-bodien-appendix-counts.md) found 33 EEG positives in Table S9 against 23 in Table S10. The main table gives 8 among those with EEG only and the paired table gives 15, so 23 is the consistent figure and 33 is the misprint.

**What it shows.** In these tables a positive on one technique is not detectably related to a positive on the other, in people who cannot follow commands at the bedside and equally in people who can. The tables are small. The exact 95% intervals for the odds ratios run from 0.24 to 3.8 and from 0.27 to 5.2, so a moderate link in either direction is not excluded. The first wording here, “tells nothing about the other”, was too strong and the second fresh check said so. Of the 60 headline cases 24 had no second technique. Of the 36 that had one, 5 were positive on both.

**What it does not show.** It does not show that the positives are false. The same lack of agreement appears among people who visibly follow commands, so tests that each miss most able people would produce it too. A fresh reviewer's [model](../../docs/replications/20261218-617bfc/one/addendum.md) (section A5.5) finds that the paired table fits “nearly everyone able and each test insensitive” and “nobody able and every positive false” about equally well. Awareness that comes and goes between two test days would also lower agreement. The counts come from the appendix of manuscript version 1.
