# Independent review of "Cognitive Motor Dissociation in Disorders of Consciousness" (PMC7617195)

Review completed 18 December 2026. Everything below was rebuilt from files downloaded on that day. Scripts and their outputs are in `work/` beside this report and downloads are in `src/`.

## 0. How to read this report

**Three kinds of statement are kept apart with labels.**

- **[S]** The article under review reports this. A locator follows.
- **[S2]** Another source that I opened reports this. A locator follows.
- **[C]** This follows from reported numbers by calculation or by valid argument. The script or the premises are named.
- **[J]** This is my judgment.

**Locators.** For the article: section and paragraph of the JATS XML of PMC7617195.2 plus a line number written "L374" that points into `work/article_text.txt`, a tagged plain-text rendering of that XML produced by `work/xml2txt.py`. No page numbers are given because no PDF could be retrieved (section 9). For other sources: the PMCID plus a line number in `work/secondary_txt/<PMCID>.txt` or `work/cited_txt/<PMCID>.txt`. Where only an abstract was opened the locator is the PMID plus a line number in `work/validation_abstracts.txt`.

**Quotations** are exact copies from those renderings. Superscript reference numbers that sit inside a quoted sentence are shown as [ref n]. Where a quoted passage contained a personal name I replaced the name with text in square brackets.

**Missing versus zero.** "NR-S" in a table means the main text does not give the number and says it is in the Supplementary Appendix, which could not be obtained. NR-S is not zero. A printed 0 means the source prints zero or the arithmetic forces zero.

**Intervals and tests.** The article prints no interval and no P value. Every interval and test statistic here was computed by me from the published counts. A "95% interval" is a frequentist interval (score method unless stated otherwise). It is a calculation and not a statement of how sure I am. Strength of inference is described in words only.

**Names.** Names of people are left out on purpose. Sources are identified by title, journal, year, PMID and PMCID. Statistical methods are named by what they do.

**Abbreviations.** CRS-R: Coma Recovery Scale-Revised. fMRI: functional magnetic resonance imaging. EEG: electroencephalography. MCS: minimally conscious state. VS: vegetative state. "No observable response" means the bedside categories coma, vegetative state and MCS-minus taken together. "Observable response" means MCS-plus and emerged from MCS taken together. "Responder" means a participant with a response to commands on fMRI or EEG as classified by the study sites.

## 1. Summary

1. **What the source is.** A multi-site pooled analysis of a research database (2006 to 2023) with 353 analysed adults, published in N Engl J Med 2024;391(7):598-608. PMC holds an author manuscript in two versions. I obtained version 2 as XML. The Supplementary Appendix (Tables S1 to S11, Figures S1 to S6) could not be obtained by any permitted route.
2. **Arithmetic.** Every count and percentage in Tables 1, 2 and 3 and in the participant flow reproduces. No row failed (script output `work/recompute_output.txt` sections A to E).
3. **What cannot be rebuilt.** The cross-tabulation of bedside category by each test modality cannot be completed from the main text. Per-technique results by bedside category, per-site results, per-task results, thresholds and the number of tasks and sessions per participant are all placed in the unavailable supplement. The missing cells are marked NR-S in section 3.4.
4. **Discrepancies inside the source.** One numeric mismatch between text and table (an interquartile range). The abstract's "one in three" stands for 43 of 112, which is 38%. The abstract calls the study a "prospective cohort study" while the methods describe a pooled convenience database with no follow-up. Two passages describe the rule for choosing among repeated assessments differently. The methods mention confidence intervals yet none are printed. Others are listed in section 3.7.
5. **Validity of a positive result in one person.** The main text states that analyses were automated and corrected for multiple comparisons within a technique. It gives no threshold, no per-participant false-positive rate and no control data on false positives. A participant counted as a responder if the best response on either technique was positive. Healthy-participant data in the cited method studies cover 5 to 16 people per study and speak to missed responses only.
6. **How much rests on unmeasured specificity.** If each technique had a 5% false-positive probability per participant then about 16 of the 60 responders without bedside response would be expected by chance. A per-technique false-positive probability near 20% would produce all 60. The article's own two interpretive claims taken together (positives are specific and only 38% of visible command-followers test positive) imply by arithmetic that about two thirds of the bedside-unresponsive participants could follow commands covertly. The article does not state that implication. The same counts fit a much lower prevalence with a modest false-positive rate. The study has no data that choose between these readings.
7. **Agreement between the two techniques was close to chance** (reported kappa 0.02 to 0.04). By enumeration that means at most 6 of the 36 responders tested with both techniques were positive on both, if the reported kappa is the ordinary chance-corrected agreement on that 2 by 2 table.
8. **The headline rate depends on who got which test.** The rate was 14.8% in those tested with one technique and 45.6% in those tested with both. It was 20.0% in coma or vegetative state and 31.7% in MCS-minus. More than half of the 60 (32) were people already classified as minimally conscious at the bedside. Rates across sites ranged from 2% to 45%.
9. **What happened next.** No erratum, correction notice or linked correspondence was found in Europe PMC. PubMed and the publisher site could not be searched. Later literature that I opened repeats that the methods are not validated for clinical use and that false-positive rates have not been tested directly. Several later articles restate the result more strongly than the source does.
10. **What it establishes.** The study supports, with moderate strength and conditional on error control that it does not document in the main text, that some people without bedside command-following produce task-related brain responses. It does not establish how many are aware. It gives no way to classify an individual. It contains no data on prognosis, on withdrawal of life-sustaining treatment or on mortality. It presupposes rather than tests that awareness is expressed through brain activity. It has no bearing on consciousness at or after death. The article itself states several of these limits: a convenience sample, unequal site rates, results that "may not be generalizable" and a need for validation (Discussion p4, p5 and p7, L390 to L393).
11. **Most informative next observation.** A negative-control table: each site's unchanged pipeline and decision rule applied to recordings from the same participants in which following the command is not possible, counted per site and per technique (section 7).

## 2. Identification, versions and files (step 1)

### 2.1 Identity of the article

| Item | Value | Locator |
|---|---|---|
| Title | Cognitive Motor Dissociation in Disorders of Consciousness | [S] front matter, article-title, L37 |
| Journal | The New England journal of medicine (N Engl J Med), ISSN 0028-4793 and 1533-4406 | [S] front matter L12 to L14 |
| Year, volume, issue, pages | 2024; 391(7); 598 to 608; print publication date 15 August 2024 | [S] front matter L238 to L246 |
| DOI | 10.1056/NEJMoa2400645 | [S] front matter L29 |
| PMID | 39141852 | [S] front matter L28 |
| PMCID | PMC7617195, live version PMC7617195.2 | [S] front matter L23 to L24 |
| Authors | 39 listed contributors. Names are omitted here by design | [C] count of author entries in the XML (grep of `work/article_text.txt`) |
| Article type in Europe PMC | research article; multicenter study | [S2] `src/epmc_search_core.json`, pubTypeList |
| Funding statement in abstract | a private foundation "and others" | [S] Abstract > Conclusions, L294; detail in back matter L404 |

### 2.2 Which manuscript version PMC holds

- [S] The record sits in the PMC collection "NIHPA Author Manuscripts" (front matter L20 to L21). Its properties say manuscript "yes" and open access "no" (custom metadata L309 to L316). The only license text is: "This file is available for text mining. It may also be used consistent with the principles of fair use under the copyright law." (L288).
- [S] Two PMC versions are recorded. Version 1 has manuscript id EMS197475 and instance id 7617195. Version 2 has manuscript id NIHMS2018757 and instance id 11869599 (publication history L268 to L286). The history gives a PMC live date of 10 December 2024, an NIH manuscript submission date of 16 February 2025, a PMC release date of 28 February 2025 and a last-change date of 1 September 2026 (L247 to L267).
- [C] The file I analysed is version 2 (identifier PMC7617195.2, manuscript NIHMS2018757). It is an author manuscript and not the publisher's version of record.
- [C] The abstract in the PMC XML is word for word the same as the abstract in the MEDLINE record served by Europe PMC, apart from one trailing full stop (345 words each; `work/compare_abstracts_output.txt`). So the abstract-level discrepancies in section 3.7 exist in the indexed published abstract too.
- [J] The body text reads like the copy-edited article (it refers to material "available with the full text of this article at NEJM.org", L350) yet I could not compare it with the publisher version, so identity with the version of record is not verified.
- Version 1 could not be retrieved, so differences between versions 1 and 2 are not verified (section 8).

### 2.3 Record-level facts from Europe PMC

- [S2] Europe PMC lists both manuscript ids ("EMS197475;NIHMS2018757"), marks the record as not open access, says it has supplementary material and gives a revision date of 22 November 2026 (`src/epmc_search_core.json`, fields manuscriptId, isOpenAccess, hasSuppl, dateOfRevision).
- [S2] The same record has no comment or correction links (field commentCorrectionList is null).
- [S2] The record's citation counter reads 156 while the list of citing records returned by the same service has 153 entries (`src/epmc_search_core.json` field citedByCount; `src/epmc_citations_p1.json` hitCount). I did not resolve this difference.
- [S2] Europe PMC gives the first publication date as 1 August 2024 while the XML gives 15 August 2024 (field firstPublicationDate; front matter L238 to L241). [J] This looks like month-level granularity in the index and not a real conflict.

### 2.4 Files

The primary file is `src/PMC7617195_oai_pmc.xml`.

| Property | Value |
|---|---|
| URL | `https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:7617195&metadataPrefix=pmc` |
| Version | PMC7617195.2 (manuscript NIHMS2018757); retrieved 2026-12-18T23:13:54Z |
| Bytes | 103985 |
| SHA-256 of the file as saved | `959ee7d999ddf65555948fc25293d326164568496d86461073177f1d28dc46a4` |
| SHA-256 of the article element alone | `3969c860bcbcb1022ac643ac3c6018b90b3e61190f5024d2794fdbe74ae507a1` (103230 bytes) |

The saved file includes the service envelope, whose response timestamp changes on every request. The second checksum covers only the article element and is the one to use when comparing a fresh download (`work/final_checks_output.txt` item 1).

All 46 downloaded files with URL, version and SHA-256 are listed in Appendix A. The supplementary PDF named in the XML (`NIHMS2018757-supplement-Supplemental_Appendix.pdf`, L397 to L398), the article PDF (`nihms-2018757.pdf`, L289) and the Figure 1 image were not obtained, so they have no checksum.

## 3. Reconstruction from scratch (step 2)

### 3.1 Design, sites and period

- [S] "In this prospective cohort study conducted at six international centers, we collected clinical, behavioral, and task-based fMRI and EEG data from a convenience sample of 353 adults with disorders of consciousness." (Abstract > Methods, L292)
- [S] Six sites contributed data to a central database "from 2006 to 2023" (Methods > Sites and participants p1, L356).
- [S] Participants were adults aged 18 or more with a disorder of consciousness "recruited from intensive care units, hospital wards, rehabilitation facilities, nursing homes, and the community" (same paragraph, L356).
- [S] "Participants may have been included in previous studies that assessed specific methodologic approaches or different research questions (Fig. S1)." (L356)
- [S] Recruitment methods differed by site and included "consecutive enrollment of critically ill patients in the intensive care unit and enrollment of persons with chronic illness or injury who were in the postacute phase of brain injury" (Discussion p4, L390).
- [S] "The statistical analyses that were conducted as part of this study were univariate and descriptive." (Discussion p5, L391)
- [S] The main text does not name the six sites. Site criteria are placed in Tables S2 and S3 (L356). The acknowledgment thanks staff at institutions in New York, Boston, Cambridge (United Kingdom), Liege and Paris and mentions a "University of Cambridge cohort" (back matter L405). Author affiliations also include a university in London, Ontario (L416).
- [S2] A 2026 article that cites the study places the lowest site rate in Paris and the highest in New York (PMC13276824, L196).
- [J] Which six units count as the "sites" is not verified. The acknowledgment is compatible with two New York centres plus Boston, Cambridge, Liege and Paris but the main text does not say so.
- [C] No follow-up, outcome or mortality data are described anywhere in the body. The strings "follow-up", "prognos", "mortality", "death" and "died" each occur zero times in the body text (`work/final_checks_output.txt` item 2).
- [C] No registration number, protocol or prespecified analysis plan is mentioned in the XML. A search of the rendering for those terms returns only the phrase "prespecified brain regions of interest" (L361).
- [J] "Prospective cohort study" does not describe what the methods report. What is reported is a cross-sectional pooled analysis of a convenience database assembled over 17 years in which each participant contributes one behavioural classification and one imaging classification.

### 3.2 Inclusion, exclusion and participant flow

- [S] Exclusion criteria at all sites were "previous neurologic or psychiatric disease and contraindication for MRI, EEG, or both" (Methods > Sites and participants p1, L356).
- [S] Inclusion in this analysis required at least one CRS-R score and a task-based fMRI or EEG assessment "within 7 days before or after the CRS-R assessment" (Methods > Procedures p3, L362).
- [S] Flow: 478 in the database; 125 excluded (61 with no CRS-R score, 43 with no task-based fMRI or EEG data, 16 with uninterpretable fMRI or EEG data, 5 with a CRS-R score more than 7 days from imaging); 353 included (Results > Participants p1, L374; Figure 1 legend, L457).
- [C] 61 + 43 + 16 + 5 = 125 and 478 - 125 = 353. Both reproduce. Excluded share of the database: 125/478 = 26.2%. Uninterpretable recordings among those with both kinds of data: 16/374 = 4.3% (`work/recompute_output.txt` section A; `work/extra_numbers_output.txt`).
- [S] The 353 split into 241 without an observable response (140 coma or vegetative state, 101 MCS-minus) and 112 with an observable response (77 MCS-plus, 35 emerged from MCS) (Table 1, L459 to L482; Table 2, L484 to L511; Table 3, L513 to L538).
- [S] The CRS-R was within 1 day of imaging "in approximately 70% of the participants (Fig. S3)" (Results > Participants p2, L375). [C] So for roughly 30% the behavioural category and the imaging result were up to a week apart. The exact count is NR-S.
- Figure 1 itself is an image that could not be retrieved. Only its legend was read (L457).

