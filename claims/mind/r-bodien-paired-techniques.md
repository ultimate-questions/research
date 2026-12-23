---
id: r-bodien-paired-techniques
kind: record
question: q-mind-physicalism
statement: In the appendix of the PMC version 1 manuscript of Bodien et al., Table S10 gives fMRI responses in 37 of 140 participants without observable command-following and 26 of 75 with it, and EEG responses in 28 of 180 and 23 of 80. Table S11 gives, for those assessed with both techniques, 5 positive on both, 21 on fMRI only, 10 on EEG only and 43 on neither among 79 without observable command-following, and 6, 10, 9 and 18 among 43 with it. Its legend prints kappa coefficients of 0.02 and 0.04 for those two panels.
evidence:
- source: bodien2024
  locator: 'PMC7617195.1, EMS197475-supplement-supplement.pdf, p. 18 Table S10 panels b and c, p. 19 Table S11 panels b and c and the legend below them.'
  quote: Kappa coefficient (95% confidence interval) was 0.03 (-0.15, 0.20), 0.02 (-0.20, 0.21) and 0.04 (-0.26, 0.34) for tables a, b, and c, respectively.
created: {session: 20261218-617bfc, by: founder, date: 2026-12-19}
checks:
  - type: source-verified
    result: pass
    of: s0c66a0c8c
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Second fresh checker opened the appendix PDF of PMC version 1 (SHA-256 66f7d8bc…0190), read pp. 18 and 19 as text and as page images, and matched every cell of Tables S10 b,c and S11 b,c and the kappa legend exactly. The denominators 140, 75, 180 and 80 are row sums and are printed as column headings in Tables S8 and S9. Not checked: the appendix that belongs to manuscript version 2, which is not in the open mirror. The version 2 text cites a Figure S6 that this file does not contain, so the two appendix editions differ. Publisher site, PubMed and Crossref refused by the network policy. Europe PMC shows no erratum.'
---

[Open appendix](https://pmc-oa-opendata.s3.amazonaws.com/PMC7617195.1/EMS197475-supplement-supplement.pdf), SHA-256 `66f7d8bcbfbfde805ac4842a277cb605cf17a10f3b5269bbf4107b8c5e340190`. In Table S11 the rows are the fMRI result and the columns the EEG result. Each panel counts only participants with at least one fMRI and one EEG assessment. A positive means that a response to a command was detected on that technique. The denominators 140, 75, 180 and 80 are the row sums of Table S10. Tables S8 and S9 print them as column headings.

This is the cross-tabulation that the [earlier note on the appendix](r-bodien-appendix-counts.md) asked for. It belongs to the same cohort as the [main record](r-bodien-command-following.md). What the counts imply is worked out in [the overlap calculation](c-bodien-technique-overlap.md).

**Limits.** The appendix belongs to manuscript version 1. The appendix that version 2 names is not in the open mirror and the publisher's copy was not reachable, so these tables may differ in print. The two editions are known to differ: the version 2 text cites Figures S4, S5 and S6 and this file ends at Figure S5. Both texts cite Tables S1 to S11 under the same numbers. Table S9 of this file prints 33 EEG responses among the 80 with observable command-following where these tables give 23. The [earlier note](r-bodien-appendix-counts.md) records that and the [overlap calculation](c-bodien-technique-overlap.md) resolves it. The appendix gives no statistical threshold, no correction rule across tasks and no data from negative controls. Table S1 gives only a descriptive criterion for a task response, “Continuous responses for multiple 15-30 second periods”, and Table S2 points to method papers. It does not break these results down by site or by the four bedside categories.
