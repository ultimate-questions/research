# Addendum to the independent review of PMC7617195: the Supplementary Appendix and version 1

Written 19 December 2026. This addendum covers the supplementary materials and the first PMC version of the article, which the first report (`report.md`) could not reach. The first report is frozen and was not edited. Its SHA-256 on the day of this addendum is `1fb9da73edc77f0f9b4f6b7cc633d84312d8b4daa71e7c2b6495efb91172a276`. New scripts and their outputs are in `work/addendum/`. New downloads are in `src/opendata/`.

## A0. How to read this addendum

**Labels** are the same as in the first report. **[S]** the article or its supplement reports this. **[S2]** another opened source reports this. **[C]** this follows by calculation or valid argument. **[J]** my judgment.

**Locators.**

- "Supp p16" means page 16 of `src/opendata/PMC7617195.1/EMS197475-supplement-supplement.pdf`, the Supplementary Appendix attached to PMC version 1. The PDF page number equals the page number printed at the foot of each page. Page text is in `work/addendum/supp_v1_page_NN.txt`.
- "v1 L659" means line 659 of `work/addendum/article_v1_text.txt`, a rendering of `PMC7617195.1.xml` made with the first report's `work/xml2txt.py`. "v1 PDF p6" means page 6 of `PMC7617195.1.pdf`.
- "v2 L378" means line 378 of `work/article_text.txt`, the rendering of version 2 used throughout the first report.
- Other sources keep the first report's form: PMCID plus a line number in `work/cited_txt/<PMCID>.txt`.

**Missing versus zero.** "NR" means not reported in any file I could open: neither main-text version nor the version 1 supplement. NR is not zero. The first report used "NR-S" for numbers that the main text said were in the supplement. Where the supplement turned out not to contain them I now write NR and say so in section A6.

**Intervals and tests** computed by me are frequentist calculations from published counts. They ignore clustering by site and they were not prespecified. Strength of inference is described in words only.

**Names.** Names of people are left out. Sites are named as institutions because the supplement identifies them that way. Cited works are identified by journal, year and reference number. Where a quoted passage contained a personal name or initials I replaced them with text in square brackets.

**Abbreviations** as in the first report. "No observable response" is coma, vegetative state and MCS-minus together (N = 241). "Observable response" is MCS-plus and emerged from MCS together (N = 112). "Positive" means classified by the site as showing a response to commands on that technique.

## A1. What the supplement added, in brief

1. **Access.** The PMC open-data mirror holds nine files for this article in two versions. Version 1 carries an article PDF, XML, plain text, the Figure 1 image and a 21-page Supplementary Appendix. Version 2 carries XML and plain text only. The supplement that version 2 names is not in the mirror (section A2).
2. **Tables that could be rebuilt.** Results of each technique for the two behavioural groups, the paired fMRI by EEG tables for the 122 participants tested with both, counts by site, the list of paradigms per site and counts by CRS-R total score (section A3).
3. **Tables that still cannot be rebuilt.** Technique results by four-level bedside category, results by site and technique, results per task, thresholds, corrections across tasks and the number of tasks and sessions per participant. None of these is in the supplement. The first report was wrong to say they had been placed there (sections A3 and A6).
4. **Arithmetic.** 313 automated checks; 294 pass and 19 fail. Together with a second script for the version 1 tables and a check against the sizes of earlier studies they give 19 numbered discrepancies (D1 to D19, section A4.2) and ten inconsistencies of wording (T1 to T10, section A4.3). Three matter most. One cell of Table S9 is wrong by 10 participants. The printed kappa for the fMRI by EEG table in the no-observable-response group is 0.02 where the table gives 0.004. The count of previously published participants differs between version 1 of the text (232) and Figure S1 (223 or 224).
5. **Paired results.** Among participants without an observable response who were tested with both techniques, 5 of 79 were positive on both, 21 on fMRI only, 10 on EEG only and 43 on neither. The number positive on both is what two unrelated tests would give (expected 4.9). The first report's bound from the printed kappa (at most 6) holds.
6. **Each technique separately.** fMRI was positive in 37 of 140 (26.4%) without an observable response and in 26 of 75 (34.7%) with one. EEG was positive in 28 of 180 (15.6%) and in 23 of 80 (28.8%). So 65% of people who visibly follow commands tested negative on fMRI and 71% on EEG.
7. **Sites.** The six sites are now identified. Rates in the no-observable-response group run from 1 of 43 (Paris) to 10 of 22 (Weill Cornell). The two sites that enrolled consecutively and list no fMRI paradigm (Columbia and Paris) had 7 positives among 82. The four sites with both techniques had 53 among 159. The two low-rate sites supplied 34% of the no-observable-response group and 10% of the observable-response group, so the published contrast between the two groups is partly a contrast between sites.
8. **Thresholds, error control, healthy controls.** The supplement gives none. It lists method references per site. One of them, given as the EEG method reference for Cambridge and for Liege, is the 2011 Lancet study whose method a 2013 reanalysis found invalid for patient data. Between 0 and 16 of the 60 positives could rest on it alone.
9. **Repeated assessments.** The supplement adds a third wording ("we analyzed the first assessment") to the two that already disagreed in the main text.
10. **Consequences for the first report.** Section A6 lists 6 statements that were wrong, 20 that change and 22 that stand. The largest change in judgment: the support I drew from gradients across bedside level is weaker than I wrote, because Table S7 shows that site and bedside level are entangled.
11. **Consciousness and death.** Unchanged in substance. The supplement contains no outcome, no treatment decision and no death. The proposed next observation stays the same and can now be specified more exactly (section A7).

## A2. Files obtained (step 1)

### A2.1 The mirror and its contents

[S2] The bucket listing at `https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC7617195` returned nine keys and was not truncated (`src/opendata/bucket_listing_prefix_PMC7617195.xml`). All nine were downloaded on 19 December 2026 between 00:00:05 and 00:00:07 UTC with HTTP status 200 (`work/addendum/fetch_log_opendata.txt`; response headers in `work/addendum/headers_*.txt`). [C] For every file the size and the MD5 of the bytes on disk equal the size and ETag in the listing (`work/addendum/make_manifest.py`, output `work/addendum/manifest_opendata.md`).

URL of each file: `https://pmc-oa-opendata.s3.amazonaws.com/` followed by the version folder and the file name.

| # | Version folder | File | What it is | Bytes | SHA-256 |
|---|---|---|---|---|---|
| 1 | PMC7617195.1 | `EMS197475-f001.jpg` | Figure 1 (flow diagram), 800 x 354 pixels | 105509 | `5782dd28ace4f43494a20d91a93628bcea06aa091f15558c0d7b51361867ab65` |
| 2 | PMC7617195.1 | `EMS197475-supplement-supplement.pdf` | Supplementary Appendix, 21 pages, PDF created 5 June 2024 | 736870 | `66f7d8bcbfbfde805ac4842a277cb605cf17a10f3b5269bbf4107b8c5e340190` |
| 3 | PMC7617195.1 | `PMC7617195.1.json` | manifest of version 1 | 908 | `7a953b27923e7f92edeff59c15704a8da83f16e2aa8e44c8556e35b04f33a826` |
| 4 | PMC7617195.1 | `PMC7617195.1.pdf` | article, author manuscript, 15 pages, PDF created 11 December 2024 | 269866 | `355e9632c13687a2a763f611cd02cac56892565f27e3fcee75e53193a171e6f9` |
| 5 | PMC7617195.1 | `PMC7617195.1.txt` | article as plain text | 44742 | `1c5a595e0e08e074f000a65633b37fb03f3202e484bd7276c8d57e5446e97828` |
| 6 | PMC7617195.1 | `PMC7617195.1.xml` | article as JATS XML | 122448 | `d02aa5afe7f8dce5da85a5891698cbdc3033e3552e57780a85aaaf4b4d1fc5a9` |
| 7 | PMC7617195.2 | `PMC7617195.2.json` | manifest of version 2 | 589 | `9364397575f4576664b4781ee08b045e8e310cda6f1522d379230c60bc3f039f` |
| 8 | PMC7617195.2 | `PMC7617195.2.txt` | article as plain text | 51076 | `98733be16c96ac0e41246c494cf004e95b67b91786881cb92df121999d972604` |
| 9 | PMC7617195.2 | `PMC7617195.2.xml` | article as JATS XML | 102357 | `cf3a41803f2c7529c312c7dbb1796349960907086e4ed6019e903feeb32ccc84` |
| - | - | bucket listing | saved as `src/opendata/bucket_listing_prefix_PMC7617195.xml` | 3070 | `bd07747e10478bf8936a2a153cd75af98b3364193e2f71f333ce9c513b47485a` |

### A2.2 Which version carries which supplement

- [S2] The version 1 manifest gives manuscript id EMS197475, license "CC BY", `is_pmc_openaccess` true, citation "Available in PMC 2024 Dec 10". It lists a PDF, an XML, a text file and two media files: the Figure 1 image and `EMS197475-supplement-supplement.pdf` (`PMC7617195.1.json`).
- [S2] The version 2 manifest gives manuscript id NIHMS2018757, license "TDM", `is_pmc_openaccess` false, citation "Available in PMC 2025 Feb 28". It lists a text file and an XML only. It has no PDF entry and no media entry (`PMC7617195.2.json`).
- [S] The version 2 XML names its supplement as `NIHMS2018757-supplement-Supplemental_Appendix.pdf` (v2 L397 to L398). [C] No key with that name is in the bucket listing. One direct request for that file name in the version 2 folder of the mirror returned HTTP 404 with the message "The specified key does not exist." (19 December 2026, 05:41:56 UTC; `work/addendum/fetch_log_v2_supplement_attempt.txt`). A second listing of the bucket at the same time was byte for byte the same as the first. **The version 2 supplement was not obtained.**
- [C] So the only supplement I read belongs to version 1. Everything below that cites "Supp" is about that file. Whether the version 2 supplement or the publisher's supplement differs is not verified. There is one direct sign that they differ: version 2 of the text cites "Figures S4, S5, and S6" (v2 L378) while the version 1 supplement has five figures (Supp p2, table of contents) and version 1 of the text cites only "Figures S4, S5" (v1 L662).
- [C] The version 2 XML in the mirror and the version 2 XML that the first report took from the PMC OAI service have the same content. The two renderings differ only in white space inside the reference list and in one attribute of the root element (538 of 539 rendered lines are identical after white space is removed; `work/addendum/compare_v2_copies.py`, output `work/addendum/compare_v2_copies_output.txt`).
- [C] The three renditions of version 1 (XML, PDF text, plain text) agree on every sentence I used. Sixteen key strings were counted in each (for example "232", "30% who had both", "Sixty-six", "best performance"; `work/addendum/key_string_counts_output.txt`).

### A2.3 What the Supplementary Appendix of version 1 contains

[S] Table of contents, Supp p2: Figures S1 to S5 and Tables S1 to S11, then 33 supplementary references (Supp p20 to p21).

| Item | Page | Content |
|---|---|---|
| Figure S1 | 3 | Sites, enrolment type, stage and inclusion in earlier publications |
| Figure S2 | 4 | Histogram of months from injury to CRS-R (bars without printed values) |
| Figure S3 | 5 | Days between CRS-R and fMRI (215 scans) or EEG (260 acquisitions), percentage bars split by result |
| Figure S4 | 6 | Participants per CRS-R total score, stacked by group and result |
| Figure S5 | 7 | The same as percentages, mirrored by group |
| Table S1 | 8 | Comparison of bedside and task-based command-following (cognitive demands, response window, duration) |
| Table S2 | 9 to 10 | Method references per site and technique |
| Table S3 | 11 | Design per site: N, stage, coil, paradigms, electrodes, filter; inclusion criteria and rules for repeated assessments in footnotes |
| Table S4 | 12 | CRS-R subscales and diagnostic categories; rule for repeated CRS-R |
| Table S5 | 13 | Representativeness statement |
| Table S6 | 14 | Percentages with 95% intervals by CRS-R total score in four groups |
| Table S7 | 15 | Positives by site in the no-observable-response group, with 95% intervals |
| Table S8 | 16 | No-observable-response group: positives by diagnosis, technique, timing and etiology |
| Table S9 | 17 | Observable-response group: the same |
| Table S10 | 18 | Three 2 by 2 tables of CRS-R against imaging with kappa |
| Table S11 | 19 | Three 2 by 2 tables of fMRI against EEG with kappa |