### 3.3 Tasks, techniques, analysis pipeline and outcome definition

**Tasks.** [S] The examples given are "imagine playing tennis," "imagine opening and closing your hand," and "open and close your hand" (Methods > Procedures p3, L362). [S] Sites differed "in the number, type, and ordering of the cognitive tasks assessed on fMRI and EEG" (Discussion p4, L390). The list of tasks per site is NR-S.

**Techniques received.** [S] 215 participants (61%) had at least one fMRI assessment, 260 (74%) had at least one EEG assessment, 122 (35%) had both and 231 (65%) had only one (Results > Participants p2, L375). [S] Availability depended on "the techniques used at the site" (L356). The main text gives no other reason why a participant received one technique or both.

**Bedside assessment.** [S] Trained staff used the CRS-R; "The examiners who administered the CRS-R were unaware of the findings on fMRI and EEG." (Methods > Procedures p1, L360)

**Analysis pipeline as described in the main text.** [S] All of the following is from Methods > Procedures p2 (L361):

- "The procedures for processing and interpreting these findings were automated to minimize bias associated with the subjective discrimination of positive findings from negative findings."
- "The fMRI analysis used established statistical cutoffs and cluster-based correction for multiple comparisons to reduce the potential effect of spurious activations in the prespecified brain regions of interest."
- "EEG analysis used either a comparison of the power spectral density at each channel (corrected for multiple comparisons) or a machine-learning algorithm."
- "Trained study staff who were unaware of the findings from the behavioral assessment removed artifacts from the EEG data."
- Sites "adhered to all local, previously published, and validated procedures for acquiring, analyzing, and interpreting fMRI and EEG findings".

**Choice among repeated assessments.** [S] "If participants were assessed across multiple days with either fMRI or EEG, our analyses included only the best response on the first day." (Methods > Procedures p3, L362) [S] "for consistency we analyzed the best score on the CRS-R and the best response on each imaging technique, and we are unable to determine the number of assessments that were excluded." (Discussion p6, L392) These two descriptions differ (section 3.7 item 3).

**Outcome definition.** [S] "Cognitive motor dissociation was operationally defined as a lack of responses to commands and a lack of intelligible speech as assessed with the CRS-R (i.e., a score of <3 on the auditory subscale, <5 on the visual subscale, <3 on the oromotor–verbal subscale, and <1 on the communication subscale) in the context of a response to a task-based fMRI paradigm, a task-based EEG paradigm, or both" (Methods > Assessments p1, L365). [S] A participant counted as a responder with a response "on fMRI, EEG, or both, regardless of whether they underwent one or both imaging studies" (Figure 1 legend, L457; Table 2 footnote, L509).

**Interpretive rule adopted by the authors.** [S] "Given this context, we interpreted responses on fMRI and EEG in participants without an observable response to commands (i.e., participants with a behavioral diagnosis of coma, vegetative state, or minimally conscious state–minus) to be specific for cognitive motor dissociation but at a potential cost of reduced sensitivity." (Methods > Assessments p2, L366)

**Statistical analysis.** [S] Descriptive percentages; described differences by age, time since injury, diagnosis, etiology and site; kappa coefficients for agreement. "The widths of the confidence intervals have not been adjusted for multiplicity and cannot be used in place of hypothesis testing." (Methods > Statistical analysis p1, L369)

**Not in the main text.** [C] The body contains no numeric threshold, no P value, no description of a permutation procedure, no count of tasks or sessions per participant and no statement about sedation, hearing or language impairment. The strings "threshold", "P value", "permutation", "sedat", "anesth" and "aphasi" each occur zero times in the body (`work/final_checks_output.txt` item 2).

### 3.4 Count tables

All counts below are [S], taken from Tables 1 to 3 (L459 to L538) and Results > Participants p2 (L375). Sums, bounds and row percentages are [C], computed by `work/crosstab_tables.py`. Table X3 is the cross-tabulation of bedside category by each test modality. Most of its cells are NR-S: the main text gives results only for "fMRI, EEG, or both" combined and only for the two-level behavioural grouping by technique received. Under the reading of the printed kappa used in section 4.5 the cells a1 and a2 are each at most 6; that bound is not part of the table because it rests on an assumption.

#### X1. Bedside category (4 levels) by any-imaging response (Tables 1, 2, 3)

| Bedside category (CRS-R) | N | Response on fMRI and/or EEG | No response | Row % responding |
|---|---|---|---|---|
| Coma or vegetative state | 140 | 28 | 112 | 20.0% |
| Minimally conscious state-minus | 101 | 32 | 69 | 31.7% |
| Minimally conscious state-plus | 77 | 26 | 51 | 33.8% |
| Emerged from minimally conscious state | 35 | 17 | 18 | 48.6% |
| **No observable response (first two rows)** | 241 | 60 | 181 | 24.9% |
| **Observable response (last two rows)** | 112 | 43 | 69 | 38.4% |
| **All** | 353 | 103 | 250 | 29.2% |

#### X2. Behavioural group (2 levels) by technique received by response (Tables 2, 3)

| Group | Technique received | N | Response (any technique received) | No response | Row % |
|---|---|---|---|---|---|
| No observable response | fMRI only | 61 | 11 | 50 | 18.0% |
| No observable response | EEG only | 101 | 13 | 88 | 12.9% |
| No observable response | fMRI and EEG | 79 | 36 | 43 | 45.6% |
| Observable response | fMRI only | 32 | 10 | 22 | 31.2% |
| Observable response | EEG only | 37 | 8 | 29 | 21.6% |
| Observable response | fMRI and EEG | 43 | 25 | 18 | 58.1% |
| All | fMRI only | 93 | 21 | 72 | 22.6% |
| All | EEG only | 138 | 21 | 117 | 15.2% |
| All | fMRI and EEG | 122 | 61 | 61 | 50.0% |

#### X3. Bedside category (4 levels) by each test modality: tested / positive, with missing cells explicit

| Bedside category | N | fMRI tested | fMRI positive | EEG tested | EEG positive | Both tested | Positive on both | Positive on fMRI only (of both-tested) | Positive on EEG only (of both-tested) | Negative on all techniques received |
|---|---|---|---|---|---|---|---|---|---|---|
| Coma or vegetative state | 140 | NR-S | NR-S | NR-S | NR-S | NR-S | NR-S | NR-S | NR-S | 112 |
| Minimally conscious state-minus | 101 | NR-S | NR-S | NR-S | NR-S | NR-S | NR-S | NR-S | NR-S | 69 |
| Minimally conscious state-plus | 77 | NR-S | NR-S | NR-S | NR-S | NR-S | NR-S | NR-S | NR-S | 51 |
| Emerged from minimally conscious state | 35 | NR-S | NR-S | NR-S | NR-S | NR-S | NR-S | NR-S | NR-S | 18 |
| No observable response (coma/VS + MCS-minus) | 241 | 140 (= 61 + 79) | 11 + x1; x1 NR-S; bounds 11 to 47 | 180 (= 101 + 79) | 13 + y1; y1 NR-S; bounds 13 to 49 | 79 | NR-S (a1) | NR-S (b1) | NR-S (c1) | 181 (= 50 + 88 + 43) |
| Observable response (MCS-plus + emerged) | 112 | 75 (= 32 + 43) | 10 + x2; x2 NR-S; bounds 10 to 35 | 80 (= 37 + 43) | 8 + y2; y2 NR-S; bounds 8 to 33 | 43 | NR-S (a2) | NR-S (b2) | NR-S (c2) | 69 (= 22 + 29 + 18) |
| All | 353 | 215 | NR-S; bounds 21 to 82 | 260 | NR-S; bounds 21 to 82 | 122 | NR-S | NR-S | NR-S | 250 |

Constraints forced by the main text: a1 + b1 + c1 = 36 and x1 = a1 + b1, y1 = a1 + c1; a2 + b2 + c2 = 25 and x2 = a2 + b2, y2 = a2 + c2.
The main text (Results > Findings in participants without/with an observable response) places these breakdowns in Tables S8 and S9.

#### X4. Other subgroup counts (Tables 2, 3); response = any technique received

| Group | Subgroup | N | Response | No response | Row % |
|---|---|---|---|---|---|
| No observable response | CRS-R <28 days after injury | 72 | 12 | 60 | 16.7% |
| No observable response | CRS-R >=28 days after injury | 169 | 48 | 121 | 28.4% |
| No observable response | Brain trauma | 108 | 39 | 69 | 36.1% |
| No observable response | Cardiac arrest or hypoxia | 45 | 4 | 41 | 8.9% |
| No observable response | SAH, IVH, ICH or stroke | 48 | 9 | 39 | 18.8% |
| No observable response | Other etiology | 40 | 8 | 32 | 20.0% |
| No observable response | Male | 146 | 39 | 107 | 26.7% |
| No observable response | Female | 93 | 21 | 72 | 22.6% |
| No observable response | Sex missing | 2 | 0 | 2 | 0.0% |
| Observable response | CRS-R <28 days after injury | 18 | 10 | 8 | 55.6% |
| Observable response | CRS-R >=28 days after injury | 94 | 33 | 61 | 35.1% |
| Observable response | Brain trauma | 68 | 30 | 38 | 44.1% |
| Observable response | Cardiac arrest or hypoxia | 12 | 1 | 11 | 8.3% |
| Observable response | SAH, IVH, ICH or stroke | 17 | 9 | 8 | 52.9% |
| Observable response | Other etiology | 15 | 3 | 12 | 20.0% |
| Observable response | Male | 80 | 30 | 50 | 37.5% |
| Observable response | Female | 32 | 13 | 19 | 40.6% |
| Observable response | Sex missing | 0 (forced: 80 + 32 = 112; no row printed in Table 3) | 0 | 0 | - |

By study site: NR-S (Table S7). Main text gives only the range across sites, 2 to 45% (Discussion p4).
By CRS-R total or subscale score: NR-S (Figures S4-S6, Table S6). By task (e.g. tennis imagery, hand imagery, hand movement): NR-S. By number of sessions or tasks attempted: NR-S.

#### X5. Expected false positives among the 60 under a nominal 5% per-technique error rate

If no participant could follow commands: single-technique participants 162 x 0.05 = 8.1; both-technique participants 79 x (1 - 0.95^2) = 7.7; total 15.8 of 241 (6.6%).
Share of observed positives this would represent: single 8.1/24 = 34%; both 7.7/36 = 21%; all 15.8/60 = 26%.
If a fraction pi truly can follow commands, expected false positives scale by (1 - pi): pi = 0.2 -> 12.6; pi = 0.4 -> 9.5.

### 3.5 Recomputed percentages, ratios, intervals and test statistics

Script: `work/recompute.py`. Output: `work/recompute_output.txt`.

**Checks of what the source prints.**

| Check | Result |
|---|---|
| Flow sums (478, 125, 353) | reproduce [C] section A |
| Table 1: 12 percentages and 3 block sums | all reproduce [C] section B |
| Results text: 215 (61%), 260 (74%), 122 (35%), 231 (65%); 215 + 260 - 122 = 353 | reproduce [C] section B |
| Table 2: 14 rows, each total = responders + non-responders; 42 column percentages; 5 blocks each summing to 241, 60 and 181 | 0 rows fail [C] section C |
| Table 3: 13 rows; 39 column percentages | 0 rows fail [C] section D |
| Table 2 + Table 3 against Table 1 (etiology, sex, timing, technique) | all agree [C] section D |
| Headline 60/241 = 24.9% (printed 25%); 43/112 = 38.4% (printed 38%); 69/112 = 61.6% (printed 62% in the Figure 1 legend and "more than 60%" in Results) | reproduce [C] section E |
| Results text: 65% vs 38% trauma; 53% vs 38% MCS-minus; 18%, 22%, 60% and 23%, 19%, 58% by technique | reproduce as column percentages of Tables 2 and 3 [C] sections C and D |
| CRS-R observable response against any imaging response over all 353: kappa 0.138, observed agreement 63.5% | [C] section J. Inside the printed range 0.09 to 0.15, which refers to each technique separately (L384) |

**Response rates with computed intervals.** The source prints the counts (Tables 2 and 3). The row percentages and intervals are [C].

