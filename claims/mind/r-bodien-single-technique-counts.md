---
id: r-bodien-single-technique-counts
kind: record
question: q-mind-physicalism
statement: In the PMC version 2 manuscript of Bodien et al., Table 2 gives, for participants without an observable response to commands, a response to commands on imaging in 11 of 61 assessed with fMRI only, 13 of 101 with EEG only and 36 of 79 with both. Table 3 gives, for participants with an observable response, 10 of 32 with fMRI only, 8 of 37 with EEG only and 25 of 43 with both.
evidence:
- source: bodien2024
  locator: 'PMC7617195.2, author manuscript text, Table 2 and Table 3, rows under “Imaging technique — no. (%)”, first two columns of each table.'
created: {session: 20261218-617bfc, by: founder, date: 2026-12-19}
checks:
  - type: source-verified
    result: pass
    of: s68a3352b3
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Second fresh checker opened the PMC version 2 text and XML and matched the six rows under ''Imaging technique'' in Tables 2 and 3 cell for cell. The version 1 text gives the same six pairs. The sums agree with appendix Table S10. Wording point, not failed: the locator''s ''first two columns'' counts data columns only. Counting the row-label column the numbers sit in the second and third columns. The body now says so. Printed journal tables not opened (publisher refused by the network policy).'
---

[Open text of version 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC7617195.2/PMC7617195.2.txt), SHA-256 `98733be16c96ac0e41246c494cf004e95b67b91786881cb92df121999d972604`. Each table has a column of row labels and three columns of numbers. The first number column is the whole group and the second the participants with a response to commands on imaging. The counts here are read from those two. The locator's “first two columns” means these two and does not count the row labels, as the second fresh check pointed out.

These rows say how many people received one technique and how many both. With the [paired table](r-bodien-paired-techniques.md) they fix every cell of technique by result for the two bedside groups. The three tables agree (main Tables 2 and 3 and appendix Tables S10 and S11, all from one article): 11 + 26 = 37 fMRI responses and 13 + 15 = 28 EEG responses without an observable response, 10 + 16 = 26 and 8 + 15 = 23 with one. Appendix Table S9 prints 33 in place of the last sum, which the [earlier note](r-bodien-appendix-counts.md) records as a discrepancy. The text of manuscript version 1 gives the same six rows.

The same sampling limits apply as for the [main record](r-bodien-command-following.md).