## A3. Rebuilt tables (step 2)

These tables replace table X3 of the first report (its section 3.4) and fill what its sections 3.6 and 4.7 marked NR-S, as far as the supplement allows. Counts are [S] from the table named in each row or heading. Sums, differences and percentages are [C] (`work/addendum/rebuilt_tables.py` and `work/addendum/supp_checks.py`, both reading `work/addendum/supp_tables.json`; assembled by `work/addendum/assemble_section_a3.py`).

Three conventions keep a missing cell apart from a zero:

- **NR** means that no opened file reports the number.
- **0** means that the source prints a zero or that the number is forced to zero by subtraction, which is then said.
- **blank** in Table R7 means that the source prints nothing in that cell.

#### Table R1. Bedside category by fMRI result (everyone with an fMRI assessment)

| Bedside category | N | fMRI tested | fMRI positive | fMRI negative | Positive of tested | Source |
|---|---|---|---|---|---|---|
| Coma or vegetative state | 140 | NR | NR | NR | NR | no table gives technique by four-level category |
| Minimally conscious state-minus | 101 | NR | NR | NR | NR | no table gives technique by four-level category |
| **No observable response (the two rows above)** | 241 | 140 | 37 | 103 | 26.4% | Table S8 "Assessed with fMRI" (p16); Table S10b row "NO" (p18) |
| Minimally conscious state-plus | 77 | NR | NR | NR | NR | no table gives technique by four-level category |
| Emerged from minimally conscious state | 35 | NR | NR | NR | NR | no table gives technique by four-level category |
| **Observable response (the two rows above)** | 112 | 75 | 26 | 49 | 34.7% | Table S9 "Assessed with fMRI" (p17); Table S10b row "YES" (p18) |
| **All** | 353 | 215 | 63 | 152 | 29.3% | column sums of Table S10b |

#### Table R2. Bedside category by EEG result (everyone with an EEG assessment)

| Bedside category | N | EEG tested | EEG positive | EEG negative | Positive of tested | Source |
|---|---|---|---|---|---|---|
| Coma or vegetative state | 140 | NR | NR | NR | NR | no table gives technique by four-level category |
| Minimally conscious state-minus | 101 | NR | NR | NR | NR | no table gives technique by four-level category |
| **No observable response** | 241 | 180 | 28 | 152 | 15.6% | Table S8 "Assessed with EEG" (p16); Table S10c row "NO" (p18) |
| Minimally conscious state-plus | 77 | NR | NR | NR | NR | no table gives technique by four-level category |
| Emerged from minimally conscious state | 35 | NR | NR | NR | NR | no table gives technique by four-level category |
| **Observable response** | 112 | 80 | 23 (Table S10c) against 33 (Table S9) | 57 | 28.8% with 23; 41.3% with 33 | Table S10c row "YES" (p18) gives 23 and 57. Table S9 "Assessed with EEG" (p17) prints "33 (41%)" and "57 (71%)", which sum to 90 against N=80. 23 is forced by 8 EEG-only positives (Table 3) + 15 EEG positives in Table S11c |
| **All** | 353 | 260 | 51 (with 23) | 209 | 19.6% | column sums of Table S10c |

#### Table R3. Paired fMRI by EEG result in participants with both techniques (Table S11, Supp p19)

| Group | N | fMRI- EEG- | fMRI- EEG+ | fMRI+ EEG- | fMRI+ EEG+ | fMRI+ total | EEG+ total | Either + | Printed kappa (95% CI) | Recomputed kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| No observable response (S11b) | 79 | 43 | 10 | 21 | 5 | 26 | 15 | 36 | 0.02 (-0.20, 0.21) | 0.004 |
| Observable response (S11c) | 43 | 18 | 9 | 10 | 6 | 16 | 15 | 25 | 0.04 (-0.26, 0.34) | 0.042 |
| All (S11a) | 122 | 61 | 19 | 31 | 11 | 42 | 30 | 61 | 0.03 (-0.15, 0.20) | 0.026 |
| Coma or vegetative state; MCS-minus; MCS-plus; emerged (each separately) | NR | NR | NR | NR | NR | NR | NR | NR | NR | NR |

#### Table R4. Complete breakdown by technique received (main Tables 2 and 3 plus Table S11)

| Group | fMRI only: + / - | EEG only: + / - | Both: fMRI+ EEG+ | Both: fMRI+ EEG- | Both: fMRI- EEG+ | Both: fMRI- EEG- | Any positive / N |
|---|---|---|---|---|---|---|---|
| No observable response | 11 / 50 | 13 / 88 | 5 | 21 | 10 | 43 | 60 / 241 |
| Observable response | 10 / 22 | 8 / 29 | 6 | 10 | 9 | 18 | 43 / 112 |
| All | 21 / 72 | 21 / 117 | 11 | 31 | 19 | 61 | 103 / 353 |

#### Table R5. Bedside result by imaging result (Table S10, Supp p18)

| Table | N | CRS-R no, imaging - | CRS-R no, imaging + | CRS-R yes, imaging - | CRS-R yes, imaging + | Printed kappa (95% CI) | Recomputed kappa |
|---|---|---|---|---|---|---|---|
| S10a: fMRI or EEG (either positive) | 353 | 181 | 60 | 69 | 43 | 0.14 (0.03, 0.25) | 0.138 |
| S10b: fMRI | 215 | 103 | 37 | 49 | 26 | 0.09 (-0.05, 0.22) | 0.086 |
| S10c: EEG | 260 | 152 | 28 | 57 | 23 | 0.15 (0.02, 0.27) | 0.147 |

#### Table R6. Sites (Figure S1 Supp p3, Table S3 Supp p11, Table S7 Supp p15)

| Site | N | Enrolment and stage (Figure S1) | Not in an earlier publication (Figure S1) | No observable response (Table S7) | Positive on fMRI or EEG (Table S7) | Rate, printed interval | Observable response (N minus Table S7) | Positive among observable | fMRI paradigms (Table S3) | EEG paradigms (Table S3) | EEG electrodes used |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Weill Cornell | 49 | convenience, chronic 49 | 1 | 22 | 10 | 45.5% [25.07 to 67.32] | 27 | NR | 4: Hand (act,img), Tennis (img), Swim (img), Spatial navigation (img) | 2: Tennis (img), Swim (img) | 37 |
| Columbia | 39 | consecutive, acute 39 | 11 | 39 | 6 | 15.4% [6.41 to 31.20] | 0 | NR | none listed (cell blank) | 1: Hand (act) | 21 |
| Massachusetts General | 27 | consecutive, acute 15; convenience, acute 2; convenience, chronic 10 | 6 | 15 | 5 | 33.3% [12.99 to 61.31] | 12 | NR | 1: Hand (img) | 1: Hand (img) | 19 |
| Cambridge | 100 | convenience, chronic 100 | 39 | 70 | 26 | 37.1% [26.13 to 49.57] | 30 | NR | 3: Tennis (img), Spatial navigation (img), Communication | 2: Hand (act), Toes (act) | 25 (C3-C4) of 129 |
| Liege | 84 | convenience, acute 12; convenience, chronic 72 | 19 | 52 | 12 | 23.1% [12.98 to 37.18] | 32 | NR | 2: Tennis (img), Spatial navigation (img) | 4: Hand (act), Toes (act), Counting targets, Attending to color | 25 (C3-C4) of 129 |
| Paris | 54 | consecutive, acute 22; consecutive, chronic 32 | 54 | 43 | 1 | 2.3% [0.122 to 11.47] | 11 | NR | none listed (cell blank) | 1: Hand (act) | 250 |
| **All** | 353 | consecutive 108; convenience 245 | 130 | 241 | 60 | 24.9% | 112 | 43 (not split by site) | | | |

#### Table R7. Counts by CRS-R total score, back-calculated from the percentages of Table S6 (Supp p14)

| CRS-R total | No observable response, imaging positive | Observable response, imaging positive | No observable response, imaging negative | Observable response, imaging negative | All | Positive rate, no observable response |
|---|---|---|---|---|---|---|
| 0 | 2 | blank | 6 | blank | 8 | 25.0% (2/8) |
| 1 | 1 | blank | 10 | blank | 11 | 9.1% (1/11) |
| 2 | 2 | blank | 6 | blank | 8 | 25.0% (2/8) |
| 3 | 8 | blank | 12 | blank | 20 | 40.0% (8/20) |
| 4 | 2 | blank | 11 | blank | 13 | 15.4% (2/13) |
| 5 | 2 | 1 | 19 | blank | 22 | 9.5% (2/21) |
| 6 | 5 | 1 | 33 | 1 | 40 | 13.2% (5/38) |
| 7 | 10 | 2 | 28 | 2 | 42 | 26.3% (10/38) |
| 8 | 5 | 1 | 16 | 1 | 23 | 23.8% (5/21) |
| 9 | 9 | 1 | 12 | 3 | 25 | 42.9% (9/21) |
| 10 | 7 | 2 | 12 | 7 | 28 | 36.8% (7/19) |
| 11 | 4 | 2 | 8 | 6 | 20 | 33.3% (4/12) |
| 12 | 2 | 4 | 4 | 2 | 12 | 33.3% (2/6) |
| 13 | 1 | 3 | 4 | 9 | 17 | 20.0% (1/5) |
| 14 | blank | 4 | blank | 4 | 8 | no participant in this group |
| 15 | blank | 4 | blank | 6 | 10 | no participant in this group |
| 16 | blank | 1 | blank | 6 | 7 | no participant in this group |
| 17 | blank | 3 | blank | 4 | 7 | no participant in this group |
| 18 | blank | 2 | blank | 5 | 7 | no participant in this group |
| 19 | blank | 0 | blank | 2 | 2 | no participant in this group |
| 20 | blank | 4 | blank | 4 | 8 | no participant in this group |
| 21 | blank | 2 | blank | 3 | 5 | no participant in this group |
| 22 | blank | 2 | blank | 3 | 5 | no participant in this group |
| 23 | blank | 4 | blank | 1 | 5 | no participant in this group |
| **Sum** | 60 | 43 | 181 | 69 | 353 | 60/241 = 24.9% |

#### Table R8. Items requested that no opened file reports

| Item | Status |
|---|---|
| Technique result by four-level bedside category (coma or vegetative state, MCS-minus, MCS-plus, emerged) | NR. Tables S8 and S9 give the four categories only for "fMRI or EEG" combined |
| Technique received and technique result by site | NR. Only the any-technique count per site for the no-observable-response group (Table S7). Table S3 leaves the fMRI cells blank for Columbia and Paris |
| Positive counts by site for participants with an observable response | NR |
| Counts per task or paradigm (attempted, positive) | NR. Table S3 lists which paradigms each site used and nothing else |
| Statistical thresholds, cluster-forming values, permutation counts, classifier significance rule | NR. Table S3 footnote c: "EEG analytic approaches varied (see Table S2)". Table S2 lists references only |
| Whether a correction spans paradigms, sessions or techniques | NR |
| Number of paradigms run per participant | NR. Only the list per site (one to four per technique) |
| Number of sessions per participant; number of sessions with and without a response | NR, although both versions of the Methods say these were database variables |
| Healthy-control or other control results | NR in the supplement. The word "healthy" does not occur in it |
| Number of repeated CRS-R, fMRI or EEG assessments set aside | NR. Stated to be unknown (v2 Discussion p6, L392) |
| Days between CRS-R and imaging as counts | NR. Figure S3 is a bar chart of percentages without printed values |

#### Display. Rates with 95% score intervals (plain text)