| Group | Responders / N | Rate | 95% score interval |
|---|---|---|---|
| No observable response (all) | 60 / 241 | 24.9% | 19.9 to 30.7 |
| Coma or vegetative state | 28 / 140 | 20.0% | 14.2 to 27.4 |
| MCS-minus | 32 / 101 | 31.7% | 23.4 to 41.3 |
| MCS-plus | 26 / 77 | 33.8% | 24.2 to 44.9 |
| Emerged from MCS | 17 / 35 | 48.6% | 33.0 to 64.4 |
| Observable response (all) | 43 / 112 | 38.4% | 29.9 to 47.6 |
| All participants | 103 / 353 | 29.2% | 24.7 to 34.1 |
| No observable response, fMRI only | 11 / 61 | 18.0% | 10.4 to 29.5 |
| No observable response, EEG only | 13 / 101 | 12.9% | 7.7 to 20.8 |
| No observable response, one technique | 24 / 162 | 14.8% | 10.2 to 21.1 |
| No observable response, both techniques | 36 / 79 | 45.6% | 35.0 to 56.5 |
| Observable response, one technique | 18 / 69 | 26.1% | 17.2 to 37.5 |
| Observable response, both techniques | 25 / 43 | 58.1% | 43.3 to 71.6 |
| No observable response, CRS-R under 28 days from injury | 12 / 72 | 16.7% | 9.8 to 26.9 |
| No observable response, CRS-R 28 days or more | 48 / 169 | 28.4% | 22.1 to 35.6 |
| No observable response, brain trauma | 39 / 108 | 36.1% | 27.7 to 45.5 |
| No observable response, cardiac arrest or hypoxia | 4 / 45 | 8.9% | 3.5 to 20.7 |
| No observable response, haemorrhage or stroke | 9 / 48 | 18.8% | 10.2 to 31.9 |
| No observable response, other etiology | 8 / 40 | 20.0% | 10.5 to 34.8 |

The same rates as a plain-text display (`work/text_bars.txt`; `#` marks the rate and the brackets mark the 95% score interval):

```
                                   count     rate   0%       20%       40%       60%       80%
BEDSIDE CATEGORY (any technique received)
  Coma or vegetative state          28/140    20.0% |#######[##    ]
  Minimally conscious state-minus   32/101    31.7% |############[###     ]
  Minimally conscious state-plus    26/77     33.8% |############[####     ]
  Emerged from minimally conscious  17/35     48.6% |################[#######        ]
NO OBSERVABLE RESPONSE, BY TECHNIQUE RECEIVED
  fMRI only                         11/61     18.0% |#####[###      ]
  EEG only                          13/101    12.9% |####[#    ]
  fMRI and EEG (either positive)    36/79     45.6% |##################[####     ]
OBSERVABLE RESPONSE, BY TECHNIQUE RECEIVED
  fMRI only                         10/32     31.2% |#########[######        ]
  EEG only                           8/37     21.6% |######[####        ]
  fMRI and EEG (either positive)    25/43     58.1% |######################[######       ]
NO OBSERVABLE RESPONSE, BY ETIOLOGY
  Brain trauma                      39/108    36.1% |##############[###     ]
  Cardiac arrest or hypoxia          4/45      8.9% |##[#      ]
  SAH, IVH, ICH or stroke            9/48     18.8% |#####[###       ]
  Other                              8/40     20.0% |#####[####       ]
NO OBSERVABLE RESPONSE, BY TIMING OF CRS-R
  <28 days after injury             12/72     16.7% |#####[##     ]
  >=28 days after injury            48/169    28.4% |###########[##    ]
```

**Comparisons.** The source makes these comparisons in words without any test. All statistics below are [C] from `work/recompute_output.txt` section F. They are unadjusted, they ignore clustering by site and they were not prespecified by me or by the source, so they describe the size of the differences and no more.

| Comparison | Counts | Difference in percentage points (95% normal-approximation interval) | Risk ratio (95% interval) | Chi-square P; exact-test P |
|---|---|---|---|---|
| No observable vs observable response | 60/241 vs 43/112 | -13.5 (-24.0 to -3.0) | 0.65 (0.47 to 0.89) | 0.0094; 0.012 |
| Same, stratified by technique received | three strata | common odds ratio 0.55 | | 0.022 |
| Coma or vegetative state vs MCS-minus | 28/140 vs 32/101 | -11.7 (-22.9 to -0.4) | 0.63 (0.41 to 0.98) | 0.038; 0.049 |
| MCS-minus vs MCS-plus | 32/101 vs 26/77 | -2.1 (-16.0 to 11.8) | 0.94 (0.61 to 1.43) | 0.77; 0.87 |
| MCS-plus vs emerged from MCS | 26/77 vs 17/35 | -14.8 (-34.4 to 4.8) | 0.70 (0.44 to 1.10) | 0.14; 0.15 |
| Trend over the four bedside categories | 28/140, 32/101, 26/77, 17/35 | | | trend test z = 3.49, P = 0.0005 |
| Both techniques vs one, no observable response | 36/79 vs 24/162 | 30.8 (18.5 to 43.0) | 3.08 (1.98 to 4.78) | 2e-7; 5e-7 |
| Both techniques vs one, observable response | 25/43 vs 18/69 | 32.1 (14.0 to 50.1) | 2.23 (1.39 to 3.57) | 0.0007; 0.0012 |
| fMRI only vs EEG only, no observable response | 11/61 vs 13/101 | 5.2 (-6.5 to 16.8) | 1.40 (0.67 to 2.93) | 0.37; 0.37 |
| 28 days or more vs under 28 days, no observable response | 48/169 vs 12/72 | 11.7 (0.8 to 22.7) | 1.70 (0.96 to 3.01) | 0.054; 0.073 |
| 28 days or more vs under 28 days, observable response | 33/94 vs 10/18 | -20.4 (-45.4 to 4.5) | 0.63 (0.38 to 1.04) | 0.10; 0.12 |
| Trauma vs non-trauma, no observable response | 39/108 vs 21/133 | 20.3 (9.3 to 31.3) | 2.29 (1.44 to 3.64) | 0.0003; 0.0003 |
| Cardiac arrest or hypoxia vs other etiologies, no observable response | 4/45 vs 56/196 | -19.7 (-30.1 to -9.2) | 0.31 (0.12 to 0.81) | 0.006; 0.007 |
| Technique allocation (three levels) by behavioural group | 61/101/79 vs 32/37/43 | | | 0.28 |

Three observations from this table matter later.

1. [C] The imaging response rate barely differs between MCS-minus and MCS-plus (31.7% vs 33.8%), the two adjacent categories that differ by definition in bedside command-following (Methods > Assessments p1, L365).
2. [C] Being tested with both techniques goes with a response rate about three times that of being tested with one. The both-technique rate (45.6%) is well above what two independent tests at the single-technique rates would give (1 - (1 - 0.180)(1 - 0.129) = 28.6%; section G of the output). So participants who received both techniques differed from the others in more than the number of chances.
3. [C] The time-since-injury difference runs in opposite directions in the two behavioural groups (higher rate later in the no-observable-response group, higher rate earlier in the observable-response group).

### 3.6 Numbers that cannot be reproduced from what was available

| Number in the source | Locator | Why it cannot be reproduced |
|---|---|---|
| Kappa 0.09 to 0.15 (CRS-R against fMRI or EEG) and 0.02 to 0.04 (fMRI against EEG) | Results > Agreement p1, L384 | The per-technique tables are Tables S10 and S11 (NR-S). Only the pooled kappa of CRS-R against any imaging response can be computed (0.138) |
| All medians and interquartile ranges (age, time since injury, days between CRS-R and imaging) | Tables 1 to 3; Results > Participants p2, L375; Results > No observable response p1, L378 | Individual values are not published |
| "approximately 70%" assessed within 1 day | L375 | Figure S3 (NR-S) |
| Site range "2 to 45%" | Discussion p4, L390 | Table S7 (NR-S) |
| "5 to 16 healthy participants, of whom 70 to 100% had responses" | Methods > Procedures p2, L361 | Depends on seven cited method studies. Checked in part against those I could open (section 4.2) |
| "10 to 20%" in previous studies and "5 to 10 percentage points higher" | Introduction p2, L350; Discussion p2, L388 | Depends on cited studies. The two statements do not match each other (section 3.7 item 7) |
| Per-technique positives by bedside category | Tables S6, S8, S9 named at L378 and L381 | NR-S. See table X3 |
| "associated with younger age, longer time since injury" | Abstract > Results, L293 | No test is reported. Medians cannot be tested without individual data. The only computable version of the time comparison (under 28 days vs 28 days or more) gives a difference whose interval nearly touches zero (table above) |

### 3.7 Discrepancies within the source and between source and record

| # | What differs | Locators | Assessment |
|---|---|---|---|
| 1 | Interquartile range of time since injury in non-responders without observable response: text "4.3 months [interquartile range, 0.1 to 14.4]", table "4.3 (0.6–14.2)" | Results > No observable response p1, L378; Table 2, L500 | [C] A real mismatch between text and table in the same version. Both are arithmetically possible. Unresolved without individual data |
| 2 | Abstract conclusion says "one in three" for the observable-response group. The count is 43 of 112 = 38.4%, which is closer to two in five (distance 1.6 points) than to one in three (distance 5.1 points) | Abstract > Conclusions, L294; Table 3, L513 to L538 | [C] `work/recompute_output.txt` section E. One third lies inside the computed interval (29.9 to 47.6), so this is loose rounding and not an arithmetic error. [J] The rounding shrinks the visible gap between the two groups' rates |
| 3 | Rule for repeated assessments: "only the best response on the first day" against "the best score on the CRS-R and the best response on each imaging technique, and we are unable to determine the number of assessments that were excluded" | Methods > Procedures p3, L362; Discussion p6, L392 | [J] Not reconcilable from the main text. The first reads as first-day data only. The second reads as best of all assessments. The difference matters for the false-positive rate (section 4.3) |
| 4 | Abstract says "prospective cohort study". Methods describe a pooled database from 2006 to 2023, a convenience sample, participants "included in previous studies" and no follow-up | Abstract > Methods, L292; Methods > Sites p1, L356; Discussion p4 and p5, L390 to L391 | [J] The design label overstates what is described |
| 5 | Methods say "The widths of the confidence intervals have not been adjusted for multiplicity". No interval appears in the main text or in Tables 1 to 3 | Methods > Statistical analysis p1, L369; whole body [C] term count | [J] Either the intervals are only in the supplement or the sentence is boilerplate. Not verified |
| 6 | Methods say the statistical plan reports "the percentage of all the participants with cognitive motor dissociation". The Discussion says it was detected "in approximately 25% of the participants". The 25% is 60 of the 241 without observable response. Of all 353 it is 60/353 = 17.0% | Methods > Statistical analysis p1, L369; Discussion p1, L387 | [C] Arithmetic. [J] A denominator stated loosely. The abstract and Results give the denominator correctly |
| 7 | Introduction: previous studies found "10 to 20%". Discussion: the present figure "is 5 to 10 percentage points higher ... than in previous studies". 25 minus 10 to 20 is 5 to 15 | Introduction p2, L350; Discussion p2, L388 | [C] `work/final_checks_output.txt` item 5. The two sentences cite different reference sets (refs 3, 6 to 9 against refs 3, 6, 9 to 11) |
| 8 | Healthy participants: "70 to 100%" responded. The abstract of one of the cited studies (ref 10, Brain 2017) gives motor-imagery responses in 16 healthy subjects as "68.8-75.0%" | Methods > Procedures p2, L361; [S2] PMID 29050383, L31 | [C] 11/16 = 68.8%. A small understatement of the miss rate at the lower end |
| 9 | Abstract: "The median age of the participants was 37.9 years". Table 1 labels it "Median age at injury" | Abstract > Results, L293; Table 1, L463 | [J] Wording. Age at assessment would be higher given a median 7.9 months from injury |
| 10 | Abstract: "36 with the use of both techniques" | Abstract > Results, L293 | [J] Not an error. It means 36 responders were assessed with both techniques. It is easily read as 36 positive on both, which the kappa rules out (section 4.5) |
| 11 | The sentence saying the approach "minimizes the risk of spurious responses" cites three references. I opened one in full and two as abstracts. The first reports that parametric cluster-wise fMRI inference is "invalid" with inflated false positives. The second is a reanalysis concluding that a published EEG method "is not valid because the patient data do not meet the assumptions of their statistical model". The third is a review | Methods > Assessments p2, L366; refs 28 to 30, L444 to L446; [S2] PMID 27357684, L36; PMC3641526, L181; PMID 26690804, L40 | [J] The cited works document ways spurious responses arise. They do not show that the present pipelines avoid them |
| 12 | The EEG methods are said to have been tested in healthy participants with four references. One of them (ref 26) is the study whose method the reanalysis in item 11 found invalid for patient data | Methods > Procedures p2, L361; ref 26, L442; [S2] PMC3641526, L174 to L181 | [J] Whether any site in the present study used that method is NR-S |
| 13 | Typographical: "task-basked EEG" | Methods > Procedures p3, L362 | Trivial. Shows the manuscript text was not fully proofed |
| 14 | Funding note gives a grant period "2008-2024" while data span "2006 to 2023" | Back matter L404; Methods > Sites p1, L356 | Not a conflict. Recorded for completeness |
| 15 | Europe PMC citation counter 156 against 153 listed citing records; first publication date 1 August against 15 August 2024 | section 2.3 | Index-level differences. Not about the article's content |

Differences between PMC version 1 and version 2, and between either and the publisher's version, could not be checked (section 8).


## 4. Validity (step 3)

### 4.1 How chance responding was ruled out for an individual participant

**What the source reports.**

- [S] The procedures "were automated to minimize bias associated with the subjective discrimination of positive findings from negative findings" (Methods > Procedures p2, L361).
- [S] fMRI used "established statistical cutoffs and cluster-based correction for multiple comparisons" in "prespecified brain regions of interest" (L361).
- [S] EEG used "either a comparison of the power spectral density at each channel (corrected for multiple comparisons) or a machine-learning algorithm" (L361).
- [S] An argument from task difficulty: "The preservation or recovery of multiple complex cognitive functions that are required to perform the tasks assessed with fMRI and EEG over minutes of sustained engagement minimizes the risk of spurious responses on fMRI [ref 28] and EEG [refs 29, 30]." (Methods > Assessments p2, L366)
- [S] "Second, the fMRI and EEG analytic techniques used at the study sites were intentionally designed to minimize the potential for a false-positive result, which may increase the likelihood of a false-negative finding." (Discussion p3, L389)

