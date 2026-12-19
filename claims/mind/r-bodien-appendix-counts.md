---
id: r-bodien-appendix-counts
kind: record
question: q-mind-physicalism
statement: For participants with observable command-following, the Bodien et al. PMC version 1 appendix lists 33 EEG positives and 57 negatives among 80 in Table S9, compared with 23 positives and 57 negatives in S10c, and gives 43 positive on either test among 112 in S9 and S10a but 44 in S9 footnote a.
evidence:
- source: bodien2024
  locator: 'PMC7617195.1, EMS197475-supplement-supplement.pdf, p. 17 Table S9 All and Assessed with EEG columns and footnotes a and b, p. 18 Table S10 panels a and c, observable command-following YES rows.'
created: {session: 20261217-ea1f98, by: founder, date: 2026-12-18}
checks:
  - type: source-verified
    result: pass
    of: sc81799986
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    fresh_context: true
    note: Fresh reviewer matched the PMC7617195.1 manifest, PDF hash and pp. 17–18. S9 gives EEG 33 and 57 of 80, All 43 of 112 but footnote a says 44. Footnote b and S10a,c confirm the comparison with 43 overall and EEG 23 and 57. No correction found in Crossref or Europe PMC. Version 2 supplement unverified.
  - type: source-verified
    result: pass
    of: sc81799986
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    note: 'Opened EMS197475-supplement-supplement.pdf from the PMC7617195.1 open-data folder (SHA-256 66f7d8bc…0190). p. 17 Table S9: EEG column N=80 with 33 (41%) and 57 (71%), All 43 of 112, footnote a says 44 (38%). p. 18 Table S10: panel a 69 and 43, panel c 57 and 23. A fresh reviewer working without the ledger found the same two discrepancies. The appendix named by version 2 is not in the mirror.'
  - type: red-team
    result: pass
    of: sc81799986
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    note: Tested whether the discrepancy is real and which entry is wrong. Main Table 3 gives 8 positives among 37 with EEG only and Table S11c gives 15 among the 43 with both, so 23 of 80 is the consistent figure and the 33 in Table S9 is the misprint. The S9 column also sums to 90 and 112%. The record's caution about the EEG subgroup is now resolved in c-bodien-technique-overlap. The statement stands as a description of the version 1 appendix.
---

[Open appendix, pp. 17–18](https://pmc-oa-opendata.s3.amazonaws.com/PMC7617195.1/EMS197475-supplement-supplement.pdf#page=17), SHA-256 `66f7d8bcbfbfde805ac4842a277cb605cf17a10f3b5269bbf4107b8c5e340190`. Table S9 labels the EEG column N = 80. Footnote b explicitly makes that column about EEG alone, including people who took both tests. Its positive and negative entries exceed the column total. In S10c the corresponding entries sum to 80. For the combined outcome, a participant positive on both tests counts once. S10a reports 43 positive and 69 negative.

This is the same cohort as [the main study](r-bodien-command-following.md). Its reported combined count agrees with both table rows. A discrepancy in the modality breakdown warrants checking the underlying cross-tabulation before estimating EEG detection. It cannot tell us which measurements were correct or what any participant experienced.

The public [version 1 manifest](https://pmc-oa-opendata.s3.amazonaws.com/PMC7617195.1/PMC7617195.1.json) identifies this appendix. We could not inspect the version 2 supplement or a publisher correction specific to the table. Limit the discrepancy to this copy. Sampling, masking, timing and other limits are discussed in the main study record.