```
                                                               0%          20%          40%         60%          80%
NO OBSERVABLE RESPONSE, POSITIVE ON fMRI OR EEG, BY SITE (Table S7)
  Weill Cornell (convenience, chronic)          10/22   45.5% |#################[##########             ]
  Cambridge (convenience, chronic)              26/70   37.1% |#################[#####        ]
  Massachusetts General (mixed)                  5/15   33.3% |#########[###########               ]
  Liege (convenience, mostly chronic)           12/52   23.1% |#########[####         ]
  Columbia (consecutive, acute, EEG only)        6/39   15.4% |#####[####         ]
  Paris (consecutive, EEG only)                  1/43    2.3% |[       ]
EACH TECHNIQUE BY BEHAVIOURAL GROUP (Tables S8, S9, S10)
  fMRI, no observable response                  37/140  26.4% |############[####    ]
  fMRI, observable response                     26/75   34.7% |################[#####       ]
  EEG, no observable response                   28/180  15.6% |#######[##   ]
  EEG, observable response (23 per Table S10c)  23/80   28.8% |############[#####       ]
TESTED WITH BOTH TECHNIQUES (Table S11)
  no observable: positive on either             36/79   45.6% |######################[#####       ]
  no observable: positive on fMRI               26/79   32.9% |###############[#####      ]
  no observable: positive on EEG                15/79   19.0% |#######[####      ]
  no observable: positive on both                5/79    6.3% |##[#     ]
  observable: positive on either                25/43   58.1% |###########################[########         ]
  observable: positive on fMRI                  16/43   37.2% |###############[#######          ]
  observable: positive on EEG                   15/43   34.9% |##############[#######         ]
  observable: positive on both                   6/43   14.0% |####[####        ]
  # marks the rate; [ and ] mark the 95% score interval
```

**Notes on the rebuilt tables.**

1. **Four-level bedside category by technique: still missing.** Tables S8 and S9 give the four categories only for the combined result "+fMRI or +EEG" (28 of 140, 32 of 101, 26 of 77 and 17 of 35; Supp p16 and p17). These are the numbers already in main Tables 2 and 3. The split of each category by technique is NR. So is the paired table by four-level category.
2. **Two-level group by technique: now complete.** [C] The first report bounded the fMRI positives in the no-observable-response group between 11 and 47 and the EEG positives between 13 and 49. The supplement gives 37 and 28. For the observable-response group the bounds were 10 to 35 and 8 to 33. Table S10 gives 26 and 23. All four lie inside the bounds.
3. **Sites.** [S] Table S7 gives the either-technique count per site for the no-observable-response group only (Supp p15). [C] The number with an observable response at each site follows by subtraction from the site totals in Table S3 and Figure S1 (27, 0, 12, 30, 32 and 11; sum 112). The zero for Columbia is forced: all 39 Columbia participants are in the no-observable-response column. Positives among participants with an observable response are NR by site. Which technique each participant received is NR by site. Table S3 leaves the fMRI coil and fMRI paradigm cells empty for Columbia and Paris (Supp p11), which I read as meaning that these sites ran no fMRI. That reading is an inference and is marked as such wherever it is used.
4. **Counts by CRS-R total score.** [C] Table S6 prints percentages of 103 (all imaging positives) and of 250 (all imaging negatives). Each printed percentage corresponds to one whole number. The numbers add up to 60, 43, 181 and 69, which are the four group totals. So every blank cell must be a zero even though the source prints nothing there. One cell is a printed zero: CRS-R total 19, observable response, imaging positive (Supp p14). The row totals equal the bar heights of Figure S4, which I read from the page image (Supp p6; `work/addendum/pages/supp_p-06.png`).
5. **Per-task counts, thresholds, corrections.** NR. Table S3 lists which paradigms each site used (one to four per technique) and nothing about how often each was run or how often each was positive. Table S2 lists method papers per site and no parameter values.
6. **Numbers of tasks and sessions.** [S] The list of paradigms per site is in Table R6. The number of paradigms actually run per participant is NR. The number of sessions per participant is NR. Version 1 of the Methods says that the database held the "number of task-based fMRI and/or EEG sessions attempted, and number of task-based fMRI and/or EEG sessions with a positive or negative result" (v1 L651). No opened file reports those two variables.
7. **Timing between CRS-R and imaging.** [S] Figure S3 shows percentages of scans by day without printed values (Supp p5). Read by eye from the image and therefore approximate: about 40% of fMRI scans on the same day as the CRS-R and about 30% one day apart; about 52% of EEG acquisitions on the same day and about 28% one day apart. I did not use these readings in any check.

## A4. Reconciliation of the supplement with itself, with the main text and between versions (step 3)

### A4.1 What was checked and how

[C] `work/addendum/supp_checks.py` reads the hand-encoded cells in `work/addendum/supp_tables.json` and writes `work/addendum/supp_checks_output.txt`. Cells came from the extracted page text. Figures S1, S3, S4 and S5 and the Figure 1 image were also read as images (`work/addendum/pages/`). The script ran 313 checks. 294 pass and 19 fail.

| Block of checks | What is compared | Pass | Fail |
|---|---|---|---|
| A | Figure 1 image of version 1: counts, subtraction, seven printed percentages | 7 | 1 |
| B | Table S7: column sums against 241 and 60, each percentage, each interval, site range against the main text | 14 | 1 |
| C | Tables S8 and S9: every column sum against its heading, every percentage, every cell against main Tables 2 and 3, footnotes | 118 | 3 |
| D | Table S10: cell sums, agreement with Tables S8 and S9 and with the main text, three kappas with intervals | 15 | 1 |
| E | Table S11: cell sums, panel a against panels b plus c, agreement with Tables S8, S9 and the main tables, three kappas with intervals, the kappa ranges printed in the main text | 21 | 3 |
| F | Table S6: every percentage turned back into a count, 64 cell intervals, the printed zero, column sums, footnote percentages and intervals, row totals against Figure S4 | 78 | 2 |
| G | Figure S1: components of each block against the block, blocks against site totals, total, prior publication against the text | 17 | 2 |
| H | Table S3 against Figure S1 and Table S7 | 14 | 0 |
| I | Version 1 main text against version 2 and against the counts | 10 | 6 |
| **All** | | **294** | **19** |

A second script (`work/addendum/v1_table_checks.py`, output `work/addendum/v1_table_checks_output.txt`) recomputed the 93 count and percentage pairs printed in Tables 1 to 3 of version 1. Four do not reproduce (D16 and D17 below).

**The interval method.** [C] No opened file names the method used for the 95% intervals in Tables S6 and S7. I computed five candidates for every printed interval: Wald, score, score with continuity correction, exact and Agresti-Coull. Tables S6 and S7 print 74 intervals, which is 148 bounds. The score interval with continuity correction reproduces 72 intervals as pairs (144 bounds: 128 at the printed precision, 4 within 0.01, 10 as three-significant-figure values printed with an extra zero and 2 within 0.05 where one decimal is printed). It also reproduces the lower bound of a 73rd interval. The three bounds that no candidate reproduces are in D5 and D7.

**The kappa intervals.** [C] All six printed intervals in Tables S10 and S11 reproduce to two decimals with the large-sample standard error of kappa. The simpler standard error does not reproduce them.

**What passes.** [C] Every count in Tables S7, S8, S10 and S11 agrees with main Tables 2 and 3 and with the other supplementary tables. Tables S8 and S9 repeat the main-table counts for diagnosis, timing and etiology without any difference. The site totals of Table S3 equal those of Figure S1 and sum to 353. The site counts of Table S7 sum to 241 and 60. The blocks that Figure S1 labels "acute" sum to 90, which is the number assessed within 28 days in Table 1. The main text's site range "2 to 45%" matches Table S7.

### A4.2 Every number that does not reconcile

File names: "Supp" is `EMS197475-supplement-supplement.pdf` (version 1). "v1 XML" is `PMC7617195.1.xml` with line numbers of `work/addendum/article_v1_text.txt` and page numbers of `PMC7617195.1.pdf`. "v2 XML" is the version 2 XML with line numbers of `work/article_text.txt`. All assessments in the last column are [C] unless marked [J].

| # | File, version, page | Table or passage | Row | Column or footnote | Printed | What it should reconcile with | Assessment |
|---|---|---|---|---|---|---|---|
| D1 | Supp, v1, p17 | Table S9 | "+fMRI or +EEG N (%)" | "Assessed with EEG N=80" | "33 (41%)" | Row below in the same column: "57 (71%)". Sum 90 and 112% against N=80. Table S10c (p18), row "CRS-R –YES", column "YES (+EEG)": 23. Main Table 3 EEG-only positives 8 plus Table S11c EEG-positive column 9 + 6 gives 23 | The count is wrong by 10. 23 of 80 is 28.75%, so the cell should read 23 (29%). The printed 41% is 33/80, so the percentage was computed from the wrong count |
| D2 | Supp, v1, p17 | Table S9 | footnote a | example sentence | "44 (38%) demonstrated covert command-following" | Same table, row "+fMRI or +EEG", column "All N=112": 43 (38%). Main Table 3: 43 | Wrong by 1. 44 of 112 would be 39% |
| D3 | Supp, v1, p19 | Table S11 | legend under panel c | kappa for panel b | "0.02 (-0.20, 0.21)" | Panel b cells 43, 10, 21, 5 give kappa 0.0041 (observed agreement 0.6076, chance agreement 0.6060) | The point value should be 0.00. The printed interval is centred on 0.005 and reproduces from 0.004, so only the point value is off |
| D4 | v1 XML L666 (PDF p7); v2 XML L384 | Results, agreement paragraph | - | - | "0.02-0.04" (v1); "from 0.02 to 0.04" (v2) | Recomputed from Table S11: 0.026, 0.004 and 0.042 | The range should read 0.00 to 0.04. Follows from D3. Present in both versions |
| D5 | Supp, v1, p14 | Table S6 | CRS-R total 7 | "-fMRI and -EEG", no observable command-following (out of 250) | "11.2 [11.0, 11.70]" | 28 of 250 = 11.2%. Interval by the method that fits the other cells: 7.70 to 15.94 | The interval is wrong. It is far narrower than any method gives |
| D6 | Supp, v1, p14 | Table S6 | footnote | fourth group | "69(19.6)" | 69 of 353 = 19.55% | 19.5 at one decimal. The other three footnote percentages (17.0, 12.2, 51.3) reproduce |
| D7 | Supp, v1, p15 | Table S7 | Paris Brain Institute | "[95% CI]" | "[0.122 – 11.47]" | 1 of 43. Score with continuity correction: 0.12 to 13.80. Score: 0.41 to 12.06. Exact: 0.06 to 12.29 | The lower bound fits the continuity-corrected method. The upper bound fits no method. By the method of the other five rows it should be 13.80 |
| D8 | Supp, v1, p3 | Figure S1 | Weill Cornell block "N=49 convenience, chronic" | components in brackets | 1 unpublished + 2 + 1 + 17 + 19 + 10 published | Sum 50 against N=49 | One participant too many in the components, or one participant counted in two earlier publications |
| D9 | v1 XML L659 (PDF p6) | Results, first paragraph | - | - | "the 232 (66%) participants who were included in prior studies" | Figure S1: unpublished components sum to 130, so 353 - 130 = 223 (63.2%). Published components sum to 224 | Text and figure differ by 8 or 9 participants. The sentence is absent from version 2 |
| D10 | `EMS197475-f001.jpg`, v1 | Figure 1 | box "with CRS-R and at least 1 interpretable fMRI or EEG" | - | "353 (75%)" | 353 of 478 = 73.85% | Should read 74%. The other six percentages in the figure reproduce |
| D11 | v1 XML L788 (PDF p14) against v2 XML L495 | Table 2 | "Age at injury, median [IQR]" | "All N=241" | v1 "40.2 [15.0]"; v2 "40.2 (25.2–57.2)" | Version 2 range has width 32.0. Version 1 prints the interquartile range as one number, 15.0 | The two versions disagree. Tables 2 and 3 hold 12 such cells. In 10 of them the version 1 number equals the width of the version 2 range. The other exception is D12 |
| D12 | v1 XML L793 and L662 (PDF p14 and p6); v2 XML L500 and L378 | Table 2 and Results | months between injury and CRS-R assessment, median and interquartile range | participants without the finding, N=181 | v1 "4.3 [13.8]" in table and text; v2 table "4.3 (0.6–14.2)"; v2 text "0.1 to 14.4" | Widths: 13.8, 13.6 and 14.3 | Three different values. 0.6 to 14.4 would give 13.8. This is item 1 of the first report's section 3.7; version 1 adds a third value and does not resolve it |
| D13 | v1 XML L576 (PDF p2) | Abstract, Methods | - | - | "Sixty-six percent of participants had only fMRI or EEG and 34% had both" | 231 of 353 = 65.4%; 122 of 353 = 34.6% | Should read 65% and 35%. Version 1 Results print 34.6% (L659). Version 2 prints 65% and 35% |
| D14 | v1 XML L670 (PDF p7) | Discussion, second paragraph | - | - | "in the 30% who had both assessments" | 122 of 353 = 34.6% | Wrong in version 1. The phrase is absent from version 2 |
| D15 | v1 XML L577 (PDF p2) | Abstract, Results | - | - | "26% within 28 days of injury" | 90 of 353 = 25.50%; version 1 Table 1 prints 25.5%; version 2 prints 25% | A rounding of an exact half. Inconsistent between versions |
| D16 | v1 XML L759 to L760 (PDF p13) | Table 1 | "Male"; "Female" | "Total Sample N=353" | "226 (64.4%)"; "125 (35.6%)" | 226 of 353 = 64.0%; 125 of 353 = 35.4%. The printed values are 226 and 125 over 351 | The footnote says all proportions use 353. With "Missing 2 (0.6%)" the column adds to 100.6%. Version 2 prints 64, 35 and 1 |
| D17 | v1 XML L798 and L799 (PDF p14) | Table 2 | "Cardiac arrest/anoxia"; "SAH, IVH, ICH, stroke, aneurysm" | first column; third column | "45 (18.6%)"; "39 (21.6%)" | 45 of 241 = 18.67%; 39 of 181 = 21.55% | 18.7 and 21.5 at one decimal. Version 2 prints whole percentages that reproduce |
| D18 | Supp, v1, p14 and p15 | Tables S6 and S7 | several | interval bounds | ten upper bounds such as "18.20", "17.50", "10.40", "16.40" and "10.20" (six times); four Table S7 bounds (67.32, 31.20, 26.13, 37.18) | Recomputed 18.18, 17.54, 10.36, 16.36, 10.17; and 67.33, 31.21, 26.14, 37.17 | Reconciled within printed precision. Listed so that nothing is hidden: the ten are three-significant-figure values printed with an extra zero and the four differ by 0.01 |
| D19 | Supp, v1, p3, against the cited study's abstract | Figure S1 | Cambridge block and both Liege blocks | components attributed to supplementary reference 11 (Lancet 2011) | 9 + 2 + 24 = 35 participants "published in" that study | [S2] That study's abstract: "We assessed 16 patients diagnosed in the vegetative state, and 12 healthy controls" (PMID 22078855, `work/validation_abstracts.txt` L55) | 35 participants are attributed to a study of 16 patients. For the six other earlier studies whose size I could open, the attributed numbers fit inside the study (`work/addendum/prior_study_sizes_output.txt`). [J] The label may stand for a wider data set collected with that protocol. The figure does not say so |