**What follows.**

- [C] The main text gives no cutoff value, does not say how the machine-learning result was tested for significance, does not say whether correction extended across tasks, sessions and techniques and gives no per-participant false-positive probability for any site's pipeline. These would have to come from the supplement or from the cited method papers.
- [C] The decision rule stacks three "any of" steps: the best response among tasks and sessions within a technique (L362, L392), then either technique (L457). Each step raises the per-participant false-positive probability above the per-test level unless a correction spans it. No such correction is described in the main text.
- [C] Expected number of responders among the 241 if nobody could follow commands, under stated assumptions (independent tests; "response" means either technique positive; observed allocation of 61 fMRI only, 101 EEG only and 79 both). From `work/recompute_output.txt` section H:

| Per-technique false-positive probability per participant | Expected responders of 241 | As share of 241 | Share of the observed 60 |
|---|---|---|---|
| 0.05 | 15.8 | 6.6% | 26% |
| 0.10 | 31.2 | 13.0% | 52% |
| 0.15 | 46.2 | 19.2% | 77% |
| 0.20 | 60.8 | 25.2% | about all |

- [C] If a technique's result were the best of k independent task-level tests each at 0.05 with no correction across tasks, the expected numbers would be 15.8 (k = 1), 30.4 (k = 2), 44.0 (k = 3) and 56.6 (k = 4) (same section). The number of tasks per participant is NR-S.
- [C] For coma or vegetative state alone (28 of 140), the split by technique is NR-S. Bounding it: at 0.05 per technique the expected chance responders are between 7.0 (all tested once) and 13.7 (all tested twice); at 0.10 between 14.0 and 26.6 (`work/final_checks_output.txt` item 3).
- [C] The observed 60 is far above the 15.8 expected at a true per-technique rate of 0.05 (upper-tail probability of the order of 1e-19 under those assumptions). So if each site's pipeline truly holds its nominal error rate in patient recordings and no uncorrected selection among tasks occurred, chance alone does not account for the 60.

**What other opened sources say on whether nominal error rates hold in patient data.**

- [S2] The reanalysis that the article itself cites as ref 29 examined a published EEG method and concluded: "we found that the method of [the original authors] is not valid because the patient data do not meet the assumptions of their statistical model." It adds that the model "generally suffices for normals, where there is minimal artifact contamination" (PMC3641526, L181). It also notes that "even for random data, a classifier would be expected to yield 1 in 20 positive subjects at p≤0.05" (L179).
- [S2] The fMRI methods paper cited as ref 28 states in its abstract: "For a nominal familywise error rate of 5%, the parametric statistical methods are shown to be conservative for voxelwise inference and invalid for clusterwise inference." (PMID 27357684, L36). Whether the sites used parametric or permutation-based cluster inference is NR-S.
- [S2] A cited acute-care EEG study (ref 13) recruited at a New York intensive care unit whose hospital the article's acknowledgment names (PMC9476646, L284; article back matter L405). It classified a patient as positive when the response was "detected on at least one recording", with a correction across a patient's recordings (PMC9476646, L300). The main text of the article under review does not say whether that cohort is part of the 353.

**Judgment.** [J] Chance responding in an individual was addressed by within-analysis corrections that are asserted and not shown. The main text contains no measured false-positive rate. Healthy-control validity does not carry over automatically to patient recordings, which the article's own reference 29 demonstrates for one method. Whether the positive count exceeds chance therefore rests on details that I could not open.

### 4.2 What healthy and control data show about false positives and false negatives

- [S] "Before evaluating participants with disorders of consciousness, investigators tested the methods for acquiring and analyzing fMRI data [refs 3, 8, 10] and EEG data [refs 10, 11, 25, 26] in healthy participants to ensure that responses on imaging were detectable in persons with intact cognitive processing. These studies included 5 to 16 healthy participants, of whom 70 to 100% had responses to commands on task-based fMRI or EEG." (Methods > Procedures p2, L361)
- [S] "This methodologic approach results in a high percentage of false-negative results (i.e., no response on fMRI or EEG in participants with an observable response to commands and in healthy persons)." (Methods > Assessments p2, L366)
- [S] Among participants who followed commands at the bedside, 62% had no response on imaging (Figure 1 legend, L457; Results > Observable response p1, L381).
- [C] Healthy participants who follow the instruction can only show hits or misses. As described, the healthy-participant data are evidence about false negatives and contain no information about false positives. The body uses "false-positive" once, in the design-intent sentence quoted in section 4.1 (`work/final_checks_output.txt` item 2).
- [S2] Healthy-participant results in the cited method studies that I could open (`work/extra_numbers_output.txt`):

| Cited study (by reference number in the article) | Healthy participants responding | Locator |
|---|---|---|
| ref 10, Brain 2017 (abstract only) | motor imagery 68.8 to 75.0% of 16 | PMID 29050383, L31 |
| ref 26, Lancet 2011, as described by ref 32 | 75% (n = 9) of 12 healthy participants | PMC4375779, L230 |
| ref 7, Brain 2018 (abstract only) | all 15 | PMID 29562312, L26 |
| ref 13, Lancet Neurol 2022 | "all 14 healthy volunteers"; the same paper's methods say 10 and 5 were recorded | PMC9476646, L323 and L294 |
| ref 25, Clin Neurophysiol 2011 | 5 of 5 | PMC3162107, L284 |
| ref 8, Brain 2011 (abstract only) | 14 controls "without exception" | PMID 21354974, L63 |

- [C] Control groups of this size cannot bound a false-positive rate tightly even if a no-task condition had been run with zero positives: zero of 16 leaves a one-sided 95% upper bound of 17.1% and zero of 5 leaves 45.1% (`work/extra_numbers_output.txt`). Those bounds span the range in which chance alone would generate the headline count (section 4.1).
- [S2] A 2026 article in Neurocritical Care that cites the study states: "CMD assessments are negative in up to 30% of healthy individuals and in more than 60% of patients who are overtly conscious with brain injury" (PMC13276824, L212). On false positives it lists validation strategies such as testing people known to be unconscious and says "they have not been directly tested, and are required to further validate the use of these tests and provide benchmarks for assessing their false-positive result rates" (L224).
- [S2] A 2025 implementation report states: "Independent validation of methods to assess CMD is not available." (PMID 39473967, L16; abstract only)

**Judgment.** [J] False negatives are well documented and large. False positives were not measured in this study. A later article states that they had not been tested directly by 2026. The article's statement that positives are "specific" (L366) is an interpretive stance and not a result.

### 4.3 Multiple comparisons, thresholds and analysis choices

- [S] Corrections for multiple comparisons are stated within fMRI (cluster-based) and within one of the two EEG approaches (across channels) (L361). [C] None is stated across tasks, sessions or techniques.
- [S] Repeated assessments were reduced by taking the "best response" and the "best score" (L362, L392). [C] Taking the best of several noisy tests favours positives. Taking the best CRS-R score moves participants out of the no-observable-response group, which works in the other direction for that group's size. The number of assessments set aside is unknown to the authors themselves (L392).
- [S] EEG artifacts were removed by staff "unaware of the findings from the behavioral assessment" (L361). [C] The text does not say that they were unaware of which task condition each segment belonged to. [J] A manual step sits inside a pipeline described as automated. I cannot assess its effect.
- [S] Sites used "heterogeneous strategies to acquire, analyze, and interpret data" (Discussion p4, L390). [C] So "a response" is not one test with one error rate. It is up to six local definitions pooled.
- [S] The group comparisons are "univariate and descriptive" (L391) and the abstract reports associations with age, time since injury and trauma without tests (L293).
- [C] Of the 14 unadjusted comparisons I computed, four have P values below an equal-split multiplicity threshold of 0.05/14: both techniques against one (in each behavioural group), trauma against non-trauma and the trend across the four bedside categories. The headline contrast between the two behavioural groups (P = 0.009) and the time-since-injury contrast (P = 0.054) do not (`work/final_checks_output.txt` item 11).

### 4.4 Who received which technique and why

- [S] Techniques depended on the site (L356). No participant-level reason is given.
- [C] In the no-observable-response group 33% (79 of 241) had both techniques yet they supply 60% (36 of 60) of the responders (Table 2, L491 to L494; section G of the output).
- [C] The headline 24.9% is a mix of 14.8% (one technique) and 45.6% (both). Had everyone been tested once at the single-technique rate the figure would be 14.8%, which is inside the "10 to 20%" the Introduction gives for earlier studies (L350). The authors say the same thing in words: "This finding may be due to our multimodal approach, which classified the participants who underwent assessment with both techniques on the basis of responses on either fMRI or EEG." (Discussion p2, L388)
- [C] The both-technique rate exceeds what two independent tests at the single-technique rates would give (45.6% against 28.6%; binomial test against 28.6% gives P = 0.002 while treating 28.6% as fixed). The same holds in the observable-response group (58.1% against 46.1%). So the both-technique participants differ in some further way: site, case mix, number of tasks or sessions, or pipeline.
- [S] The authors read the pattern as sensitivity: "the use of both imaging techniques appears to be a more sensitive approach than the use of one of the techniques alone" (Discussion p1, L387).
- [J] The pattern is what added sensitivity predicts and it is also what added false positives predict. A second test raises both. The data in the main text cannot separate the two because they contain no participant known to be unable to follow commands.

### 4.5 Agreement between the two techniques

- [S] "Kappa coefficients ranged from 0.09 to 0.15 for agreement between evidence of a response according to CRS-R findings and evidence according to fMRI or EEG findings and from 0.02 to 0.04 for agreement between evidence on the basis of fMRI findings and EEG findings (Tables S10 and S11)." (Results > Agreement p1, L384)
- [S] The authors' explanation: low agreement "may have been due to fluctuations in conscious awareness in the participants or to differences in the underlying paradigm assessed by each technique" (Discussion p6, L392).
- [C] Enumeration of every 2 by 2 table compatible with the main-text counts (`work/kappa_enumeration_output.txt` part 1). If the printed fMRI-against-EEG kappa is the ordinary chance-corrected agreement within the both-technique subgroup, then:
  - no observable response (79 tested with both; 36 positive on at least one): at most 6 were positive on both. At least 30 of the 36 were positive on one technique and negative on the other.
  - observable response (43 tested with both; 25 positive on at least one): at most 6 positive on both.
  - pooled (122; 61 positive on at least one): at most 12 positive on both.
  - If the kappa were as high as 0.15 the bound for the first group would rise only to 8 (part 4).
- [C] Under independence with equal per-technique rates the expected number positive on both is 5.4 in each group (`work/extra_numbers_output.txt`). The printed kappa is what two unrelated tests would produce.
- [C] Benchmark inside the study: in the observable-response group everyone can follow commands by definition, yet the two techniques agree no better than chance there too. So near-zero agreement can arise from low sensitivity alone and is not by itself proof of false positives.
- [C] For the no-observable-response group a simple two-class model shows what near-zero agreement requires (`work/kappa_enumeration_output.txt` part 3; `work/final_checks_output.txt` item 9). If the tests were perfectly specific and only about half of this subgroup could follow commands, positives would cluster in the able half and kappa would be high (0.95 at 46% able, 0.29 at 60% able). A kappa near zero with perfect specificity needs nearly everyone in the subgroup to be able. Otherwise it needs a false-positive probability close to the positive rate itself.
- [C] Precision limits this argument. With 79 participants the standard error of kappa is about 0.11, so a value of 0.12 (specific tests, low sensitivity, about three quarters able) cannot be told apart from 0.03, while 0.29 and above can (`work/final_checks_output.txt` item 10).
- [J] The agreement data rule out the reading "specific tests detecting a minority who are covertly able". They leave three readings: most of the bedside-unresponsive participants tested twice were able and each test caught about a quarter of them; or a large share of positives are false; or capacity fluctuated between the two test occasions. For at least 30 of 36 dual-tested responders there is no cross-technique confirmation. All of this is conditional on what Tables S10 and S11 actually tabulate, which I could not see.

### 4.6 Time since injury, etiology, site differences and selection

**Time since injury.**
- [S] Median time from injury to CRS-R was 10.7 months in responders and 4.3 months in non-responders without observable response (Table 2, L500). The abstract says the finding "was associated with ... longer time since injury" (L293).
- [C] Under 28 days the rate was 12/72 = 16.7% and at 28 days or more it was 48/169 = 28.4% (difference 11.7 points, interval 0.8 to 22.7, exact-test P = 0.07). In the observable-response group the direction reverses (55.6% early against 35.1% late).
- [S] "All the participants with chronic brain injury had survived their initial illness or injury and had access to a research facility with advanced fMRI and EEG capabilities. This survival bias may reflect greater cognitive reserve and resilience over time among the participants." (Discussion p4, L390)
- [S2] A 2026 individual-participant meta-analysis found that "Time since injury, diagnostic modality and task paradigms were not independently associated with CMD detection" (PMC13428172, L148) and describes earlier time associations as "likely reflecting survival and case‐mix effects rather than a true temporal relationship" (L391).
- [J] Time since injury is tangled with site (intensive care sites against chronic-care sites), with technique and with who survives. The study cannot say that covert responding becomes more common with time.

