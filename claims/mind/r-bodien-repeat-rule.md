---
id: r-bodien-repeat-rule
kind: record
question: q-mind-physicalism
statement: Bodien et al. describe the handling of repeated imaging assessments in three ways. The Methods say the analyses included only the best response on the first day. The Discussion says the authors analyzed the best response on each imaging technique and cannot determine how many assessments were excluded. Appendix Table S3 says that when multiple fMRI or EEG assessments were available the first assessment was analyzed.
evidence:
- source: bodien2024
  locator: 'PMC7617195.2, author manuscript text, Methods, Procedures, third paragraph, second sentence.'
  quote: If participants were assessed across multiple days with either fMRI or EEG, our analyses included only the best response on the first day.
- source: bodien2024
  locator: 'PMC7617195.2, author manuscript text, Discussion, sixth paragraph, second sentence.'
  quote: Although the participants underwent assessments with the CRS-R, fMRI, and EEG a variable number of times, for consistency we analyzed the best score on the CRS-R and the best response on each imaging technique, and we are unable to determine the number of assessments that were excluded.
- source: bodien2024
  locator: 'PMC7617195.1, EMS197475-supplement-supplement.pdf, p. 11, Table S3, footnotes b and c, first sentence of each.'
  quote: When multiple fMRI assessments were available, we analyzed the first assessment.
created: {session: 20261218-617bfc, by: founder, date: 2026-12-19}
checks:
  - type: source-verified
    result: pass
    of: s4fc810c07
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Second fresh checker matched all three quotes exactly and confirmed every ordinal in the locators against the paragraph elements of the PMC version 2 XML and against p. 11 of the version 1 appendix. Wording point, not failed: the statement does not say that the first two wordings are from manuscript version 2 and the third from the appendix of version 1. The locators do. The checker found the first two wordings in version 1 as well, so all three coexist in one version. The body now says so.'
---

[Open text of version 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC7617195.2/PMC7617195.2.txt), SHA-256 `98733be16c96ac0e41246c494cf004e95b67b91786881cb92df121999d972604`. [Open appendix](https://pmc-oa-opendata.s3.amazonaws.com/PMC7617195.1/EMS197475-supplement-supplement.pdf), SHA-256 `66f7d8bcbfbfde805ac4842a277cb605cf17a10f3b5269bbf4107b8c5e340190`. Footnote c of Table S3 repeats the sentence for EEG.

**Which version says what.** The first two wordings are quoted from manuscript version 2 and the third from the appendix of manuscript version 1, as the locators say. The mismatch is not an effect of mixing versions. The text of [version 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7617195.1/PMC7617195.1.txt) (SHA-256 `1c5a595e0e08e074f000a65633b37fb03f3202e484bd7276c8d57e5446e97828`) has both manuscript wordings beside that appendix: “we included only the best performance on the first day in our analyses” and “we analyzed the best performance from each modality and are unable to determine the number of assessments that were excluded due to poor performance”. Version 2 dropped the last four words.

**Why it matters.** Taking the first of several assessments leaves the chance of a false positive from one assessment unchanged. Taking the best of several raises it with every extra attempt, as long as each attempt has some chance of a false positive and the attempts are not perfectly dependent. This is an argument and not something the source reports. The Methods also list the number of sessions attempted and the numbers with and without a detected response among the database variables. Neither the article nor the appendix reports them.

**Reading.** The first and third wordings can agree if one day held several tasks and the best was kept. The second cannot be made to agree with the third. That is a judgment about the text. The rule the analysis actually used is not known from the open files. The Methods separately define a positive as a response on a task-based fMRI paradigm, an EEG paradigm or both, and Table S3 lists up to six paradigms per site by a count of its bullets. A separate rule for the bedside scale is in the legend of Table S4: the score “corresponding to the highest level of consciousness documented within 7 days of fMRI and EEG” was used.