[J] Weight of these. D1 is the only error in a count inside a results table of the supplement. It does not affect any number in the main text, because Table S10c carries the right count and the main text never quotes the EEG result for this group. D3 and D4 change a published summary value from 0.02 to 0.00 in the direction of even less agreement. D9 concerns how much of the sample had been published before. D5 to D8 and D10 are local slips. D19 is a mismatch between the supplement and a source it cites; it matters because that source is the study whose method was challenged (section A5.6). D11 to D17 are differences between the unedited and the edited manuscript, of which D11 and D12 remain unresolved because individual data are not published.

### A4.3 Inconsistencies of wording, labels and references

| # | Locator | What differs |
|---|---|---|
| T1 | Supp p2, table of contents, entry for Table S9, against Supp p17, title of Table S9 | The contents page says "Without Observable Command-Following". The table title says "With Observable Command-Following". The title is the correct one |
| T2 | Supp p14, Table S6, footnote | "each subgroup illustrated in Figure 2 of the main text". Neither version of the main text has a Figure 2 |
| T3 | Supp p9, Table S2, Weill Cornell EEG rows, against Supp p20, reference list | The 2013 Lancet reanalysis carries superscript 15. Entry 15 is a two-page 2012 Lancet item with a similar title. The 2018 Brain paper carries superscript 16. Entry 16 is a 2014 Neurology paper on seizures. The 2018 Brain paper is entry 6. The 2013 reanalysis is not in the list at all |
| T4 | Supp p3, Figure S1, Massachusetts General block, against Supp p20, entry 1 | The figure gives the year 2016 for a paper that the reference list gives as Brain 2017 |
| T5 | Supp p11, Table S3, footnotes b and c; v1 L651; v2 L362; v1 L672; v2 L392; Supp p12, Table S4 note | Four descriptions of what was done with repeated assessments. They are quoted side by side in section A5.3 |
| T6 | v2 L378 against Supp p2 | Version 2 cites "Figures S4, S5, and S6". The version 1 supplement has Figures S1 to S5. Version 1 of the text cites "Figures S4, S5" (v1 L662) |
| T7 | Supp p7, Figure S5, key inside the figure (read from the page image) | The second of the four entries reads "No observable command-following, -fMRI or -EEG". The fourth entry, the text under the figure and Table S6 say "-fMRI and -EEG" |
| T8 | v1 reference 29 (v1 L739) against v2 reference 29 (v2 L445) | Different works under the same number. Version 1 cites a 2007 methods paper on comparing spectra between groups of unequal size. Version 2 cites the 2013 Lancet reanalysis. The sentence they support is the one on minimising "spurious responses" |
| T9 | Supp p18, Table S10, legend | "0.15 (.02, 0.27)": a leading zero is missing. Cosmetic |
| T10 | Supp p14, Table S6 | "6.8 [3.01, 14]" and "4.8 [2.62,8.45]" are printed with a different number of decimals and spacing from the other cells; the footnote switches bracket styles for the third group ("181, [51.3], (45.9 – 56.6)"). Cosmetic. The values reproduce |

### A4.4 Version 1 against version 2

[C] From `work/addendum/compare_versions_numbers.py`, `work/addendum/compare_reference_lists.py`, `work/addendum/v1_table_checks.py` and reading both texts in full.

- **Kind of text.** Version 1 is the author manuscript before the journal's editing. Version 2 is the edited text. Word counts by section (version 1 against version 2): Abstract 243 against 341, Introduction 330 against 367, Methods 1072 against 1178, Results 490 against 676, Discussion 833 against 943 (`work/addendum/compare_versions_numbers_output.txt`).
- **Counts.** Every count in Tables 1 to 3 and in the flow is the same in both versions. Version 1 prints percentages to one decimal. Version 2 prints whole percentages.
- **Interquartile ranges.** Version 1 gives ranges in Table 1 and single widths in Tables 2 and 3. Version 2 gives ranges throughout. Ten of twelve widths agree (D11 and D12 do not).
- **Statements present only in version 1.**
  - "Supplementary Appendix Figure S1 describes the 232 (66%) participants who were included in prior studies addressing different research questions." (v1 L659). Version 2 says only that participants "may have been included in previous studies" (v2 L356).
  - "in the 30% who had both assessments" (v1 L670).
  - The outcome definition with an explicit any-paradigm rule: "in the setting of a positive response to at least one task-based fMRI and/or EEG paradigm" (v1 L654). Version 2 has "in the context of a response to a task-based fMRI paradigm, a task-based EEG paradigm, or both" (v2 L365).
  - A paragraph on roles, including "[initials of one author] carried out the data analyses and had no role in data collection" (v1 L646). Version 2 has in its place "All the authors vouch for the accuracy and completeness of the data." (v2 L357).
  - "we analyzed the best performance from each modality and are unable to determine the number of assessments that were excluded due to poor performance" (v1 L672). Version 2 drops the last four words (v2 L392).
- **Statements that are the same in substance.** Healthy participants: "5 - 16 healthy participants, 70-100%" (v1 L650) against "5 to 16 healthy participants, of whom 70 to 100%" (v2 L361). Blinding of CRS-R examiners (v1 L649; v2 L360). "Confidence intervals are not adjusted for multiplicity and cannot be used in place of hypothesis testing." (v1 L656; v2 L369 in other words). "one in three" in the abstract conclusion (v1 L578; v2 L294). "5-10 percent higher" (v1 L670) against "5 to 10 percentage points higher" (v2 L388). "prospective cohort study" appears in both abstracts.
- **Only in version 2.** The typing error "task-basked" (v2 L362). The citation of a Figure S6 (T6).
- **References.** Both lists have 37 entries. 29 are the same work at the same number. Entries 20 to 26 are the same seven works in a different order. Entry 29 is a different work (T8) (`work/addendum/compare_reference_lists_output.txt`).
- **Supplement.** Version 1 names `EMS197475-supplement-supplement.pdf`, which I have. Version 2 names `NIHMS2018757-supplement-Supplemental_Appendix.pdf`, which I do not have. So I can compare the two versions of the article text and not the two versions of the supplement.

### A4.5 The first report's fifteen discrepancies, revisited

Numbers are those of the table in the first report's section 3.7.

| First-report item | Status now |
|---|---|
| 1 Interquartile range in text against table | Stands. Version 1 adds a third value (D12) |
| 2 "one in three" for 38.4% | Stands. Already present in version 1 (v1 L578) |
| 3 Two wordings for repeated assessments | Stands and grows. The supplement adds "first assessment" (T5; section A5.3) |
| 4 "prospective cohort study" | Stands, with one addition. Figure S1 says "Each site enrolled all participants prospectively" (Supp p3) and labels 245 of 353 as convenience enrolment. There is still no follow-up and the pooled sample is a database assembled across earlier studies |
| 5 Intervals mentioned and none printed | Resolved. The intervals are in Tables S6, S7, S10 and S11 |
| 6 "25% of the participants" with a loose denominator | Stands |
| 7 "10 to 20%" against "5 to 10 percentage points higher" | Stands. Present in version 1 as "5-10 percent" |
| 8 Healthy participants "70 to 100%" against 68.8% | Stands. Same wording in version 1 |
| 9 Age at injury called age | Stands |
| 10 "36 with the use of both techniques" | Stands. Table S11b now shows directly that 5 of the 36 were positive on both |
| 11 References for "minimizes the risk of spurious responses" | Applies to version 2 only for the EEG reanalysis, since version 1 cites a different work as reference 29 (T8). The point about the fMRI reference is unchanged |
| 12 EEG method tested in healthy participants includes the challenged 2011 Lancet study | Partly resolved and more serious. Table S2 gives that study as the EEG method reference for Cambridge and for Liege. Figure S1 places 35 participants from it in the sample (section A5.6). Which analysis was applied to them is NR |
| 13 "task-basked" | Stands for version 2. Not in version 1 |
| 14 Grant period against data period | Stands. Version 1 adds two more dates: the initial phase was planned "in 2008" and site investigators served "from 2011 to 2023" (v1 L646), while data are said to run from 2006. Recorded for completeness |
| 15 Europe PMC index differences | Stands. Not affected |

## A5. Validity revisited (step 4)

Calculations in this section are in `work/addendum/validity_addendum.py` (output `work/addendum/validity_addendum_output.txt`, sections 1 to 12), `work/addendum/validity_extra.py` (output `work/addendum/validity_extra_output.txt`, sections 1 to 6) and `work/addendum/supp_term_counts.py` (output `work/addendum/supp_term_counts_output.txt`).

### A5.1 Thresholds and error control: what the supplement actually says