**Etiology.**
- [C] Rates without observable response: trauma 36.1%, cardiac arrest or hypoxia 8.9%, haemorrhage or stroke 18.8%, other 20.0% (section 3.5). The same ordering of trauma above cardiac arrest appears in the observable-response group (44.1% against 8.3%).
- [S2] The meta-analysis reports the same direction: lower detection in anoxic (odds ratio 0.35, 95% CI 0.23 to 0.55) and cerebrovascular injury than in traumatic injury after adjustment (PMC13428172, L148). It is not fully independent of the article because part of the same participants are in both (see Selection).

**Site.**
- [S] Site percentages ranged "2 to 45%" (Discussion p4, L390). Per-site counts are in Table S7 (NR-S).
- [S2] "the frequency of CMD across sites varied drastically (from as low as 2% in Paris to as high as 45% in New York), making it difficult to ascertain what percentage of patients retain these abilities or to draw firm epidemio-logical conclusions" (PMC13276824, L196).
- [C] A pooled percentage across sites that range from 2% to 45% is a weighted average whose value depends on how many participants each site contributed. It is not an estimate for any defined population.

**Selection.**
- [S] Convenience sample (L292, L387). Exclusion of previous neurologic or psychiatric disease and of contraindications to the techniques (L356). 125 of 478 database entries excluded (L374).
- [S2] The meta-analysis states that "single subjects' data on 170 of the 353 subjects presented in [the article under review] were extracted from other studies" (PMC13428172, L403). [C] That is 48.2%.
- [J] The claim that the rate is "higher than previous estimates" (L387) compares the pooled data with earlier studies that contributed about half of the same people. It is not an independent replication. Selection could run upward (referral of promising chronic cases to specialist centres, earlier publication of positive cases) or downward (sedated acute patients). The main text gives no way to tell.

**Bedside classification.**
- [S] One behavioural classification per participant based on the best CRS-R score, within 7 days of imaging (L362, L392). [S] "behavioral fluctuation is common among patients across all disorders of consciousness" (Discussion p3, L389).
- [C] The body says nothing about sedation, hearing loss or aphasia at the time of either assessment (zero occurrences of the terms; `work/final_checks_output.txt` item 2).
- [J] Some of what is counted as a dissociation between behaviour and imaging may be bedside under-detection that repeated standard examinations would have removed. That would still be awareness. It would not be awareness without behavioural signs.

### 4.7 Which results depend on which choices

| Result | Choice it depends on | Size of the dependence |
|---|---|---|
| Headline 25% | Counting either technique and who received both | 14.8% with one technique, 45.6% with both [C] |
| Headline 25% | Treating MCS-minus as "unresponsive" together with coma and vegetative state | 20.0% in coma or vegetative state, 31.7% in MCS-minus; 32 of the 60 are MCS-minus [C] |
| Headline 25% | Site mix | 2% to 45% across sites [S] L390 |
| Headline 25% | Best-response rule and number of tasks | unknown (NR-S); expected chance responders range from 16 to 57 as uncorrected tasks go from 1 to 4 [C] |
| Reading 25% as a share of people who are aware | Assumed specificity and sensitivity | implied share able to follow commands runs from 0 to about two thirds (section 6.1) [C] |
| "one in four ... as compared with one in three" | Rounding; technique mix | 24.9% against 38.4%; stratified odds ratio 0.55 against crude 0.53, so technique mix does not create the gap [C] |
| "more common than previously realized" | Either-technique rule; comparison set; shared participants | single-technique rate 14.8% sits inside the earlier 10 to 20% [C]; about half of participants were in earlier studies [S2] |
| Association with longer time since injury | Group and cut-point | interval nearly touches zero; direction reverses in the other behavioural group [C] |
| Association with trauma | None found | present in both behavioural groups; P = 0.0003 without observable response [C] |
| Low agreement between techniques | What Tables S10 and S11 tabulate | NR-S |

### 4.8 Competing explanations for a positive result in a bedside-unresponsive participant

- **E1** Covert command-following: the participant understood the instruction and did the task with awareness.
- **E2** Statistical false positive: chance, multiplicity, best-of-several selection or a null model that does not fit patient recordings.
- **E3** Non-volitional response: brain activity evoked by hearing the instruction without intentional compliance.
- **E4** Bedside under-detection: the participant could at times follow commands overtly and the single behavioural classification missed it.
- **E5** Artifact locked to the task timing (movement, muscle, arousal changes).

What each explanation expects for the patterns that can be seen in the main text ([J] throughout; the patterns themselves are [C] from section 3.5 and 4.5):

| Observed pattern | E1 | E2 | E3 | E4 | E5 |
|---|---|---|---|---|---|
| Rate rises with bedside level (20%, 32%, 34%, 49%) | expected | not expected unless site or technique mix differs by level | expected | expected | possible if movement rises with level |
| No step between MCS-minus and MCS-plus | needs many covert followers in MCS-minus | neutral | expected | expected | neutral |
| Lowest after cardiac arrest, highest after trauma | expected | not expected unless confounded by site | expected | expected | neutral |
| Higher rate in visible command-followers within each technique stratum | expected | not expected | expected | expected | possible |
| fMRI and EEG agree no better than chance | only with low sensitivity and most participants able, or fluctuation | expected | unclear | expected with fluctuation | expected |
| Both-technique rate above two independent chances | needs site or case-mix difference | needs more tasks or looser pipelines at those sites | needs site difference | needs site difference | needs site difference |

[J] The gradients across bedside level and etiology show that the tests carry real information about the state of the brain. That counts against E2 as the sole explanation. They do not separate E1 from E3 or E4. The agreement data count against a clean E1 with a specific test and a minority of able participants. Nothing in the main text bears on E5.


## 5. What happened next (step 4)

**What was searched.** Europe PMC through its REST service on 18 December 2026 (queries and raw results in `src/epmc_*.json`; query strings are listed in Appendix A). PubMed itself could not be searched because its pages returned a browser check and its programmatic host was not reachable (section 9). The publisher's site and Crossref were not searched.

| Question | Where searched | Result |
|---|---|---|
| Correction, erratum, retraction or expression of concern linked to the record | Europe PMC core record for PMID 39141852, field commentCorrectionList | none linked (field is null). For comparison 17 of the 28 records in the same journal issue carry such links (`src/epmc_q_nejm_issue.json`), so the field is populated for this journal |
| Erratum notices in the journal mentioning the topic or first author | Europe PMC, journal ISSN + type "Published Erratum" + topic words, August 2024 to December 2026 | searched, none found (0 hits; `src/epmc_q_erratum2.json`) |
| Letters to the editor or editorial in the same journal | Europe PMC, journal ISSN + topic phrases; + type "Letter"; + title words | searched, none found. The only record on the topic in that journal is the article itself. Two letters retrieved by the broader query concern an unrelated case record (`src/epmc_q_nejm_any.json`, `src/epmc_q_nejm_letters.json`, `src/epmc_q_nejm_titles.json`). A webcast titled "Brain Injury and Consciousness: ITT Episode 38" appeared in the same journal in 2024 (PMID 39321359); I did not open it |
| Comments, letters and editorials elsewhere that cite the article | Europe PMC, CITES:39141852_MED restricted to comment, letter, editorial and erratum types | 5 records (`src/epmc_q_cites.json`). One is a letter in Linacre Q 2025 titled "Cognitive Motor Dissociation and Spiritual Physical Association" (PMID 39664617, PMC11629342). It has no abstract and its full text could not be retrieved, so its content is not verified. The other four are three editorials and one letter whose titles concern other topics (existential uncertainty after brain injury, artificial intelligence in neurocritical care, prognostication after cardiac arrest, a pupillary reflex); not opened |
| All citing records | Europe PMC citations list | 153 records listed (`src/epmc_citations_p1.json`). I screened titles and opened 16 in full text (Appendix A). The other 137 were not opened |
| Publisher's correction notices and correspondence pages | not searched | host not reached |
| PubMed "comment in", "erratum in" and "update in" links | not searched directly | Europe PMC mirrors these links for MEDLINE records and shows none |

**Follow-up studies and critiques among the opened records.**

- **Individual-participant meta-analysis** (Eur J Neurol 2026, PMID 42538749, PMC13428172). [S2] 56 studies with 1248 patients; lower detection in anoxic and cerebrovascular injury than in trauma; higher in MCS-minus than in unresponsive wakefulness syndrome (odds ratio 1.50, 95% CI 1.02 to 2.23); "Time since injury, diagnostic modality and task paradigms were not independently associated with CMD detection" (L148). [S2] It excluded the article under review for lack of single-subject data while noting that 170 of its 353 participants were already in other included studies (L403). [S2] It names as a limitation that "important confounders (e.g., sedation status, timing of assessment relative to injury, suspected severe language deficits, and clinical severity) were inconsistently reported and could not be fully adjusted for" (L403). [J] It agrees with the article on etiology and on MCS-minus. It contradicts the abstract's association with time since injury. It is not an independent replication because participants overlap. It does not measure false positives.
- **Epistemic critique** (Neurocrit Care 2026, PMID 41168613, PMC13276824). [S2] States the site range and says it makes it "difficult to ascertain what percentage of patients retain these abilities or to draw firm epidemio-logical conclusions" (L196). States the miss rates in healthy and overtly conscious people (L212). States that tests of false-positive rates "have not been directly tested" (L224).
- **Two bedside optical-imaging studies in intensive care** (functional near-infrared spectroscopy; a different technique). [S2] Ann Neurol 2025, PMID 41147937, PMC12682940: 8 of 32 (25%) bedside-unresponsive patients classified as responders; "We found no association between covert awareness and 3‐month functional outcomes" (L245); "we did not estimate the sensitivity, specificity, or false positive rate of the method. As such, no conclusions can be drawn about whether positive fNIRS responses truly reflect awareness or predict recovery." (L389). [S2] Neurocrit Care 2025, PMID 40551064, PMC12819456: activation in 18 of 19 controls and in 8 of 23 clinically unresponsive patients (L268; that abstract prints "18 (96%)" where 18/19 is 94.7%). [J] Similar percentages with another technique are not a replication of the fMRI and EEG result and neither study measured false positives.
- **Statements on clinical readiness.** [S2] A 2025 intensive-care roundtable report: "These techniques have not yet been standardised or validated for routine clinical application, limiting their current utility in bedside diagnosis." (PMC12852174, L539). [S2] A 2025 implementation report: "Independent validation of methods to assess CMD is not available." (PMID 39473967, L16). [S2] A 2026 conceptual article: "brain activation alone cannot be taken as definitive evidence that a patient comprehended the task or intentionally complied with the command" (PMC13598963, L275).
- **Restatements stronger than the source.**
  - [S2] "up to 1 in 4 patients who are clinically unresponsive on bedside examination and diagnosed with UWS may demonstrate willful modulation of brain activity in response to command" (Front Neurol 2026, PMC13253290, L183, citing the article as its ref 4). [C] The article's rate for coma or vegetative state is 20.0% and 32 of its 60 cases were MCS-minus.
  - [S2] "These data establish that a meaningful minority of patients who appear unconscious are in fact capable of willful activity, subjective experience, and capacity for functional recovery that routine examination does not detect." (JAMA 2026, PMC13282714, L180, citing the article as its ref 12 among others). [J] "Establish" goes beyond the article, which has no measure of subjective experience and no recovery data.
  - [S2] "Up to one-quarter of coma or vegetative state/behaviourally unresponsive syndrome patients may be conscious" (Brain 2025, PMC12677022, L200; a summary statement in an article that cites the study). [C] Same point as the first item.
- **Replication with the same methods and a measured false-positive rate:** searched among the 16 opened records and the titles of all 153 citing records; none found. Not searched beyond Europe PMC.

## 6. What the evidence establishes, claim by claim (step 5)

**The standard applied.** For each claim I ask what the study measured, what extra premises the inference needs and whether I would treat the evidence the same way had the count come out the other way. The symmetric test is written out in section 6.6.

### 6.1 Awareness in people who are unresponsive at the bedside

**What the source reports.**
- [S] 60 of 241 participants without observable command-following were classified as responders on fMRI, EEG or both (Abstract > Results, L293; Results > No observable response p1, L378).
- [S] The definition of the finding is operational: no bedside command-following plus an imaging response (L365).
- [S] The category MCS-minus is defined as "the presence of signs of conscious awareness, such as visual pursuit, without responses to commands or intelligible verbal output" (L365). The source calls coma and vegetative state "an unconscious state" (L365).
- [S] The authors treat positives as specific by interpretation (L366) and write of a patient who "is aware" when discussing families and clinical teams (Introduction p2, L350).

**What follows by calculation or argument.**
- [C] 32 of the 60 (53.3%) were MCS-minus, a category the source itself defines by signs of awareness. The count for participants classified as unconscious at the bedside is 28 of 140 (20.0%, interval 14.2 to 27.4).
- [C] Going from "classified as responder" to "aware" needs three further premises, none tested in the study:
  1. the classification is not a false positive (section 4.1 and 4.2);
  2. a true task-locked brain response reflects intentional compliance and not an automatic reaction to the spoken words;
  3. intentional compliance with a command entails conscious awareness.
- [C] Going from "60 of 241 in this sample" to a rate among bedside-unresponsive people in general needs a fourth premise: that a convenience sample pooled across sites with rates from 2% to 45% represents some population.
- [C] The article's two interpretive claims imply a much larger figure than the one it reports. If positives are specific and if covert followers are detected no more often than visible followers (38.4%), then the share of the 241 able to follow commands is 0.249/0.384 = 65% (about 156 people). For coma or vegetative state alone it is 52%. With a 5% false-positive probability per technique the figure is 58%. With per-participant false-positive probabilities of 0.15, 0.20 and 0.25 it falls to 42%, 27% and 0% (`work/final_checks_output.txt` item 9; `work/recompute_output.txt` section I).
- [C] So the published counts fit any share of covertly able participants between none and about two thirds, depending on a specificity that was not measured.

**What I judge.**
- [J] Existence. The study gives moderate support to the statement that some people without bedside command-following produce brain responses tied to spoken task instructions. The support comes less from the count of 60 than from the gradients: rates fall with lower bedside level and with anoxic injury, in both behavioural groups, which pure noise would not do. This support is conditional on those gradients not being produced by site differences, which Table S7 might settle and which I could not see.
- [S2] Outside this study, an earlier report cited as ref 3 states that "One patient was able to use our technique to answer yes or no to questions during functional MRI; however, it remained impossible to establish any form of communication at the bedside." (PMID 20130250, L68; abstract only). [J] Correct answers to questions are a stronger kind of evidence about an individual than a single task-against-rest contrast, because the chance level can be worked out directly. The article under review reports no data of that kind.
- [J] Awareness. Whether those responses show awareness depends on premises 2 and 3, which are arguments about the tasks and not findings of this study. Premise 3 is the same premise used at the bedside, where following a command is taken as a sign of consciousness. Premise 2 is contested in an opened later source (PMC13598963, L275).
- [J] Quantity. "One in four" is the proportion of test-positives in this sample under this decision rule. It is not an estimate of how many bedside-unresponsive people are aware. The true share could be lower (false positives) or far higher (misses). The study cannot say which.
- [J] Individuals. For a single participant a positive result has unknown predictive value and a negative result is close to uninformative, since 62% of people who visibly follow commands test negative.
- **Alternative explanations:** E2 to E5 in section 4.8.

### 6.2 Diagnosis

- [S] "Although standardized behavioral evaluation remains the reference standard for detecting a response to commands at the bedside, the use of task-based fMRI and EEG can improve detection" (Discussion p1, L387).
- [S] The authors call for "standardization, validation, and simplification" before clinical integration (Discussion p7, L393) and note that "Large-scale validation studies are needed" (Discussion p5, L391).
- [C] The study shows that the bedside scale and the imaging classification disagree in both directions: 60 of 241 positive without bedside response and 69 of 112 negative with bedside response; kappa 0.138 over all 353.
- [C] Diagnostic accuracy cannot be computed because there is no reference standard for awareness that is independent of both behaviour and imaging. "Improve detection" assumes that the extra positives are true.
- [J] The study bears on diagnosis by showing that the two kinds of assessment often disagree. It does not show which is right when they disagree. It supports the modest statement that a bedside classification of "no command-following" is not proof of absent command-following capacity. That statement is also supported from within the behavioural literature the article cites on fluctuation and repeated examination (refs 34 to 36, L450 to L452; not opened).

### 6.3 Prognosis

- [S] The article contains no outcome data. Its only statements on outcome are a citation ("Detection of cognitive motor dissociation has been associated with more rapid recovery and better outcomes at 1 year after injury. [refs 11, 13]", Introduction p2, L350) and a call for "further study to explore whether its detection can lead to improved outcomes" (Discussion p7, L393).
- [C] The strings "prognos" and "follow-up" do not occur in the body.
- [S2] Ref 13 (Lancet Neurol 2022; one intensive care centre; 193 patients): "At 12 months, 11 (41%) CMD and 17 (10%) non-CMD patients had recovered (OR 6.0, 95%-CI 2.4–15.1, P<0.001)." (PMC9476646, L329). "Patients that underwent withdrawal of life sustaining therapies were censored and death was treated as a competing risk." (L213)
- [S2] Ref 11 (N Engl J Med 2019; abstract only): 16 of 104 (15%) with EEG activation; "At 12 months, 7 of 16 patients (44%) with brain activation and 12 of 84 patients (14%) without brain activation had a GOS-E level of 4 or higher" (PMID 31242361, L21).
- [S2] The 2025 optical-imaging study found no association with 3-month outcome in 32 patients (PMC12682940, L245).
- [J] The article under review adds nothing to the question of prognosis. The prognostic evidence cited comes from two acute-care EEG cohorts, each from a single intensive care unit (PMC9476646, L284; PMID 31242361, L21), in which most positive patients still did not reach the favourable outcome (16 of 27 and 9 of 16). Whether the two cohorts share patients was not checked. Those cohorts concern patients days after injury, whereas the present sample had a median of 7.9 months since injury (Table 1, L468), so even those results do not transfer directly.

### 6.4 Withdrawal of life-sustaining treatment and mortality