- [C] The supplement gives no threshold, no significance level, no number of permutations, no false-positive rate and no correction rule. The strings "threshold", "cutoff", "cut-point", "p value", "alpha", "permutation", "false", "specific", "sensitiv", "bonferroni", "false discovery", "corrected" and "correction" each occur zero times in its 21 pages.
- [S] What it does say about analysis is two sentences in footnotes: "All sites used a 3T MRI scanner and a region of interest (ROI) approach for data analysis." and "EEG analytic approaches varied (see Table S2)" (Supp p11, Table S3, footnotes b and c).
- [S] Table S2 is a list of twelve method papers by site. Its note says they "include the methodologic details for functional magnetic resonance imaging (fMRI) and electroencephalography (EEG) acquisitions and interpretations used to determine our findings" (Supp p10).
- [S] Table S3 lists between one and four paradigms per technique per site: six in all at Weill Cornell and at Liege, five at Cambridge, two at Massachusetts General, one at Columbia and one at Paris (Supp p11).
- [S] Version 1 of the main text states the rule for combining paradigms in plain words: the finding is defined "in the setting of a positive response to at least one task-based fMRI and/or EEG paradigm" (v1 L654). Version 1 also has the same assertion as version 2 about within-analysis control: "fMRI data used established statistical cut-points and cluster-correction for multiple comparisons" and EEG "corrected for multiple comparisons" for one of two approaches (v1 L650).
- [C] So the decision rule is now documented: a positive on any paradigm of either technique counts. No file describes a correction across paradigms or across techniques.
- [S2] Three of the method or cohort papers behind Table S2 and Figure S1 are open to me in full or as abstracts. They show what "established statistical cut-points" meant in those papers:
  - Clin Neurophysiol 2011 (Weill Cornell EEG): "with a cutoff of p≤0.05 by jackknife method" (PMC3162107, L223). It defines two outcome measures and says of the first: "Considered in isolation, outcome measure 1 was subject to false positive results as there was no correction for multiple comparisons." (L228). The second required a difference that "remained significant after FDR correction (0.05) for all frequencies and channels tested" (L229).
  - Brain 2018 (Weill Cornell EEG), abstract: "Two Group Test, P ≤ 0.05, with false discovery rate correction" (PMID 29562312, `work/validation_abstracts.txt` L26).
  - Lancet Neurol 2022 (source of 27 Columbia participants according to Figure S1): a patient counted when the response was "detected on at least one recording", with "significance of the AUC determined by a one-tailed permutation test (after random shuffling with 500 training and evaluation repetitions, significance set at greater than 0.5), and accounting for multiple recordings in a patient (Benjamini–Hochberg false-discovery-rate method)" (PMC9476646, L300).
- [C] These passages describe control at a nominal 0.05 inside one analysis. None reports a false-positive rate measured in patients under a site's whole decision rule. Which of a paper's outcome measures a site applied to the pooled sample is NR.
- [S] Both versions say that the confidence intervals "cannot be used in place of hypothesis testing" (v1 L656; v2 L369). The supplement reports no test.

**Change to the first report.** Its section 4.1 said that thresholds "would have to come from the supplement or from the cited method papers". [C] They are not in the supplement. They exist only inside the method papers, differ by site and are not restated for the pooled analysis. The first report's judgment that error control is "asserted and not shown" stands and is now firmer, because the place where it could have been shown has been read.

### A5.2 Healthy controls and negative controls

- [C] The supplement contains no control data of any kind. "healthy" and "control" occur zero times. Table S1 (Supp p8) is a conceptual comparison of bedside and task-based command-following and holds no data.
- [S] Version 1 has the same sentence as version 2 on healthy participants, citing the same works (v1 L650; v1 references 24 and 25 at L734 to L735 are version 2's references 25 and 26).
- [C] No file reports a negative-control condition: recordings without a task, sham instructions or task labels permuted under the whole decision rule.
- [C] The supplement does add a positive-control reading for each technique, because it gives results per technique in people who follow commands at the bedside (Table R1 and R2): fMRI was positive in 26 of 75 (34.7%, 95% score interval 24.9 to 45.9) and EEG in 23 of 80 (28.75%, 20.0 to 39.5). Among the 43 tested with both, 25 (58.1%) were positive on at least one and 6 (14.0%) on both. So fMRI missed 65% and EEG missed 71% of people known to be able to follow commands. The two together missed 42% of those tested with both.

The first report's section 4.2 stands without change.

### A5.3 Repeated assessments

Four descriptions now exist. I quote them side by side.

| # | Source | Wording |
|---|---|---|
| a | Supp p11, Table S3, footnotes b and c | "When multiple fMRI assessments were available, we analyzed the first assessment." "When multiple EEG assessments were available, we analyzed the first assessment." |
| b | v1 L651; v2 L362 | "If participants were tested across multiple days with either fMRI or EEG, we included only the best performance on the first day in our analyses." (v1). "our analyses included only the best response on the first day" (v2) |
| c | v1 L672; v2 L392 | "we analyzed the best performance from each modality and are unable to determine the number of assessments that were excluded due to poor performance" (v1). "we analyzed the best score on the CRS-R and the best response on each imaging technique, and we are unable to determine the number of assessments that were excluded" (v2) |
| d | Supp p12, Table S4, note | "When multiple Coma Recovery Scale-Revised (CRS-R) assessments were available, we used the CRS-R corresponding to the highest level of consciousness documented within 7 days of fMRI and EEG." |

- [C] Wordings a and b can be made to agree if "assessment" means a day and several paradigms or runs on that day were reduced to the best one. Wording c cannot be made to agree with a: "first" and "best" are different rules. The phrase "excluded due to poor performance" describes selection that depends on the result.
- [C] The difference matters for error control. Taking the first of several assessments leaves the false-positive probability of one assessment unchanged. Taking the best of several raises it.
- [S] The authors state that they cannot say how many assessments were set aside (v1 L672; v2 L392). [S] Both versions list the number of sessions attempted and the number with and without a response as database variables (v1 L651; v2 L362). [C] Neither the main text nor the supplement reports them.
- [C] Wording d confirms the first report's reading of the bedside rule: the best CRS-R within 7 days was used. That moves participants out of the no-observable-response group and works against inflating that group.

**Change to the first report.** Its section 3.7 item 3 and section 4.3 stand. The supplement does not resolve the conflict. It adds a third imaging rule.

### A5.4 Kappa: recomputed, compared with the reported values and with the earlier enumeration

[C] Kappa and its large-sample 95% interval recomputed from the printed cells (`work/addendum/supp_checks_output.txt` blocks D and E).

| Table | Cells (neither, second only, first only, both) | Printed kappa (interval) | Recomputed kappa (interval) | First report |
|---|---|---|---|---|
| S10a CRS-R by either technique, N=353 | 181, 60, 69, 43 | 0.14 (0.03, 0.25) | 0.138 (0.031 to 0.245) | Computed 0.138 from the main text. Confirmed |
| S10b CRS-R by fMRI, N=215 | 103, 37, 49, 26 | 0.09 (-0.05, 0.22) | 0.086 (-0.049 to 0.221) | Could not compute. Assumed that "0.09 to 0.15" were per-technique values. Confirmed |
| S10c CRS-R by EEG, N=260 | 152, 28, 57, 23 | 0.15 (.02, 0.27) | 0.147 (0.023 to 0.271) | As above. Confirmed |
| S11a fMRI by EEG, all, N=122 | 61, 19, 31, 11 | 0.03 (-0.15, 0.20) | 0.026 (-0.148 to 0.200) | Bound: at most 12 positive on both. Actual 11 |
| S11b fMRI by EEG, no observable response, N=79 | 43, 10, 21, 5 | 0.02 (-0.20, 0.21) | 0.004 (-0.203 to 0.211) | Bound: at most 6 positive on both. Actual 5 |
| S11c fMRI by EEG, observable response, N=43 | 18, 9, 10, 6 | 0.04 (-0.26, 0.34) | 0.042 (-0.258 to 0.342) | Bound: at most 6 positive on both. Actual 6 |

- [C] Five of six printed kappas and all six printed intervals reproduce. The printed 0.02 for Table S11b does not (D3).
- [C] The first report's enumeration listed every table that would give a kappa between 0.015 and 0.045 (`work/kappa_enumeration_output.txt` part 1). The true tables for S11a and S11c are in that list. The true table for S11b is not, because its kappa is 0.004. The bound drawn from the list still holds for it (5 is not more than 6). So the bound was right and one of its premises (the printed value) was slightly wrong.
- [C] The first report's reading of what the kappas were computed over was correct in every respect: per technique for CRS-R against imaging and within the both-technique subgroup for fMRI against EEG.
- [C] Number positive on both against the number expected if the two results were unrelated: 5 against 4.94 without an observable response; 6 against 5.58 with one; 11 against 10.33 overall. Odds ratios 1.02 (0.31 to 3.38), 1.20 (0.33 to 4.36) and 1.14 (0.48 to 2.69). The first report's figure of 5.4 expected in each group came from assuming equal rates for the two techniques. With the real rates it is 4.94 and 5.58.
- [C] Of the 36 dual-tested positives without an observable response, 31 (86%) were positive on one technique and negative on the other. The first report said "at least 30".

### A5.5 What the paired table can and cannot say about specificity

**What each of the 60 rests on.** [C] From main Table 2 and Table S11b:

| Evidence behind the positive classification | Participants |
|---|---|
| fMRI positive, EEG not done | 11 |
| EEG positive, fMRI not done | 13 |
| fMRI positive, EEG negative | 21 |
| EEG positive, fMRI negative | 10 |
| fMRI positive and EEG positive | 5 |
| **All** | **60** |

So 24 of the 60 had no second technique, 31 were contradicted by the second technique and 5 were confirmed by it.

**A two-class model with the real marginal rates.** [C] Suppose a share of the 79 dual-tested participants can follow commands and the two techniques err independently given that status (`work/addendum/validity_addendum_output.txt` section 4).

- With perfectly specific tests the share able cannot be below 36/79 = 0.456. The expected number positive on both is 10.8 at a share of 0.456, 9.9 at 0.5, 8.2 at 0.6, 6.2 at 0.8 and 4.9 at 1.0. The observed number is 5. The probability of 5 or fewer is 0.03 at a share of 0.456, 0.06 at 0.5 and 0.16 at 0.6. So under perfect specificity the data sit best with nearly everyone able and each technique catching about a third and a fifth of them. A share near one half is disfavoured and not excluded.
- With sensitivities set to the values seen in bedside command-followers (0.372 and 0.349), every share from 0 to 0.54 predicts between 4.9 and 5.6 double positives. The case in which nobody is able and every positive is false predicts the same paired table as the case in which half are able.
- [C] The independence assumption is itself open. If capacity fluctuates between the two test occasions, results would agree less than the model says.

**Change to the first report.** Its section 4.5 gave model kappas of "0.95 at 46% able, 0.29 at 60% able" and judged that the agreement data "rule out the reading 'specific tests detecting a minority who are covertly able'". Both statements were too strong. The model values came from assuming equal sensitivity for the two techniques. With the real marginal rates the model kappas are 0.38 and 0.21. The tail probabilities are 0.03 to 0.06 for a share near one half. The correct wording is that the paired data count against that reading and do not rule it out. The three readings the first report listed as remaining (most able with low sensitivity, many false positives, fluctuation) all remain.

**Each technique against the bedside group.** [C] From Tables S8 to S10 (`work/addendum/validity_addendum_output.txt` section 1):

| Technique | No observable response | Observable response | Difference in points (95% interval) | Exact-test P |
|---|---|---|---|---|
| fMRI | 37/140 = 26.4% | 26/75 = 34.7% | -8.2 (-21.3 to 4.8) | 0.21 |
| EEG | 28/180 = 15.6% | 23/80 = 28.75% | -13.2 (-24.4 to -2.0) | 0.018 |
| Either (main text) | 60/241 = 24.9% | 43/112 = 38.4% | -13.5 | 0.009 (first report) |

- [C] On fMRI the two behavioural groups are not clearly distinguished. The published contrast between the groups is carried mostly by EEG.
- [C] The EEG contrast is the one most exposed to site mixing (section A5.7). If Columbia and Paris ran EEG only, as Table S3 suggests, these two low-rate sites supplied 82 of the 180 EEG-tested participants without an observable response and 11 of the 80 with one.
- [C] The ratio of the two rates, read as the share able if positives are specific and sensitivity equals that in bedside command-followers, is 0.76 (0.50 to 1.16) for fMRI and 0.54 (0.33 to 0.88) for EEG. The first report's figure for either technique (0.65, about two thirds) stands as arithmetic. Its interval is 0.47 to 0.89.
- [C] The same technique gave a higher rate in dual-tested than in single-tested participants without an observable response: fMRI 26/79 = 32.9% against 11/61 = 18.0% (P = 0.055); EEG 15/79 = 19.0% against 13/101 = 12.9% (P = 0.30). In the dual-tested the either-positive rate equals what two independent results at those rates predict (45.6% predicted, 45.6% observed). So the first report's observation in its section 4.4, that the both-technique rate exceeded two independent chances at the single-technique rates, is explained: participants who got both techniques had higher rates on each technique, which points to site or case mix and not to an interaction between techniques.

### A5.6 The challenged EEG method and the participants taken from the studies that used it

- [S] Table S2 gives the 2011 Lancet study (supplementary reference 11) as the only EEG method reference for Cambridge and as one of three EEG method references for Liege (Supp p10).
- [S] Figure S1 attributes 9 Cambridge participants and 2 + 24 Liege participants to that study. It attributes 7 Cambridge participants to a 2012 Neurology study by the same group (Supp p3; supplementary references 11 and 12, Supp p20). [C] That is 35 + 7 = 42 of 353 (11.9%).
- [S2] The 2013 reanalysis concluded: "we found that the method of [the original authors] is not valid because the patient data do not meet the assumptions of their statistical model." and "when these factors are taken into account, there is no statistical evidence for task performance in patients". It adds: "These findings cast doubt about conclusions drawn from this method, both in [the 2011 study], and a more recent study" (PMC3641526, L181). The "more recent study" is the 2012 Neurology study (PMC3641526, L206). After correction for multiple comparisons "normals remained significant but none of the patients were significant at p≤0·05" (L179).
- [S] The consortium knew of the reanalysis: Table S2 lists it among the Weill Cornell EEG method references (Supp p9) and version 2 cites it as reference 29.
- [C] Whether the EEG results of those 42 participants entered the pooled analysis as originally published or after reanalysis is NR. How many of them were classified positive is NR.
- [C] Upper limit of the exposure. Cambridge and Liege supplied 122 of the 241 participants without an observable response and 38 of the 60 positives (Table S7). Of the 60, 23 rest on EEG alone. If Columbia and Paris ran EEG only, 7 of those 23 are theirs and 16 belong to the four other sites. So between 0 and 16 of the 60 rest solely on an EEG result from Cambridge or Liege. Without those 16 the rate would be 44 of 241 (18.3%, 95% score interval 13.9 to 23.6).
- [C] D19: the 35 participants attributed to the 2011 Lancet study exceed the 16 patients that study's abstract reports.

**Change to the first report.** Item 12 of its section 3.7 asked whether any site used the challenged method and marked the answer NR-S. [S] The answer is that the supplement names it as the EEG method reference for two sites that together supplied about half of the group and almost two thirds of the positives. [J] This does not show that any positive in the pooled sample is false. It shows that for up to 16 of the 60 the cited method is one that a published reanalysis, cited by the authors themselves, found unable to support positive results in patients. The supplement does not say what was done about it.

### A5.7 Sites: heterogeneity and entanglement with bedside group, technique and enrolment

[S] Counts in Table R6. [C] Calculations:

- **Heterogeneity.** The six site rates differ by more than sampling allows: homogeneity chi-square 24.85 on 5 degrees of freedom, P = 0.00015. Without Paris it is 9.47 on 4, P = 0.050. Leaving out one site at a time moves the pooled rate between 19.9% (without Cambridge) and 29.8% (without Paris). Cambridge alone supplied 26 of the 60.
- **Two kinds of site.** Columbia and Paris enrolled consecutively and list one EEG paradigm and no fMRI. Their combined rate is 7 of 82 (8.5%, 4.2 to 16.6). The other four sites have a combined rate of 53 of 159 (33.3%, 26.5 to 41.0). The ratio is 3.9 (1.9 to 8.2).
- **Site and bedside group are entangled.** Columbia and Paris supplied 82 of the 241 participants without an observable response (34.0%) and 11 of the 112 with one (9.8%). Columbia supplied no participant with an observable response. So the pooled comparison of one in four with one in three compares groups drawn from different site mixes.
- **The comparison inside the four dual-technique sites.** Without an observable response: 53 of 159 (33.3%). With one: between 32 of 101 (31.7%) and 43 of 101 (42.6%), because positives among the 11 Paris participants with an observable response are NR and could be anything from 0 to 11. For EEG alone: 21 of 98 (21.4%) against a value between 12 of 69 (17.4%) and 23 of 69 (33.3%). [C] The pooled difference is 13.5 points (38.4% against 24.9%). Inside these four sites it lies between -1.7 and +9.2 points (from unrounded rates). So at least 4.3 of the 13.5 points come from site mix. The whole difference may. The published tables cannot say more.
- **Site and technique are entangled.** If Columbia and Paris ran EEG only, then of the 162 single-technique participants without an observable response 82 came from those two sites. The single-technique rate at the four other sites is 17 of 80 (21.2%), not the 14.8% that the first report quoted for all single-technique participants. EEG-only participants had a rate of 7 of 82 at the two EEG sites and 6 of 19 at the four others.
- **Site and time since injury are entangled.** The blocks that Figure S1 labels acute sum to 90, the number assessed within 28 days. Columbia supplied 39 of them, all without an observable response. Among early participants without an observable response the rate is 6 of 39 at Columbia and 6 of 33 elsewhere. The early against late contrast of the first report (12/72 against 48/169, P = 0.07) becomes 6/33 against 48/169 (P = 0.29) when Columbia is set aside.
- **Site and prior publication.** Share of each site's participants that Figure S1 attributes to earlier publications: Weill Cornell 48 of 49, Columbia 28 of 39, Massachusetts General 21 of 27, Cambridge 61 of 100, Liege 65 of 84, Paris 0 of 54. The one site with no previously published participant has the lowest rate. [J] That pattern is what selective earlier publication of cases with the finding would produce. It is also what a difference in case mix or in pipeline would produce. Six sites cannot separate these.
- **Number of paradigms and rate.** Paradigms listed per site (6, 1, 2, 5, 6, 1) against site rates (45%, 15%, 33%, 37%, 23%, 2%): rank correlation 0.74 across six sites. [J] Descriptive only. More paradigms give more chances to detect a real response and more chances for a false one.
- **What one site shows about false positives.** A site's false positives cannot outnumber its positives. Paris had 1 positive in 43 consecutive participants, so the per-participant false-positive probability of the Paris rule in that population has a 95% upper limit of about 12%. For Columbia the limit is about 30%, for Liege 37%, for Cambridge 49%, for Massachusetts General 60% and for Weill Cornell 67%. These are ceilings and say nothing about where below the ceiling the truth lies.
- [S2] The method reference for both Columbia and Paris EEG is the 2019 study in N Engl J Med (Supp p9 to p10), whose abstract reports the finding in "16 of 104 unresponsive patients (15%)" (PMID 31242361, `work/validation_abstracts.txt` L21). [C] The same referenced method gave 6 of 39 at Columbia and 1 of 43 at Paris (P = 0.049).
- [S2] The 2022 Columbia cohort paper included 193 patients (PMC9476646, L319). [S] Figure S1 attributes 27 Columbia participants to it. [C] So 14% of that consecutive cohort is in the pooled sample. The rule that selected them is not given in the supplement. The main text requires a CRS-R within 7 days of the imaging. The same number, 27, happens to be that paper's count of patients with the finding (L214). Table S7 has 6 positives among all 39 Columbia participants, so at most 6 of the 27 are counted positive here. I draw nothing further from the coincidence.

### A5.8 Chance counts with the paradigm lists

[C] The first report computed that 15.8 of the 241 would be positive by chance if each technique had a 5% false-positive probability per participant and no participant could follow commands. It also showed how the number grows if several uncorrected tasks are run. The supplement gives the paradigm lists, so a site-specific ceiling can be computed (`work/addendum/validity_addendum_output.txt` sections 7 and 12). Assumptions for illustration only: every participant at a site received every paradigm listed for that site, each paradigm is an independent test at the stated probability and nothing corrects across paradigms.

| False-positive probability per paradigm | Expected chance positives of 241, one paradigm each | Expected chance positives of 241, all listed paradigms | Observed |
|---|---|---|---|
| 0.05 | 12.1 | 41.0 | 60 |
| 0.01 | 2.4 | 8.9 | 60 |

- At 0.05 with all listed paradigms the site ceilings are 5.8 for Weill Cornell (observed 10), 2.0 for Columbia (6), 1.5 for Massachusetts General (5), 15.8 for Cambridge (26), 13.8 for Liege (12) and 2.2 for Paris (1).
- For the four dual-technique sites together the ceiling is 36.9 (standard deviation 5.3) against 53 observed. The ceiling reaches 55 if the probability per paradigm is 0.08 instead of 0.05.
- [C] So the observed count is above even the worst case at a true 5% per paradigm, by a margin that an error rate of 8% per paradigm would remove. If the pipelines hold their nominal rates in patient recordings, chance alone does not produce 60. Whether they hold them is the open question. For one EEG method a published reanalysis says they did not (section A5.6).

The first report's conclusion in section 4.1 stands. The supplement narrows the worst case from an unknown number of tasks to at most six paradigms at two sites. It does not supply the measured rate.

### A5.9 CRS-R total score

[C] From Table R7 (`work/addendum/validity_addendum_output.txt` section 8; `work/addendum/validity_extra_output.txt` section 4):

- Without an observable response the positive rate does not rise steadily with the CRS-R total. It is 25% at a score of 0, 9% at 1, 40% at 3, 10% at 5, 13% at 6, 26% at 7, 43% at 9 and 20% at 13. A trend test over scores 0 to 13 gives z = 1.56, P = 0.12. Scores 7 to 13 against 0 to 6: 38/122 (31.1%) against 22/119 (18.5%), P = 0.026.
- [S] The legend of Figure S4 says the finding "is most common in participants with CRS-R total score in the 7-10 range" (Supp p6). [C] That is true by count (31 of 60). Those scores also hold 99 of the 241 participants. The rate there is 31.3% against 20.4% at other scores (P = 0.07).
- With an observable response the rate is 26/64 (40.6%) at scores 14 to 23 and 17/48 (35.4%) at scores 5 to 13 (P = 0.70). Among people who can follow commands the imaging result does not track the bedside score.
- At the same scores (5 to 13) the rate is 45/181 (24.9%) without and 17/48 (35.4%) with an observable response (P = 0.15).
- [J] Table S6 adds a weak and non-monotonic relation between bedside score and imaging result. It neither strengthens nor removes the gradient across the four bedside categories that the first report relied on. CRS-R score by site is NR, so the same entanglement with site applies.

### A5.10 Revised judgment on validity

[J] With the supplement read, the position is as follows.

1. Error control for an individual result remains undocumented in the article and its supplement. The supplement points to twelve method papers and gives no parameter.
2. The decision rule is confirmed: at least one positive paradigm on either technique, with up to six paradigms at a site and an unresolved choice between "first" and "best" assessment.
3. There are no false-positive data. The only empirical handle is indirect: one consecutive site with 1 positive in 43.
4. Cross-technique confirmation is nearly absent: 5 of the 60 were positive on both techniques, the number two unrelated tests would give.
5. The pooled rate mixes two kinds of site that differ by a factor of about four. Site is entangled with bedside group, technique, time since injury and prior publication. The pooled 25% is not an estimate for any defined population. This was the first report's view and it is now shown with counts.
6. The support that the first report drew from gradients across bedside level is weaker than stated there, because the group contrast may shrink to nothing inside the four sites that produced 53 of the 60 positives. The contrast by etiology was not re-examined by site because etiology by site is NR.
7. What still counts for a real signal: the count exceeds a worst-case chance ceiling at nominal error rates; positives are concentrated where more capable patients would be expected (chronic, referred, traumatic injury); and bedside command-followers test positive more often on EEG. Each of these has a rival explanation in site differences.
8. One EEG method named for two sites was found invalid for patient data in a reanalysis that the authors cite. Up to 16 of the 60 could rest on it.

## A6. The first report, statement by statement: what stands, what changes, what was wrong (step 5)

Section numbers in the left column are those of `report.md`. "Wrong" means that the statement as written was false or claimed more than was justified. "Changes" means that it was correct on what was then available and that the supplement or version 1 alters, completes or weakens it. "Stands" means that the new material confirms it or leaves it untouched.

### A6.1 Wrong

| # | First-report statement | Where | What is wrong |
|---|---|---|---|
| W1 | The Supplementary Appendix "could not be obtained by any permitted route" | Summary item 1; section 8 row 1; section 2.4 | False. A permitted route existed (the PMC open-data mirror) and I had not tried it. The statement should have said that it was not obtained by any route I tried. The same applies to the rows of section 8 for the article PDF, the Figure 1 image and version 1 |
| W2 | Per-technique results by bedside category, per-task results, thresholds and the number of tasks and sessions "are all placed in the unavailable supplement"; cells marked NR-S | Summary item 3; sections 3.3, 3.4 (table X3 and its closing sentence), 3.6, 4.1, 4.7 | Partly false. The label NR-S asserted that the numbers were in the supplement. For five kinds of number that was an assumption and it was wrong: technique by four-level category, per-task results, thresholds, corrections and counts of tasks or sessions are in no file. The closing sentence of X3, that the main text "places these breakdowns in Tables S8 and S9", holds for the two-level rows only. The label was right for site counts (Table S7), two-level technique results (Tables S8 to S11), the paradigm list per site (Table S3) and the timing figure (Figure S3) |
| W3 | "If the tests were perfectly specific and only about half of this subgroup could follow commands, positives would cluster in the able half and kappa would be high (0.95 at 46% able, 0.29 at 60% able)" | Section 4.5 | The two values came from a model with equal sensitivity for both techniques, fitted only to the share positive on either. That assumption was not stated as a limitation and it does not hold: the marginal rates are 32.9% and 19.0%. With the real rates the model gives 0.38 and 0.21 |
| W4 | "The agreement data rule out the reading 'specific tests detecting a minority who are covertly able'" | Section 4.5, judgment | Too strong. Under perfect specificity a share able near one half gives 5 or fewer double positives with probability 0.03 to 0.06. The data count against that reading. They do not rule it out. The corresponding sentence in section 4.8 ("count against a clean E1 with a specific test and a minority of able participants") was worded correctly |
| W5 | The supplement's per-site table and the fMRI-by-EEG tables "would complete table X3 and would show whether the gradients of section 3.5 survive within sites" | Section 7, second choice | Wrong on both counts. They complete only the two-level rows of X3. They do not show whether the gradients survive within sites, because no table crosses site with bedside category, technique or etiology. The last sentence of that paragraph ("They would not settle specificity") was right |
| W6 | "Figures S1 to S6" as the content of the supplement | Summary item 1; section 8 | Taken from the version 2 text. The only supplement I have now read has Figures S1 to S5. Whether a sixth figure exists in another version is not verified |

### A6.2 Changes

| # | First-report statement | Where | What changes |
|---|---|---|---|
| C1 | Table X3: technique results unknown, with bounds | Section 3.4 | The two-level rows are now filled: fMRI positive 37 and 26; EEG positive 28 and 23; positive on both 5 and 6. All inside the stated bounds. The four-level rows stay empty and are now NR, not NR-S |
| C2 | Kappa ranges cannot be reproduced; only the pooled 0.138 | Section 3.6 row 1; section 8 | Reproduced, except the printed 0.02 for Table S11b, which should be 0.00 (D3, D4) |
| C3 | At most 6 positive on both; at least 30 of the 36 positive on one technique only; 5.4 expected under independence | Summary item 7; section 4.5 | Actual: 5 on both; 31 of 36 on one only; expected 4.94 (and 5.58 in the other group). The bound holds. The premise that the printed kappa was accurate did not hold for this table |
| C4 | Which six units are the sites "is not verified"; pipelines by site not verified | Section 3.1; section 8 | Verified: two New York centres, Boston, Cambridge, Liege and Paris (Figure S1, Table S3). Lowest rate Paris, highest Weill Cornell (Table S7). Method references per site are now known. Parameters are not |
| C5 | Site range "2 to 45%" cannot be reproduced | Section 3.6; section 4.6 | Reproduced from Table S7: 1/43 and 10/22 |
| C6 | "Had everyone been tested once at the single-technique rate the figure would be 14.8%, which is inside the '10 to 20%'" of earlier studies | Sections 4.4 and 4.7 | The arithmetic stands (24/162). The inference is not robust. About half of the single-technique participants came from the two low-rate EEG sites. At the four other sites the single-technique rate is 17/80 = 21.2% |
| C7 | The both-technique rate exceeds two independent chances at the single-technique rates, so those participants "differ in some further way" | Section 4.4 | Stands and is now explained: dual-tested participants had higher rates on each technique separately. Within the dual-tested the either-positive rate is exactly what two independent results predict (section A5.5) |
| C8 | Earlier studies "contributed about half of the same people" (170 of 353 from a later meta-analysis) | Section 4.6, selection; section 4.7 | The quoted source was reported correctly but measures something else (participants whose individual data sat in that meta-analysis). Figure S1 gives 223 or 224 previously published (63%). Version 1 of the text says 232 (66%). The phrase "about half" becomes about two thirds |
| C9 | "The body says nothing about sedation" | Section 4.6, bedside classification | True of the body. The supplement says that at sites enrolling acutely "patients with deep sedation were excluded" (Supp p11, Table S3, footnote a). Lighter sedation, hearing and language impairment are still not addressed |
| C10 | For "roughly 30%" the bedside category and the imaging were more than a day apart | Section 3.2 | Figure S3, read by eye: about 30% for fMRI and about 20% for EEG. No counts are printed |
| C11 | "moderate support" for the existence of task-related responses, coming "less from the count of 60 than from the gradients"; conditional on the gradients not being produced by site, "which Table S7 might settle" | Section 6.1, judgment on existence; summary item 10; section 6.6 row 1 | Table S7 does not settle it. It shows that the condition is in doubt: site is strongly entangled with bedside group. Inside the four sites that produced 53 of the 60 positives the contrast between the two bedside groups may be absent (section A5.7). I now rate the support from gradients as weak for bedside level and untested by site for etiology. The overall support for existence I now call modest where I wrote moderate. It rests more than before on the count exceeding a worst-case chance ceiling at nominal error rates |
| C12 | Pattern table: a rate rising with bedside level is "not expected" under statistical false positives "unless site or technique mix differs by level"; a higher rate in visible command-followers within each technique is "not expected" under false positives | Section 4.8 | The "unless" is now known to apply: site mix differs sharply between the bedside groups. Within fMRI the difference between groups is small and uncertain (26.4% against 34.7%, P = 0.21). So these two rows no longer count clearly against false positives as an explanation |
| C13 | Whether any site used the EEG method that a reanalysis found invalid: not verified | Section 3.7 item 12; section 8 | Table S2 names that study as the EEG method reference for Cambridge and Liege. Figure S1 attributes 35 participants to it and 7 to the companion study. What was done about the reanalysis is NR (section A5.6) |
| C14 | The main text "does not say whether that cohort is part of the 353" (the New York acute-care EEG cohort) | Section 4.1 | Figure S1 attributes 27 of the 39 Columbia participants to that cohort |
| C15 | Confidence intervals are mentioned and none is printed | Section 3.7 item 5; section 8 | They are in Tables S6, S7, S10 and S11. Two are wrong (D5, D7) |
| C16 | Discrepancy 11 (references behind "minimizes the risk of spurious responses") | Section 3.7 item 11 | Holds for version 2. Version 1 cites a different work as reference 29 (T8) |
| C17 | Version 1 not retrieved; differences between versions not verified; Figure 1 image and article PDF not obtained | Sections 2.2, 2.4, 3.2 and 8 | All obtained for version 1 and compared (section A4.4). Version 1 is the unedited manuscript and is open access under CC BY. Version 2 is the edited text. The Figure 1 image carries one percentage that does not reproduce (D10) |
| C18 | Time since injury is "tangled with site" | Section 4.6 | Now shown with counts: Columbia supplies 39 of the 72 early participants without an observable response. Without Columbia the early against late contrast is 6/33 against 48/169 (P = 0.29) |
| C19 | The acute rate "12/72 = 16.7%" as the relevant figure for patients for whom treatment withdrawal is considered | Section 6.4 | The arithmetic stands. More than half of those 72 are from one site |
| C20 | "Prospective cohort study" overstates the design | Sections 3.1 and 3.7 item 4 | Stands in substance. One qualification: the supplement says each site enrolled its participants prospectively (Supp p3). The pooled analysis is still a cross-sectional database study without follow-up. 245 of 353 were convenience enrolments |

### A6.3 Stands

| # | First-report statement | Where | Why it stands |
|---|---|---|---|
| S1 | Every count and percentage in Tables 1 to 3 and in the flow reproduces | Summary item 2; section 3.5 | Version 1 has the same counts. Tables S7 to S11 agree with them, with the single exception D1 |
| S2 | The main text gives no threshold, no per-participant false-positive rate and no control data on false positives | Summary item 5; sections 4.1 and 4.2 | The supplement gives none either |
| S3 | The decision rule stacks "any of" steps without a stated correction across them | Section 4.1 | Version 1 states the any-paradigm rule outright (v1 L654). No correction across paradigms or techniques is described anywhere |
| S4 | Chance arithmetic: 15.8 expected at 5% per technique; growth with uncorrected tasks; all 60 at about 20% | Summary item 6; section 4.1 | Unchanged. Now bounded by the paradigm lists: at most 41.0 at 5% per paradigm (section A5.8) |
| S5 | The article's two interpretive claims imply that about two thirds of the bedside-unresponsive participants could follow commands | Summary item 6; section 6.1 | Arithmetic unchanged (0.65, interval 0.47 to 0.89). By technique it is 0.76 for fMRI and 0.54 for EEG |
| S6 | Healthy-participant data speak to misses only; control groups of 5 to 16 cannot bound a false-positive rate | Section 4.2 | No new control data |
| S7 | Agreement between the two techniques is what two unrelated tests would give | Summary item 7; section 4.5 | Confirmed directly by Table S11 in both bedside groups |
| S8 | In bedside command-followers the two techniques also agree no better than chance, so low agreement can come from low sensitivity alone | Section 4.5 | Confirmed: 6 of 43 positive on both against 5.58 expected |
| S9 | The pattern fits added sensitivity and added false positives equally; the data contain no participant known to be unable to follow commands | Section 4.4 | Unchanged |
| S10 | A pooled percentage across sites from 2% to 45% is a weighted average and not an estimate for a defined population | Section 4.6; summary item 8 | Confirmed and sharpened (section A5.7) |
| S11 | 32 of the 60 were MCS-minus; 28 of 140 in coma or vegetative state | Summary item 8; section 6.1 | Same counts in Table S8 |
| S12 | Trauma against cardiac arrest gradient in both bedside groups | Section 4.6 | Same counts in Tables S8 and S9. Not re-examined by site (NR) |
| S13 | Discrepancies 1 to 4, 6 to 10 and 13 to 15 of section 3.7 | Section 3.7 | See section A4.5 |
| S14 | Going from "classified as responder" to "aware" needs three untested premises; a fourth for generalising | Section 6.1 | The supplement tests none of them |
| S15 | For an individual a positive has unknown predictive value and a negative is close to uninformative | Section 6.1 | Strengthened: 65% and 71% of bedside command-followers were negative on each technique |
| S16 | Diagnosis: the two kinds of assessment disagree in both directions and the study cannot say which is right | Section 6.2 | Unchanged |
| S17 | No outcome data; nothing on prognosis, treatment withdrawal or mortality | Sections 6.3 and 6.4 | The supplement has no outcome, no treatment decision and no death ("death", "died", "mortality" and "follow-up" each occur zero times) |
| S18 | The design presupposes that awareness shows as brain activity; no bearing on consciousness at or after death | Section 6.5 | Unchanged. "brain death" occurs zero times in the supplement. Every participant was alive at assessment |
| S19 | The same standard in both directions | Section 6.6 | Rows 2 to 6 unchanged. Row 1 changes with C11 |
| S20 | What happened next: no linked correction or correspondence found in Europe PMC | Section 5 | Not re-searched. The supplement errors D1 to D3 are in the version 1 supplement; whether the publisher's supplement carries them is not verified |
| S21 | The single most informative next observation is a negative-control table | Section 7 | Unchanged in kind (section A7.3) |
| S22 | All my intervals and P values ignore clustering by site and are too narrow to an unknown degree | Section 8, last row | Still true. With the site heterogeneity now measured the caveat carries more weight |

## A7. What the full evidence does and does not establish (step 6)

### A7.1 About consciousness

**Established by the article with its supplement** ([C] from the published counts):

- In this pooled sample, under each site's own rule, 60 of 241 participants without bedside command-following were classified as responding on at least one paradigm of at least one technique. 32 of the 60 rest on fMRI alone, 23 on EEG alone and 5 on both.
- The bedside scale and the imaging classification disagree in both directions. fMRI was negative in 65% and EEG in 71% of the participants who followed commands at the bedside.
- The two techniques agree with each other no better than unrelated tests would, in both bedside groups.
- The rate differs about fourfold between the two consecutive EEG-only sites and the four other sites. Site is entangled with bedside group, technique, time since injury and prior publication.

**Not established:**

- That any particular positive is a true response to the task. No false-positive rate was measured, no threshold is given in the article or its supplement and 31 of the 36 dual-tested positives were negative on the other technique.
- How many participants were aware. That step needs the premises listed in the first report's section 6.1: no false positive, intentional compliance and awareness given compliance. None is tested.
- A prevalence for any population. The pooled 25% is a weighted average over unlike sites.
- That covert responders are rarer than overt ones in comparable settings. Inside the four dual-technique sites the two rates may be equal.
- A way to classify an individual.

**Strength, in words.** [J] The evidence gives modest support to the statement that some people without bedside command-following produce task-related brain responses. The support rests on a positive count above a worst-case chance ceiling at nominal error rates and is conditional on those nominal rates holding in patient recordings, which the article does not show and which a cited reanalysis disputes for one method. The evidence gives no usable estimate of how many such people there are and no support for reading a single positive or negative result as showing awareness or its absence. This is one step weaker than the first report's "moderate", for the reason given in C11.

### A7.2 About death

- [C] The supplement contains no outcome, no decision about life-sustaining treatment and no death. No participant is described as dead or as meeting criteria for death by any standard. Participants with chronic injury were survivors by construction.
- [J] The full evidence has no bearing, in either direction, on whether consciousness exists at or after death. It is not evidence for it and not evidence against it.
- [J] On dependence of consciousness on brain function the study presupposes what it would need to test: every positive is by construction organised brain activity without outward behaviour. The ordering by etiology remains weak circumstantial support and is, like the ordering by bedside level, not separated from site.
- [J] On mortality and on withdrawal of treatment the study is silent. It touches one premise of such decisions (that bedside unresponsiveness equals absent awareness) and supports doubt about that premise to the modest degree stated above. The rate among early participants, the group most relevant to such decisions, is 12 of 72. More than half of those 72 come from a single site.

### A7.3 The next observation

**It does not change in kind.** The single most informative next observation is still the negative-control table of the first report's section 7: each site's unchanged pipeline and unchanged decision rule applied to recordings from the same participants in which following the command is not possible, counted per site and per technique.

**Why it is still the one.** The first report named the supplement's own tables as a second choice. They have now been read. They filled the two-level rows, confirmed chance-level agreement and exposed the site structure. They did not supply a threshold, a control or a false-positive rate. So the quantity on which every reading turns is still unmeasured. The paired table cannot substitute for it (section A5.5).

**How the supplement sharpens it.**

1. The unit is now known: the table should be per site, per technique and per paradigm, with the any-paradigm rule of version 1 (v1 L654) and with the site's real rule for repeated assessments, "first" or "best", applied as it was applied to the 353.
2. Priority within the table: EEG at Cambridge and Liege, because their method reference is the one a published reanalysis found invalid for patient data and because these two sites supplied 122 of the 241 and 38 of the 60; then fMRI at the four sites, because 32 of the 60 rest on fMRI alone.
3. One existing number already hints at what the table would show for one pipeline: 1 positive in 43 consecutive participants at Paris caps that site's false-positive probability at about 12%. The same method reference gave 6 of 39 at Columbia.

**A cheaper observation that should come with it.** [J] Both versions of the Methods say the central database holds, per participant, the number of sessions attempted and the number with and without a response (v1 L651; v2 L362). A table from that database of site by four-level bedside category by technique received by result, with paradigms and sessions, needs no new data. It would show whether the contrast between bedside groups survives inside sites, what the "first" against "best" choice did to the count and how many paradigms stand behind each positive. It would not measure false positives, so it does not replace the negative-control table.

**Predictions.** The table of predictions in the first report's section 7 stands. One row gains a number: under specific tests the control rate at the four dual-technique sites should be far below the 53 of 159 observed there. Under the false-positive reading it should be close to it.

## A8. Not verified

| Item | What was tried | Status |
|---|---|---|
| Supplement of version 2 (`NIHMS2018757-supplement-Supplemental_Appendix.pdf`) | Bucket listing of the mirror (not present); one direct request on the mirror (HTTP 404). The routes recorded in the first report's section 8 had already failed | **Not obtained.** Every "Supp" statement in this addendum is about the version 1 supplement only |
| Publisher's Supplementary Appendix and version of record | Not attempted again. The publisher's host was not reached in the first review | Not verified. Whether D1 to D8, D19 and T1 to T4 persist in the published supplement is unknown |
| Whether a Figure S6 exists | Version 2 cites it; the version 1 supplement has five figures | Not verified |
| Thresholds and correction rules actually applied by each site to the pooled sample | Supplement read in full; three method or cohort papers read in the copies already held | Not reported in the article or supplement. The other nine method papers of Table S2 were not opened in full |
| Technique received and technique result by site; four-level bedside category by technique; results per paradigm; sessions per participant | Supplement and both text versions read in full | Not reported (NR) |
| That Columbia and Paris ran EEG only | Inferred from blank fMRI cells in Table S3 and from single EEG method references in Table S2 | An inference. Every number in sections A5.5 to A5.7 that sets these two sites aside by technique depends on it. The site counts of Table S7 do not |
| Positives by site among participants with an observable response | Table S7 covers the other group only | NR. The bounds in section A5.7 allow 0 to 11 for Paris |
| Which analysis (as published or reanalysed) was applied to the 42 participants attributed to the 2011 Lancet and 2012 Neurology studies | Supplement read; the reanalysis read in the copy already held | NR |
| Why Figure S1 attributes 35 participants to a study whose abstract reports 16 patients (D19) | Abstract of that study in the copy already held; its full text is not open to me | Not resolved |
| Why the count of previously published participants differs (232 in version 1 text; 223 or 224 in Figure S1; 170 in a later meta-analysis) | Arithmetic on Figure S1; texts compared | Not resolved |
| Values of Figures S2 and S3 | Read by eye from page images | Approximate. Not used in any check. Figure S2 was not transcribed |
| Bar heights of Figure S4 | Read by eye from the page image and compared with Table S6 | Agree for all 24 scores. An error of one participant in a bar could escape this |
| Medians and interquartile ranges (D11, D12) | Versions compared | Not reproducible without individual data |
| Whether the two acute-care cohorts cited for prognosis share patients. Whether the 27 Columbia participants overlap with the 27 patients with the finding in the 2022 cohort paper | Not checked further | Not verified |
| Corrections, errata or correspondence since the first review | Not searched again | Status as in the first report's section 5 |
| Sampling error under clustering by site | Site counts are now available for one group and one outcome only | All intervals and P values here and in the first report ignore clustering and are too narrow to an unknown degree. With a fourfold difference between kinds of site this matters more than the first report could show |
| Hand transcription of supplement cells into `work/addendum/supp_tables.json` | Each table was typed from the extracted text and cross-checked by sums and by agreement with other tables; five pages were also viewed as images | A typing error that happens to preserve every sum and cross-check could remain. I found none |

## A9. Tools and access

**Tools.** Command-line `curl -sL` through the session's preconfigured proxy for all downloads. `pdftotext` (layout and raw modes), `pdfinfo` and `pdftoppm` for the two PDFs. Python 3 standard library only, run with `python3 -I`, for every calculation; scripts are kept in `work/addendum/`, apart from the downloads in `src/opendata/`. `sha256sum` and `md5sum` for checksums. An image viewer for five supplement pages and the Figure 1 image. No plotting library was available, so the display in section A3 is plain text.

**Hosts contacted for this addendum.** One only: `pmc-oa-opendata.s3.amazonaws.com`. Requests: the bucket listing (twice), nine listed files (once each, all HTTP 200) and one unlisted file name (HTTP 404). Logs: `work/addendum/fetch_log_opendata.txt`, `work/addendum/fetch_log_v2_supplement_attempt.txt`, `work/addendum/headers_*.txt`.

**Not done.** No request was made to the hosts that showed a bot check or were refused in the first review. No change to network, permission or environment settings was requested. No login, paywall or bot check was bypassed. Nothing outside this review's own directory was read or written. No work was delegated. `report.md` was not edited; its checksum is at the top of this addendum.

**Fetched files as data.** The downloaded files were treated as data only. I saw no text in them addressed to a reader or an automated system as an instruction.

**One oddity.** `pdfinfo` prints a syntax warning for `PMC7617195.1.pdf` ("Can't revert non decrypt streams"). Text extraction worked for all 15 pages and the extracted text agrees with the XML on every passage I used.

## A10. Files of this addendum

Downloads (`src/opendata/`):

| Path | Content |
|---|---|
| `src/opendata/PMC7617195.1/` | six files of version 1 (table in section A2.1) |
| `src/opendata/PMC7617195.2/` | three files of version 2 |
| `src/opendata/bucket_listing_prefix_PMC7617195.xml` | bucket listing of 18 December 2026, 23:59 UTC |
| `src/opendata/attempt_v2_supplement/` | the HTTP 404 reply for the version 2 supplement name and the second bucket listing |

Scripts and outputs (`work/addendum/`):

| Script | Output | Purpose |
|---|---|---|
| `make_manifest.py` | `manifest_opendata.md` | sizes, MD5 against the listing, SHA-256, URLs |
| (extraction commands) | `supp_v1_layout.txt`, `supp_v1_raw.txt`, `supp_v1_page_01.txt` to `supp_v1_page_21.txt`, `pages/supp_p-03.png` to `pages/supp_p-07.png` | text and page images of the supplement |
| (extraction commands) | `article_v1_pdf_layout.txt`, `article_v1_pdf_page_01.txt` to `article_v1_pdf_page_15.txt`, `article_v1_text.txt`, `article_v2_opendata_text.txt` | text of the version 1 PDF and renderings of both XML files |
| (typed by hand) | `supp_tables.json` | cells of Figure 1, Figure S1 and Tables S3, S6 to S11, with main Tables 2 and 3 |
| `supp_checks.py` | `supp_checks_output.txt` | the 313 checks of section A4 |
| `v1_table_checks.py` | `v1_table_checks_output.txt` | percentages in Tables 1 to 3 of version 1 |
| `rebuilt_tables.py`, `assemble_section_a3.py` | `rebuilt_tables.md`, `section_a3_tables.md` | tables R1 to R8 |
| `text_bars_addendum.py` | `text_bars_addendum.txt` | plain-text display |
| `validity_addendum.py` | `validity_addendum_output.txt` | sections 1 to 12 used in A5 |
| `validity_extra.py` | `validity_extra_output.txt` | sections 1 to 6 used in A5 |
| `prior_study_sizes.py` | `prior_study_sizes_output.txt` | Figure S1 against the sizes of earlier studies (D19) |
| `supp_term_counts.py` | `supp_term_counts_output.txt` | term counts in the supplement and both text versions |
| `compare_versions.py`, `compare_versions_numbers.py`, `compare_reference_lists.py`, `compare_v2_copies.py` | `compare_versions_output.txt`, `compare_versions_numbers_output.txt`, `compare_reference_lists_output.txt`, `compare_v2_copies_output.txt` | version 1 against version 2; the two copies of version 2 |
| `key_string_counts.sh` | `key_string_counts_output.txt` | key strings in the three renditions of version 1 |
| (logs) | `fetch_log_opendata.txt`, `fetch_log_v2_supplement_attempt.txt`, `headers_*.txt` | request logs and response headers |
| `check_addendum.py` | `check_addendum_output.txt` | mechanical checks of this file: quoted passages against the source texts, table shapes, style |

`check_addendum.py` finds every quoted passage of 25 characters or more in a source text except five: one label read from a page image (T7), three quotations from the first report in which I changed inner double quotation marks to single ones and one tool message.

`compare_versions.py` aligned paragraphs by section title. The two versions use different section titles, so its output shows only front-matter differences and was not relied on. The comparison in section A4.4 rests on the other three comparison scripts and on reading both texts.