- [S] One sentence, in the Introduction, as motivation: "The failure to identify cognitive motor dissociation in patients with disorders of consciousness could affect decisions related to the withdrawal of life-sustaining treatment, goals of care, and clinical management." (Introduction p1, L349)
- [C] The study reports no decision about treatment, no death and no survival time. The strings "died", "death" and "mortality" do not occur in the body; "withdrawal" occurs once, in the sentence above (`work/final_checks_output.txt` item 2).
- [S] Chronic participants were survivors by construction (Discussion p4, L390).
- [C] Any statement of the form "a quarter of patients from whom treatment is withdrawn are aware" needs premises the study does not supply: that the rate applies to patients for whom withdrawal is being considered (mostly acute patients, where this study's rate under 28 days was 12/72 = 16.7% with an interval of 9.8 to 26.9); that a positive test means awareness (section 6.1); and, for any claim about deaths, an outcome model.
- [S2] In the 2025 optical-imaging study, of 8 test-positive patients "The remaining 4 covertly aware patients did not regain behavioral awareness and died after the withdrawal of life‐sustaining therapies while in the ICU. The median number of days between the time of testing and withdrawal of life‐sustaining measures was 5 (interquartile range 4.5)." (PMC12682940, L382)
- [S2] The 2026 JAMA article on organ donation after circulatory death, which leans on the study, itself says: "Because empirical data linking advanced neurological testing to downstream WLST and controlled donation outcomes remain limited, these suggestions reflect a risk-informed approach warranting studies" (PMC13282714, L186).
- [J] The study does not bear on whether detecting such responses changes decisions or mortality. It bears indirectly on one premise of such decisions, namely that bedside unresponsiveness equals absent awareness. There it gives the qualified support described in section 6.1. An argument for caution in the face of uncertainty can be built on it. A claim that treatment withdrawal ends the lives of people who would have recovered cannot.

### 6.5 Dependence of consciousness on brain function; consciousness at or after death

**Dependence on brain function.**
- [S] The study's only evidence of covert cognition is brain activity: fMRI activation in "prespecified brain regions of interest" and EEG power changes or classifier output (L361). The dissociation in the name is between cognition and motor output (Introduction p1, L349).
- [C] The design therefore presupposes that awareness, if present, shows up as task-related brain activity. A participant counted as aware is one whose brain was measurably doing the task. The study has no measure of awareness that is independent of brain activity and behaviour.
- [C] The rates run in the direction expected if the capacity tracks how much brain function is preserved: lowest after cardiac arrest or hypoxia (8.9% and 8.3% in the two groups), highest after trauma, rising with bedside level (section 3.5).
- [J] This is weak circumstantial support for dependence and it cannot be more. Etiology and bedside level are coarse stand-ins for brain function and are confounded with site. A view on which consciousness does not depend on the brain makes no prediction about fMRI or EEG task responses, so the study cannot test it. What the study does not show is any case of awareness in the absence of brain function. Every positive case is by construction a case of organised brain activity without outward behaviour.

**Consciousness at or after death.**
- [C] Every participant was alive and under assessment for a disorder of consciousness. No participant is described as meeting criteria for death by neurological or circulatory criteria; the phrase "brain death" does not occur in the body. No death is recorded. The category "cardiac arrest or hypoxia" is a cause of injury in living participants who were assessed afterwards and not a state at the time of testing (Table 1, L470 to L474). For the whole sample the median time from injury to assessment was 7.9 months (Table 1, L468). Timing by etiology is not reported.
- [J] The study has no bearing in either direction on whether consciousness exists at or after death. Using it for that purpose needs the premise that a dissociation between awareness and movement in a living person with task-responsive cortex extends to a state without brain function. Nothing in the study speaks to that premise. Equally, the study is not evidence against such claims. It is silent on them.
- [S2] The later JAMA article discusses awareness in living patients "at the threshold of death" during treatment withdrawal before death is declared (PMC13282714, L188). [J] That is a claim about the living, it is an extrapolation from the acute-care literature and it is not a finding of the article under review.
- A letter titled "Cognitive Motor Dissociation and Spiritual Physical Association" cites the study (PMID 39664617). I could not open it and say nothing about its argument.

### 6.6 The same standard in both directions

| Claim | Had the result been the opposite, what would I have said | So what I say of the actual result |
|---|---|---|
| Some bedside-unresponsive people are covertly aware | Had 0 of 241 tested positive I would not have accepted that as showing absence of awareness, because 62% of visible command-followers test negative and specificity and sensitivity are unvalidated | 60 of 241 positive does not show presence of awareness in a known number either, because the false-positive rate is equally unvalidated. Only the gradients add support |
| The rate is about one in four | Had the pooled rate been 5% I would have said it depends on site mix, technique mix and decision rule | The same applies to 25%. It is a property of this sample and rule |
| Two techniques are more sensitive than one | Had the both-technique rate been lower I would have looked for site and case-mix differences before concluding anything | The same differences must be excluded before reading 45.6% against 14.8% as sensitivity |
| Awareness tracks brain function | Had anoxic injury shown the highest rate I would not have taken that as evidence against dependence, because etiology is a coarse and confounded stand-in | So the observed ordering is only weak support for dependence |
| Consciousness at or after death | No result of this study, in either direction, would have borne on it | No bearing |
| Prognosis and treatment withdrawal | No result of this study could have informed these, since no outcomes were collected | No bearing beyond the premise discussed in 6.1 |

## 7. The single most informative next observation (step 6)

**The observation.** A negative-control table. For every site and each technique: the number of participants classified as responders when that site's unchanged automated pipeline and unchanged decision rule (all tasks, the same choice of best response, either technique) are run on control recordings from the same participants in which following the command is not possible. The cleanest version uses recordings with the spoken cues present but carrying no task (matched sham instructions), analysed by staff blind to condition. A first approximation needs no new data: rerun each pipeline on the existing recordings after permuting task labels in a way that respects the block structure and then count responders under the full decision rule.

**Why this one.** Every reading of the headline number turns on the per-participant false-positive probability under the real pipelines in real patient recordings (sections 4.1, 4.5 and 6.1). It is the one quantity that the main text does not give and that moves the implied share of covertly able participants across its whole range.

**What each explanation predicts for the table.**

| Explanation | Predicted responder rate under the control condition | Consequence |
|---|---|---|
| E1 covert command-following with specific tests | at or below the nominal level: about 5% per technique, so about 16 of 241 under the full rule | about 44 or more of the 60 stand as real task responses; attention then moves to premises 2 and 3 of section 6.1 |
| E2 statistical false positives | close to the task-condition rates: roughly 13 to 18% per single technique and about 46% with both | the headline is not distinguishable from noise |
| E3 non-volitional response to hearing the cues | near nominal under label permutation but elevated under matched sham cues | the two versions of the control separate E3 from E1 |
| E5 artifact locked to cue timing | elevated under sham cues; pattern differs by technique and by site | points to specific pipelines |
| E4 bedside under-detection | near nominal (the responses are real) | not separated from E1 by this table; needs serial bedside examinations around the test |

[J] No single observation separates all five. I choose this one because it decides between "mostly real" and "mostly spurious", which is the fork on which every downstream claim depends. E4 does not threaten the claim of awareness. It only changes whether the awareness was truly hidden from a careful examiner.

[S2] A 2026 article proposes checks of the same kind (testing people known to be unconscious, among others) and states that they "have not been directly tested" (PMC13276824, L224). I arrived at the choice from the arithmetic in section 4 and note the agreement.

**Second choice, already existing.** The supplement's own per-site table (Table S7) and the fMRI-by-EEG tables by bedside category (Tables S8 to S11) would complete table X3 and would show whether the gradients of section 3.5 survive within sites. They would not settle specificity.


## 8. Not verified

| Item | What was tried | Status |
|---|---|---|
| Supplementary Appendix (Tables S1 to S11, Figures S1 to S6): site list and site criteria, tasks per site, thresholds, per-site rates, per-technique results by bedside category, CRS-R score distributions, kappa tables, representativeness table | PMC file URL for the PDF named in the XML (bot check page returned); Europe PMC supplementary-files service (17 requests: server errors plus three replies stating that the article "is not open access one"); Europe PMC website and its file repository paths (bot check); Europe PMC bulk file host and an institutional repository link (hosts not reachable) | **Not obtained.** Every NR-S cell in this report follows from this |
| Article PDF and page-level locators | PMC PDF URL (bot check); Europe PMC PDF render (bot check) | Not obtained. Locators are section, paragraph and line of the XML rendering |
| Figure 1 image (flow diagram) and Figure S1 to S6 | PMC image URLs (bot check) | Not obtained. Figure 1 legend was read |
| PMC version 1 (manuscript EMS197475) and differences between versions 1 and 2 | PMC OAI service with a versioned identifier (rejected as badly formed) and with the instance identifier (not found); Europe PMC repository link (reported as expired or invalid) | Not obtained. Only version 2 was analysed |
| Publisher's version of record, publisher's correction and correspondence pages, disclosure forms, protocol | DOI resolved to the publisher's address; the publisher's host was not reached | Not verified. The PMC text and the MEDLINE abstract agree for the abstract only |
| PubMed record page and its linked-notice fields | PubMed page (browser check); programmatic PubMed host (not reachable) | Not searched directly. Europe PMC's copy of the MEDLINE record was used |
| Crossref, Retraction Watch, PubPeer, preprint servers | not attempted | Not searched |
| Which six sites, and which pipeline each used | main text and acknowledgment read | Not verified (Tables S2 and S3) |
| Whether the EEG method that the cited reanalysis found invalid was used at any site | main text read | Not verified |
| What the kappa ranges 0.09 to 0.15 and 0.02 to 0.04 are computed over | main text read; enumeration under one stated reading | Not verified (Tables S10 and S11). The bounds in section 4.5 hold only under that reading |
| Medians and interquartile ranges; the text-against-table mismatch in section 3.7 item 1 | no individual data published | Not reproducible |
| Whether the confidence intervals mentioned in the methods exist anywhere | main text and tables read | Not verified |
| Full text of the letter in Linacre Q (PMC11629342), of the 2025 implementation report (PMC11515113) and of one further citing record (PMC13191150) | PMC OAI service returned "cannotDisseminateFormat" | Not opened. The implementation report was read as abstract only. The letter has no abstract |
| Full text of cited refs 3, 6, 7, 8, 10, 11, 12, 19, 26, 28, 30, 31 and 34 to 36 | PMC OAI service for those with PMCIDs (five returned "cannotDisseminateFormat"); others have no PMC copy | Abstracts only for refs 3, 7, 8, 10, 11, 12, 26, 28, 30 and 31 (`work/validation_abstracts.txt`). Refs 6, 19 and 34 to 36 not opened at all |
| The 137 citing records that were not opened | titles screened only | Content not verified |
| The discrepancy between 156 and 153 citing records in Europe PMC | noted | Not resolved |
| Sampling error of my own statistics under clustering by site | not possible without per-site data | All intervals and P values in section 3.5 ignore clustering and are too narrow to an unknown degree |

## 9. Tools and access

**Tools used.** Command-line `curl` through the session's preconfigured proxy for all downloads. Python 3 standard library only, run with `python3 -I`, for parsing and all calculations (no third-party statistics package; the interval, test, kappa and enumeration code is in `work/recompute.py`, `work/kappa_enumeration.py`, `work/extra_numbers.py` and `work/final_checks.py`). `sha256sum` for checksums. No plotting library was available, so the rate display is plain text.

**Services that answered.**
- PMC OAI-PMH service at `pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/`: full JATS XML for the article and for 21 other records; an explicit "cannotDisseminateFormat" error for 8 records.
- Europe PMC REST service at `www.ebi.ac.uk/europepmc/webservices/rest/`: search, citations and references endpoints.
- `doi.org` handle lookup.

**Unavailable or blocked.** The full log with every URL is `work/attempts/access_log.md`.
- `pmc.ncbi.nlm.nih.gov` article pages, PDFs, supplementary PDF and figure image: bot check (challenge page).
- `europepmc.org` website pages, PDF render and file paths: bot check (HTTP 403 challenge).
- Europe PMC REST `fullTextXML` endpoint: HTTP 500 on 6 tries, also for two unrelated open-access records, so a service fault on the day.
- Europe PMC REST `supplementaryFiles` endpoint: HTTP 500 or 503 on 14 of 17 tries; three replies said the article "is not open access one".
- `pubmed.ncbi.nlm.nih.gov`: browser check.
- `eutils.ncbi.nlm.nih.gov`, `www.ncbi.nlm.nih.gov`, `ftp.ebi.ac.uk`, an institutional repository host: refused by the proxy.
- Publisher site: not reached.

**One request to disclose.** My very first request to the PMC article page was sent with a browser-style client identifier and returned the page. Shortly afterwards the default client was shown a bot check on the same address. I then deleted that page copy without using any of its content, kept only its checksum (`work/attempts/pmc_article_browserUA.sha256`) and made no further request with a non-default client identifier. Nothing in this report comes from that page. All article content comes from the OAI service.

No change to network, permission or environment settings was requested. No login or paywall was bypassed. Text inside downloaded files was treated as data only.

## 10. Files beside this report

| Path | Content |
|---|---|
| `src/PMC7617195_oai_pmc.xml` | primary source (version 2 author manuscript, JATS XML) |
| `src/epmc_*.json` | Europe PMC record, citing list, reference list and search results |
| `src/secondary/`, `src/cited/` | XML of citing and cited records obtained through the OAI service (including the short error replies for records that could not be served) |
| `work/xml2txt.py`, `work/article_text.txt`, `work/body_only.txt` | tagged plain-text rendering used for all locators; body-only text used for term counts |
| `work/secondary_txt/`, `work/cited_txt/` | renderings of the other opened records |
| `work/validation_abstracts.txt` | abstracts of cited method studies and selected citing records, from Europe PMC |
| `work/recompute.py`, `work/recompute_output.txt` | flow, Tables 1 to 3, rates, intervals, tests, technique dependence, chance analysis, corrected prevalence, kappa |
| `work/crosstab_tables.py`, `work/crosstab_tables.md` | count tables X1 to X5 |
| `work/kappa_enumeration.py`, `work/kappa_enumeration_output.txt` | bounds on double positives from the printed kappa; two-class model |
| `work/extra_numbers.py`, `work/extra_numbers_output.txt` | exclusion shares, healthy-participant intervals, control-group bounds |
| `work/final_checks.py`, `work/final_checks_output.txt` | checksums, term counts, coma or vegetative state bounds, joint implication, kappa precision, multiplicity check |
| `work/compare_abstracts.py`, `work/compare_abstracts_output.txt` | MEDLINE abstract against PMC abstract |
| `work/text_bars.py`, `work/text_bars.txt` | plain-text rate display |
| `work/author_overlap.py`, `work/author_overlap_output.txt` | counts of shared author surnames between the article and opened sources (counts only) |
| `work/make_file_table.py`, `work/file_table.md` | Appendix A |
| `work/manifest_sha256.txt` | checksums of all files in `src/` |
| `work/fetch_oai.sh`, `work/fetch_log_secondary.txt`, `work/fetch_log_cited.txt`, `work/citing_context.py`, `work/ref_pmids.txt` | retrieval script and logs; helper that prints paragraphs citing the article; PMIDs of the article's references |
| `work/attempts/` | access log and saved error replies |

## Appendix A. Downloaded files: URL, version and SHA-256

Generated by `work/make_file_table.py`. Europe PMC search URLs are rebuilt from the request block echoed inside each saved file, so parameter order may differ from what was typed. One query contained the first author's surname, shown here as a placeholder. Files of 478 bytes are the service's error replies for records it would not serve.

| File (under src/) | What it is | URL requested | Version or record state | Bytes | SHA-256 |
|---|---|---|---|---|---|
| PMC7617195_oai_pmc.xml | N Engl J Med 2024; PMID 39141852; "Cognitive Motor Dissociation in Disorders of Consciousness" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:7617195&metadataPrefix=pmc | PMC7617195.2; OAI datestamp 2024-12-10; retrieved 2026-12-18T23:13:54Z | 103985 | `959ee7d999ddf65555948fc25293d326164568496d86461073177f1d28dc46a4` |
| cited/PMC3044833_oai_pmc.xml | PMC3044833: no full text: OAI error cannotDisseminateFormat | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:3044833&metadataPrefix=pmc | not obtained | 478 | `4ce3cbf6e5c0f37a5754775375f9a9cda45f1d7457ff41fcc91e0cd899dbc68b` |
| cited/PMC3162107_oai_pmc.xml | Clin Neurophysiol 2011; PMID 21514214; "Determination of awareness in patients with severe brain injury using EEG power spectral analysis" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:3162107&metadataPrefix=pmc | PMC3162107.1; OAI datestamp 2012-11-01; retrieved 2026-12-18T23:23:17Z | 116881 | `dc09f7246506fd699c556230240118f56f7fe145d4b4142a24adef9f0647e131` |
| cited/PMC3641526_oai_pmc.xml | Lancet 2013; PMID 23351802; "Reanalysis of “Bedside detection of awareness in the vegetative state: a cohort study.”" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:3641526&metadataPrefix=pmc | PMC3641526.1; OAI datestamp 2013-05-02; retrieved 2026-12-18T23:23:19Z | 31100 | `9a11e478aa1f694cebdf933b8c63769141b58d9327f2fdb97af877787a1fbf28` |
| cited/PMC4375779_oai_pmc.xml | Neuroimage Clin 2015; PMID 25844313; "Risk, diagnostic error, and the clinical science of consciousness" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:4375779&metadataPrefix=pmc | PMC4375779.1; OAI datestamp 2015-04-03; retrieved 2026-12-18T23:23:22Z | 144979 | `b55c85b711ce7a5c3aa4bfcb5d211fda19be018ac3b4364f25af985512d1b13a` |
| cited/PMC4610185_oai_pmc.xml | PMC4610185: no full text: OAI error cannotDisseminateFormat | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:4610185&metadataPrefix=pmc | not obtained | 478 | `f7ce279f2a4e973fb5425a9a385939a6ed1b4d07da19d134d522f2241b2e7969` |
| cited/PMC4948312_oai_pmc.xml | PMC4948312: no full text: OAI error cannotDisseminateFormat | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:4948312&metadataPrefix=pmc | not obtained | 478 | `22fd8c2f57b2e63cca4beafc155e2d0fd2c70e7577fe16acbea383e99c363f11` |
| cited/PMC5917770_oai_pmc.xml | PMC5917770: no full text: OAI error cannotDisseminateFormat | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:5917770&metadataPrefix=pmc | not obtained | 478 | `44b4a7a76d10ae21f8581c73f6d7b6d161c67c3f0a7a0993859163fd7bb60dd7` |
| cited/PMC6059097_oai_pmc.xml | PMC6059097: no full text: OAI error cannotDisseminateFormat | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:6059097&metadataPrefix=pmc | not obtained | 478 | `ffaa3292a9047a3bc522d67caa034eb54926e8117677233a619b60a56522314c` |
| cited/PMC7759773_oai_pmc.xml | Brain Sci 2020; PMID 33276451; "Covert Cognition in Disorders of Consciousness: A Meta-Analysis" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:7759773&metadataPrefix=pmc | PMC7759773.1; OAI datestamp 2020-12-26; retrieved 2026-12-18T23:23:25Z | 109058 | `54c31b1bbb1e0b5a5a6d7622df1a582ca89a48829ae8ff7a5d5cc41ec90c7c73` |
| cited/PMC9476646_oai_pmc.xml | Lancet Neurol 2022; PMID 35841909; "Cognitive motor dissociation to predict time to functional recovery in patients with acute brain injury" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:9476646&metadataPrefix=pmc | PMC9476646.1; OAI datestamp 2023-08-01; retrieved 2026-12-18T23:23:21Z | 98574 | `4f967f8e2e9ab1e28257bc601ba658f844ed90565183a5acc492e22793a7daaf` |
| secondary/PMC11425956_oai_pmc.xml | J Intensive Care 2024; PMID 39327599; "Recovery of consciousness after acute brain injury: a narrative review" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:11425956&metadataPrefix=pmc | PMC11425956.1; OAI datestamp 2024-09-26; retrieved 2026-12-18T23:21:59Z | 388087 | `878c27bccebe35e2c057a0338cfb8fbae432cc35d0cc7eb232f4e8829934086d` |
| secondary/PMC11515113_oai_pmc.xml | PMC11515113: no full text: OAI error cannotDisseminateFormat | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:11515113&metadataPrefix=pmc | not obtained | 478 | `57e944afbfff0d4d46ad35ac04fb91499f466da85fa2b34683d0353e2063aa53` |
| secondary/PMC11629342_oai_pmc.xml | PMC11629342: no full text: OAI error cannotDisseminateFormat | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:11629342&metadataPrefix=pmc | not obtained | 478 | `3d50a3c4f15eefee4a91986ba82b9a17c150bd6210d92a7734485a70accc7706` |
| secondary/PMC12137379_oai_pmc.xml | Neurocrit Care 2024; PMID 39407075; "Delayed Withdrawal of Life-Sustaining Treatment in Disorders of Consciousness: Practical and Theoretical Considerations" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:12137379&metadataPrefix=pmc | PMC12137379.1; OAI datestamp 2025-06-06; retrieved 2026-12-18T23:21:55Z | 158825 | `3de0f58f00fb72898baa67345b6530a4ec3db10402abff75ac544564bcd04b34` |
| secondary/PMC12233511_oai_pmc.xml | Brain 2025; PMID 39997570; "Functional neuroimaging in disorders of consciousness: towards clinical implementation" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:12233511&metadataPrefix=pmc | PMC12233511.1; OAI datestamp 2025-07-08; retrieved 2026-12-18T23:21:48Z | 264650 | `f423e4bc32caa48d5146426330c3300a555edd6baf2faf7be01ffee2c2809ba4` |
| secondary/PMC12671493_oai_pmc.xml | Brain Commun 2025; PMID 41341544; "Consensus on covert awareness: a Delphi study" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:12671493&metadataPrefix=pmc | PMC12671493.1; OAI datestamp 2025-12-03; retrieved 2026-12-18T23:21:58Z | 79329 | `6a6828639646d9c9548c688973584522b52d5d252f387f7792aa792ee67a8ced` |
| secondary/PMC12677022_oai_pmc.xml | Brain 2025; PMID 40985747; "Covert consciousness: what’s in a name?" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:12677022&metadataPrefix=pmc | PMC12677022.1; OAI datestamp 2025-12-05; retrieved 2026-12-18T23:21:50Z | 76699 | `7570027b28f06666a2148eca558df2d09e22b71823b29e3482bcc3a607ecc962` |
| secondary/PMC12682940_oai_pmc.xml | Ann Neurol 2025; PMID 41147937; "Detecting Awareness in the Intensive Care Unit Using Functional Near‐Infrared Spectroscopy" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:12682940&metadataPrefix=pmc | PMC12682940.1; OAI datestamp 2025-12-09; retrieved 2026-12-18T23:22:07Z | 105156 | `b50e5a8b42d33bb42717da5eb286de065b08a1b554239649d4491998a9a0e097` |
| secondary/PMC12819456_oai_pmc.xml | Neurocrit Care 2025; PMID 40551064; "Near-Infrared Spectroscopy to Assess Covert Volitional Brain Activity in Intensive Care" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:12819456&metadataPrefix=pmc | PMC12819456.1; OAI datestamp 2026-01-22; retrieved 2026-12-18T23:22:06Z | 103113 | `4ef156090803d7bcb17fdbf635f6099b43ed78789c2a9776353d9d64165bbb9f` |
| secondary/PMC12852174_oai_pmc.xml | Intensive Care Med 2025; PMID 41396553; "Disorders of consciousness diagnosis, interventions, and prognostication for the intensivist: Report of the 2025 ISICEM roundtable" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:12852174&metadataPrefix=pmc | PMC12852174.1; OAI datestamp 2026-01-30; retrieved 2026-12-18T23:21:57Z | 445570 | `fb7d8595428f4081fbf655436dbd1cd3892ac6d0e4948f04a6867f63185ada2c` |
| secondary/PMC13058464_oai_pmc.xml | Brain 2026; PMID 41499248; "Multimodal multicentre investigation of diagnostic and prognostic markers in disorders of consciousness" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:13058464&metadataPrefix=pmc | PMC13058464.1; OAI datestamp 2026-04-09; retrieved 2026-12-18T23:22:08Z | 181824 | `f9d679c4ef520f3cc9e84a8db9a269e3ef1af28e66f4bf03f4ab98dc4f0917a1` |
| secondary/PMC13150136_oai_pmc.xml | Cortex 2026; PMID 42090748; "Covert Brain Complexity in the Intensive Care Unit" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:13150136&metadataPrefix=pmc | PMC13150136.1; OAI datestamp 2026-05-08; retrieved 2026-12-18T23:22:02Z | 126078 | `d7e402a2863bb28a121c2780a03b0cb7a2e69793b27f4abe7f2e1e2e6e5d1094` |
| secondary/PMC13191150_oai_pmc.xml | PMC13191150: no full text: OAI error cannotDisseminateFormat | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:13191150&metadataPrefix=pmc | not obtained | 478 | `3d7e8c16577e9604b277d681e1d8bf146866e2e104b16346ae4cddfd3a0f0cfa` |
| secondary/PMC13253290_oai_pmc.xml | Front Neurol 2026; PMID 42293099; "“Can she hear me?”—Questions of experience and suffering in cognitive motor dissociation" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:13253290&metadataPrefix=pmc | PMC13253290.1; OAI datestamp 2026-06-12; retrieved 2026-12-18T23:21:53Z | 76003 | `657bff794bf418857bb67cb2324e0080b156e33a669f98e7ab002762137cdad3` |
| secondary/PMC13276824_oai_pmc.xml | Neurocrit Care 2026; PMID 41168613; "Covert Consciousness: Epistemic Limits of Its Definition and Detection" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:13276824&metadataPrefix=pmc | PMC13276824.1; OAI datestamp 2026-06-19; retrieved 2026-12-18T23:21:49Z | 100132 | `680e8d5b828bd5ab72e826d097562684577a582dd1175c6220b113bf3e9a49a4` |
| secondary/PMC13282714_oai_pmc.xml | JAMA 2026; PMID 41587025; "Consciousness and Controlled Donation After Circulatory Determination of Death" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:13282714&metadataPrefix=pmc | PMC13282714.1; OAI datestamp 2026-06-21; retrieved 2026-12-18T23:21:54Z | 47628 | `29c6081a8d02b2635b0d4af1a7ab353224976f92808dd3da09e18814505591e0` |
| secondary/PMC13428172_oai_pmc.xml | Eur J Neurol 2026; PMID 42538749; "Cognitive Motor Dissociation in Disorders of Consciousness: An Individual Participant Data Meta‐Analysis" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:13428172&metadataPrefix=pmc | PMC13428172.1; OAI datestamp 2026-08-02; retrieved 2026-12-18T23:21:45Z | 123123 | `6303b8e3b02cc70a20a87886aa33ac11efed3573a59769d8c9a6fc3e64235d80` |
| secondary/PMC13519939_oai_pmc.xml | Nat Med 2025; PMID 40033114; "Sleep spindles as a predictor of cognitive motor dissociation and recovery of consciousness after acute brain injury" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:13519939&metadataPrefix=pmc | PMC13519939.1; OAI datestamp 2026-08-28; retrieved 2026-12-18T23:22:04Z | 140782 | `6a78af8a2e10d4a6fcb685b86d50a4aec9014d5950e02cf8b3b37611f9ed9cf4` |
| secondary/PMC13598963_oai_pmc.xml | Front Neurol 2026; PMID 42780860; "From detection to decision: a conceptual framework of uncertainty migration in disorders of consciousness" | https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/?verb=GetRecord&identifier=oai:pubmedcentral.nih.gov:13598963&metadataPrefix=pmc | PMC13598963.1; OAI datestamp 2026-09-24; retrieved 2026-12-18T23:22:03Z | 121239 | `de2eff4e15865d3f2e6e579e5da9b2e14e7823615a2e65927804974a87842236` |
| epmc_citations_p1.json | Europe PMC list of citing records, hitCount 153 | `https://www.ebi.ac.uk/europepmc/webservices/rest/MED/39141852/citations?pageSize=1000&format=json` | service version 6.9; retrieved 2026-12-18 | 62730 | `8ac702a9ff200d3a810842fa82f87e85e4b73c6c547abc6f4c5d88a0ac1672f2` |
| epmc_q_cites.json | Europe PMC search, hitCount 5 | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=CITES:39141852_MED AND (PUB_TYPE:"Comment" OR PUB_TYPE:"Letter" OR PUB_TYPE:"Editorial" OR PUB_TYPE:"Published Erratum")&resultType=core&pageSize=200&format=json` | service version 6.9; retrieved 2026-12-18 | 15427 | `415fdffec4be5ea243c140e49d7e4649950d2e68bbc16feb01b27cc59fd502e6` |
| epmc_q_cites_all.json | Europe PMC search, hitCount 153 | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=CITES:39141852_MED&resultType=lite&pageSize=1000&format=json` | service version 6.9; retrieved 2026-12-18 | 126731 | `4ffe7209ac050b87393411a5161aa376b3e03c721820859f74f28ffe2f69b4ae` |
| epmc_q_erratum.json | Europe PMC search, hitCount 5 | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(TITLE:"Cognitive Motor Dissociation" AND (PUB_TYPE:"Published Erratum" OR PUB_TYPE:"Comment" OR PUB_TYPE:"Letter" OR PUB_TYPE:"Editorial" OR PUB_TYPE:"Retraction of Publication" OR PUB_TYPE:"Expression of Concern"))&resultType=core&pageSize=200&format=json` | service version 6.9; retrieved 2026-12-18 | 13900 | `656763f61b52517d4291bfa22f30d05bb9d4906f1dd8762d062883ba37e52646` |
| epmc_q_erratum2.json | Europe PMC search, hitCount 0 | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ISSN:"0028-4793" AND PUB_TYPE:"Published Erratum" AND FIRST_PDATE:[2024-08-01 TO 2026-12-18] AND (dissociation OR consciousness OR [first-author surname])&resultType=lite&pageSize=200&format=json` | service version 6.9; retrieved 2026-12-18 | 306 | `52232f73dbea64808bb107eec83ab8758c2aa91fc88076a5760980c0b4e4cd50` |
| epmc_q_nejm_any.json | Europe PMC search, hitCount 1 | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ISSN:"0028-4793" AND ("cognitive motor dissociation" OR "motor dissociation")&resultType=lite&pageSize=200&format=json` | service version 6.9; retrieved 2026-12-18 | 1441 | `0ada9948abc57d54cc692c30c8be0272d1c3d87663f565566a592b279c672763` |
| epmc_q_nejm_cmd.json | Europe PMC search, hitCount 1 | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=JOURNAL:"N Engl J Med" AND ("cognitive motor dissociation" OR "covert consciousness" OR "disorders of consciousness") AND PUB_YEAR:[2024 TO 2026]&resultType=core&pageSize=200&format=json` | service version 6.9; retrieved 2026-12-18 | 127237 | `9bc004f89a82309754a21fcc50d1ae8a01a5bded71412c1c57b67bcde67722cd` |
| epmc_q_nejm_issue.json | Europe PMC search, hitCount 28 | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ISSN:"0028-4793" AND VOLUME:391 AND ISSUE:7&resultType=core&pageSize=200&format=json` | service version 6.9; retrieved 2026-12-18 | 359331 | `23bd07b075a49a00d024871e526629629041618ecf2bf249ee8f48776b8a2a50` |
| epmc_q_nejm_letters.json | Europe PMC search, hitCount 2 | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ISSN:"0028-4793" AND PUB_TYPE:"Letter" AND FIRST_PDATE:[2024-08-01 TO 2025-12-31] AND (consciousness OR unresponsive OR "brain injury" OR fMRI)&resultType=lite&pageSize=200&format=json` | service version 6.9; retrieved 2026-12-18 | 1606 | `e8e0c598b0a0599b1a121afba828c96cb8561767ab345739faaace8e6d2f73e9` |
| epmc_q_nejm_titles.json | Europe PMC search, hitCount 6 | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ISSN:"0028-4793" AND (TITLE:consciousness OR TITLE:dissociation OR TITLE:unresponsive OR TITLE:awareness OR TITLE:covert) AND PUB_YEAR:[2024 TO 2026]&resultType=core&pageSize=200&format=json` | service version 6.9; retrieved 2026-12-18 | 181972 | `b083449f7272e1113dbafe162aa27a2a7d2e23ec1307bb4d7b8750597621b4a7` |
| epmc_q_phrase.json | Europe PMC search, hitCount 1 | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query="Cognitive Motor Dissociation in Disorders of Consciousness" AND (PUB_TYPE:"Letter" OR PUB_TYPE:"Comment" OR PUB_TYPE:"Editorial" OR PUB_TYPE:"Published Erratum")&resultType=lite&pageSize=200&format=json` | service version 6.9; retrieved 2026-12-18 | 1033 | `4d566cdacdb409787cc53128f1519f071724d1e98be9ae4f28b110df383d11a8` |
| epmc_references.json | Europe PMC reference list, hitCount 34 | `https://www.ebi.ac.uk/europepmc/webservices/rest/MED/39141852/references?pageSize=1000&format=json` | service version 6.9; retrieved 2026-12-18 | 15342 | `fc65a22856368372b2cdd1754bcf70878a84ae23ebeb6af7c3a29c46970ff9b2` |
| epmc_refs_lite.json | Europe PMC search, hitCount 34 | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(EXT_ID:25264811 OR EXT_ID:28543735 OR EXT_ID:29562312 OR EXT_ID:17509898 OR EXT_ID:24919971 OR EXT_ID:26679327 OR EXT_ID:33318675 OR EXT_ID:11839831 OR EXT_ID:29050383 OR EXT_ID:26502348 OR EXT_ID:31242361 OR EXT_ID:10378491 OR EXT_ID:35841909 OR EXT_ID:24746174 OR E ... (full query string is echoed in the file's request block)` | service version 6.9; retrieved 2026-12-18 | 29317 | `bc6a0b081bc48c7a87569eda289e7e4fec71c3da0d1de663558817697ac60da0` |
| epmc_search_core.json | Europe PMC search, hitCount 1 | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PMCID:PMC7617195&resultType=CORE&pageSize=25&format=json` | service version 6.9; retrieved 2026-12-18 | 127134 | `a44a04c6d9297e690ff05a6046256cb77deba7b8b44a8b0fe6c93ee22d3350b6` |
| epmc_title_search.json | Europe PMC search, hitCount 5 | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:"Cognitive Motor Dissociation in Disorders of Consciousness"&resultType=core&pageSize=100&format=json` | service version 6.9; retrieved 2026-12-18 | 154116 | `c3fa665098bd73c9e762a675d0a03e184c488228cf29357d19dfde81294caa68` |
| epmc_validation_abstracts.json | Europe PMC search, hitCount 16 | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(EXT_ID:29050383 OR EXT_ID:29562312 OR EXT_ID:21354974 OR EXT_ID:31242361 OR EXT_ID:20130250 OR EXT_ID:22078855 OR EXT_ID:24746174 OR EXT_ID:21514214 OR EXT_ID:23351802 OR EXT_ID:27357684 OR EXT_ID:26690804 OR EXT_ID:17509898 OR EXT_ID:39664617 OR EXT_ID:39473967 OR E ... (full query string is echoed in the file's request block)` | service version 6.9; retrieved 2026-12-18 | 139822 | `547ef859dc58a79586345b382bf45c4e342c070962330c43da45f624d74ba5b3` |
