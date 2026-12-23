# How often do the fMRI methods behind the pooled six-site study call a response when none is possible?

Review of the fMRI method papers named in appendix Table S2 of Bodien 2024, N Engl J Med ("Cognitive Motor Dissociation in Disorders of Consciousness", PMC7617195, called "the pooled study" below). Work done on 19 December 2026.

## Summary table

| Method paper (site) | What was opened | Decision rule in a few words | Negative-control result | Healthy-volunteer result | Sessions per person | Retest result |
|---|---|---|---|---|---|---|
| Bardin 2011, Brain (Weill Cornell) | Abstract only | Not opened. A later paper from the same site (Forgacs 2014, Ann Neurol) states a voxelwise false-discovery-rate threshold of 0.05 | Not opened (none in the abstract) | Abstract: 14 controls responded "without exception"; no counts per task | Not opened | Not opened. Same-site papers: one patient scanned at two visits, activity inside the region of interest at the first and only outside it at the second (Bardin 2012, Arch Neurol); five patients with two or more fMRI visits, none positive twice (Jain 2023, Brain Commun) |
| Edlow 2017, Brain (Massachusetts General) | Abstract only | Not opened. Companion paper by the same group (Bodien 2017, Front Neurol): FSL cluster inference at z > 3.1, cluster p = 0.05; positive if any voxel of a supplementary-motor plus premotor region lies in a significant cluster | Not opened (none in the abstract, none in the companion) | Abstract: motor-imagery responses in 68.8% to 75.0% of 16 healthy subjects, fMRI and EEG not separated. Companion: hand-squeeze imagery positive in 7 of 10 | Not opened. Abstract gives one fMRI time point (post-injury day 9.2 ± 5.0) | Not opened; none in the companion |
| Luppi 2021, NeuroImage: Clinical (Cambridge) | Full text and supplement | FSL cluster inference, cluster-forming z > 2.3, cluster p < 0.05, in "task-relevant regions"; positive if either of two imagery tasks is positive | None reported | None reported for the fMRI tasks (the 20 healthy controls had diffusion imaging only) | Not stated; one result per task per patient | None reported |
| Monti 2010, N Engl J Med (Cambridge and Liège) | Abstract only | Not opened. Abstract: "two established mental-imagery tasks" | Not opened (none in the abstract) | Not in the abstract | Not opened | Not opened |

## How to read this report

- Every statement is tagged. **[R]** means the source reports it at the locator given. **[C]** means it follows by calculation or valid argument from reported numbers. **[J]** means it is my judgement.
- A locator such as "LUPPI line 126" is line 126 of the plain-text file listed under that key in section 2. In those files each paragraph is one line. "APPENDIX p. 15" is the printed page of the pooled study's supplementary appendix.
- "Bedside-unresponsive" means no observable command-following on the Coma Recovery Scale-Revised (coma, vegetative state, or minimally conscious state without command-following). This is the group in which a positive scan is called cognitive motor dissociation.
- "Positive" means the method's rule called a response to command. "Nominal level" is the false-positive rate a statistical correction is designed to hold (5% in every rule opened). "Measured rate" is the share of analyses actually called positive on data in which no task was performed.
- "Region of interest" is a brain region fixed in advance in which the response is expected, for example the supplementary motor area for tennis imagery.
- "Paradigm" is one task, such as imagining tennis, analysed once with the site's rule.

## Main findings in brief

1. **Three of the four assigned method papers could not be opened in full.** Only Luppi 2021 is open access. For Bardin 2011, Edlow 2017 and Monti 2010 I state only what the abstracts say, and I mark everything taken from companion papers by the same groups as such.
2. **No negative control exists in anything opened.** Neither the one method paper opened in full, nor the three abstracts, nor six companion papers from the four fMRI sites, nor the pooled study reports the fMRI decision rule being run on a scan without commands, on an uninstructed or sham run, or on a person known to be unable to respond. The false-positive rate of every site's fMRI rule is therefore a nominal level, not a measured rate. An independent 2026 paper states that such checks "have not been directly tested" (Young 2026, Neurocrit Care; YOUNG26 line 109).
3. **Where the rate has been measured for the same software family, it is well above nominal.** Olszowy 2019, Nat Commun, analysed task-free scans with a dummy block design, including 73 scans from the Cambridge impaired-consciousness research group. For a design of 30 seconds on and 30 seconds off, at least one "significant" cluster somewhere in the brain appeared in about 21% of those scans with FSL's noise model and about 38% with SPM's (8 mm smoothing; my readings from the figure), against a nominal 5%. These are whole-brain rates. They are upper bounds for a rule that also requires the cluster to lie in a region of interest. Nobody has measured the rate with the region-of-interest step included.
4. **Healthy volunteers who follow the command are called positive in roughly 70% to 90% of tests per task** in the sources opened. That number measures sensitivity. It says nothing about the false-positive rate.
5. **The pooled study counts a person as positive if any paradigm is positive, and describes its handling of repeated sessions in three different ways.** With that rule, chance positives accumulate with the number of paradigms. A true per-paradigm false-positive rate between about 6% (five paradigms) and about 26% (one paradigm) would by itself reproduce the pooled fMRI result of 37 positives among 140 bedside-unresponsive participants. If every rule held exactly its nominal 5%, chance alone would give about 15 to 18 of those 37 under the stated assumptions.
6. **Two patterns inside the pooled study's own tables do not separate real covert responses from chance.** The fMRI positive rate in people who do follow commands at the bedside (26 of 75) is close to the rate in people who do not (37 of 140). Agreement between fMRI and EEG in the 79 bedside-unresponsive people who had both is exactly what independence predicts (5 double positives observed, 4.9 expected).
7. **Retest data are almost absent, and the little that exists does not show replication in patients.** In the retest results I could open, no patient was fMRI-positive at two separate visits with activity in the region of interest both times.
8. **The single most informative missing observation** is the number of positives when each site's unchanged, automated fMRI rule, including its region-of-interest step and its any-paradigm rule, is run on the same patients' task-free scans with the task timing imposed. The recordings exist for at least one site.

## 1. Scope and question

The question set was: for each fMRI method paper named in appendix Table S2 of the pooled study, how often does the method call a response when no response is possible, how was that measured, and what do repeated testing and negative controls do to the answer?

Table S2 lists these fMRI method references [R] (APPENDIX pp. 9-10): Bardin 2011 for Weill Cornell Medicine; Edlow 2017 for Massachusetts General Hospital (listed as "fMRI/EEG"); Luppi 2021 and Monti 2010 for Cambridge; Monti 2010 for Liège. Columbia and Paris list only an EEG reference. I cover the fMRI part of Edlow 2017 and note what its abstract says about EEG. EEG methods are otherwise outside this report.

## 2. What was opened (task 1)

### 2.1 The pooled study and the four assigned method papers

| Key | Paper | What was opened | Version | URL | SHA-256 of the file read |
|---|---|---|---|---|---|
| POOLED-v1 | Bodien 2024, N Engl J Med | Full text, author manuscript EMS197475, licence CC BY | PMC7617195 version 1 | `https://pmc-oa-opendata.s3.amazonaws.com/PMC7617195.1/PMC7617195.1.txt` | `1c5a595e0e08e074f000a65633b37fb03f3202e484bd7276c8d57e5446e97828` |
| APPENDIX | Same, supplementary appendix | Full PDF, 22 pages | With version 1 | `https://pmc-oa-opendata.s3.amazonaws.com/PMC7617195.1/EMS197475-supplement-supplement.pdf` | `66f7d8bcbfbfde805ac4842a277cb605cf17a10f3b5269bbf4107b8c5e340190` |
| POOLED-v2 | Same | Full text, author manuscript NIHMS2018757, licence code "TDM" | PMC7617195 version 2 | `https://pmc-oa-opendata.s3.amazonaws.com/PMC7617195.2/PMC7617195.2.txt` | `98733be16c96ac0e41246c494cf004e95b67b91786881cb92df121999d972604` |
| ABS-BARDIN11 | Bardin 2011, Brain, 10.1093/brain/awr005 | Abstract only | Europe PMC record retrieved 19 December 2026 | Europe PMC search, query `DOI:"10.1093/brain/awr005"`, resultType core | `18df2f02f8b1fe66fac006c1674bef27a608baecc134c7d40c8aecd1911568fb` |
| ABS-EDLOW17 | Edlow 2017, Brain, 10.1093/brain/awx176 | Abstract only | Europe PMC record, same date | Query `DOI:"10.1093/brain/awx176"` | `7a5c5dc5694027d6aaad1fc1f0f98e47db1cc8a422b25526b8f445135ad465f0` |
| LUPPI | Luppi 2021, NeuroImage: Clinical, 10.1016/j.nicl.2021.102682 | Full text and supplementary file `mmc1.docx`, licence CC BY | PMC8102619 version 1 | `https://pmc-oa-opendata.s3.amazonaws.com/PMC8102619.1/PMC8102619.1.txt` | text `abf4f27fbc75570f5a0619d7b49e8c57937fed76be2fe24461d521128aa7f90c`; supplement `147b50d3e0c9b3988c54a03315fd841ab3f2a9b6f626033326861c2d45e09c5b` |
| ABS-MONTI10 | Monti 2010, N Engl J Med, 10.1056/NEJMoa0905370 | Abstract only | Europe PMC record, same date | Query `DOI:"10.1056/NEJMoa0905370"` | `4fea7c8745e417f51a381da0094e365634b2dbc70d572ac94c32bb9437cab75d` |

Local copies are under `src/pooled/`, `src/luppi2021/` and `src/status/`. The Europe PMC search URL has the form `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<query>&resultType=core&format=json`.

Why three papers are abstract-only: the Europe PMC records mark Bardin 2011 (PMC3044833) and Edlow 2017 (PMC6059097) as not open access, and Monti 2010 as having no PubMed Central copy [R] (the three record files above). The open-data mirror lists no files for PMC3044833 or PMC6059097 (`src/status/list_PMC3044833.xml`, `list_PMC6059097.xml`). The Europe PMC full-text endpoint answered HTTP 500 or 503 on every attempt for both (details in section 11).

### 2.2 Companion and one-hop sources opened in full

All are plain-text files from the open-data mirror, URL pattern `https://pmc-oa-opendata.s3.amazonaws.com/<PMCID>.<version>/<file>`. Full SHA-256 values for every downloaded file are in `work/manifest_sha256.txt`; download times and sizes are in `work/fetch_log.tsv`.

| Key | Paper | Why it was opened | File under `src/` | SHA-256 (first 16 characters) |
|---|---|---|---|---|
| BODIEN17, BODIEN17-S | Bodien 2017, Front Neurol (PMC5741595 v1) and its supplementary data sheet | Same group as Edlow 2017; states the same criterion and reuses its data | `bodien2017/PMC5741595.1_PMC5741595.1.txt`, `bodien2017/PMC5741595.1_Data_Sheet_1.docx` | `baae7f9379352d82`, `123ffff737d34aa0` |
| FE14 | Fernández-Espejo 2014, PLoS One (PMC3986373 v1) | Cited by Luppi 2021 as the method's basis; healthy volunteers scanned twice | `fernandezespejo2014/PMC3986373.1_PMC3986373.1.txt` | `26438a93497aa73b` |
| BARDIN12 | Bardin 2012, Arch Neurol, author manuscript, licence code "TDM" (PMC11737287 v1) | Weill Cornell paradigm; a patient scanned at two visits | `bardin2012/PMC11737287.1_PMC11737287.1.txt` | `6853bce5856b94e7` |
| FORGACS14 | Forgacs 2014, Ann Neurol, author manuscript, "TDM" (PMC4354809 v1) | Weill Cornell fMRI rule; 17 of the site's pooled participants (APPENDIX p. 3) | `forgacs2014/PMC4354809.1_PMC4354809.1.txt` | `32c282332864424e` |
| JAIN23 | Jain 2023, Brain Commun (PMC10088487 v1) | Weill Cornell; per-visit fMRI results; 10 of the site's pooled participants | `jain2023/PMC10088487.1_PMC10088487.1.txt` | `c72073d5ff1ddf3e` |
| OLSZOWY, OLSZOWY-S | Olszowy 2019, Nat Commun (PMC6428826 v1) and Supplementary Information | Measured single-subject false-positive rates, including Cambridge patients | `olszowy2019/PMC6428826.1_PMC6428826.1.txt`, `olszowy2019/PMC6428826.1_41467_2019_9230_MOESM1_ESM.pdf` | `a77846abbad469e1`, `88dd3977564e7805` |
| HUANG18 | Huang 2018, Sci Rep (PMC6123455 v1) | Tennis imagery under propofol; measured null rate for its own pipeline | `huang2018/PMC6123455.1_PMC6123455.1.txt` | `b13172b898306241` |
| HUANG26 | Huang 2026, Sci Data (PMC12858839 v1) | Open dataset of imagery tasks under propofol | `huang2026/PMC12858839.1_PMC12858839.1.txt` | `a2f48da338bde2de` |
| PETERSON15 | Peterson 2015, NeuroImage: Clinical (PMC4375779 v1) | Pooled study's reference 32; argument about false positives | `peterson2015/PMC4375779.1_PMC4375779.1.txt` | `d7ecc8888e484687` |
| NACHEV07 | Nachev 2007, Science, author manuscript, "TDM" (PMC2658464 v1) | Critique of the tennis paradigm | `nachev2007/PMC2658464.1_PMC2658464.1.txt` | `2fa2c22d84dafc8f` |
| YOUNG26 | Young 2026, Neurocrit Care, author manuscript, "TDM" (PMC13276824 v1) | Critique; lists the missing false-positive checks | `young2026/PMC13276824.1_PMC13276824.1.txt` | `363458cbb71affed` |
| ELWELL23 | Elwell 2023, J Neurosurg Anesthesiol (PMC10249596 v1) | Critique | `elwell2023/PMC10249596.1_PMC10249596.1.txt` | `36cd19687726a0cb` |
| OSBORNE15 | Osborne 2015, Front Hum Neurosci (PMC4569885 v1) | Healthy-volunteer motor imagery | `osborne2015/PMC4569885.1_PMC4569885.1.txt` | `c6538f165dc73ebb` |
| KAZAZIAN25 | Kazazian 2025, Brain (PMC12233511 v1) | Review by authors of the method; searched for false-positive and retest statements only | `kazazian2025/PMC12233511.1_PMC12233511.1.txt` | `c3a6e920150b7ecb` |
| LAIGAARD26 | Laigaard 2026, Eur J Neurol (PMC13428172 v1) | Meta-analysis; searched for retest and bias statements only | `laigaard2026/PMC13428172.1_PMC13428172.1.txt` | `1bfb3818f66fcd5d` |
| GIBSON14 | Gibson 2014, Front Hum Neurosci (PMC4244609 v1) | Same tasks at a seventh site; skimmed | `gibson2014/PMC4244609.1_PMC4244609.1.txt` | `72d21d47cf35b31a` |
| BODIEN16 | Bodien 2016, Open Neuroimag J (PMC4894860 v1) | Critique; searched for false-positive statements only | `bodien2016/PMC4894860.1_PMC4894860.1.txt` | `e2f4d0ff544780a1` |
| EKLUND-ARXIV | Eklund 2015, arXiv:1511.01863 version 1, stamped "arXiv:1511.01863v1 [stat.AP] 5 Nov 2015" (preprint of the pooled study's reference 28) | Read in part | `eklund_arxiv/1511.01863.pdf`, from the `arxiv.org/pdf/` address for 1511.01863 | `27edeed2c867421f` |

Abstract-only records (Europe PMC, files in `src/abstracts/`): Owen 2006, Science (`core_60fcd953cd.json`); Boly 2007, NeuroImage (`core_0ae2a3ca0a.json`); Greenberg 2007, Science (`core_4fea01dbcd.json`); Stender 2014, Lancet (`core_b233390d35.json`); Eklund 2012, NeuroImage (`core_fd2ec9a5ca.json`); Eklund 2016, Proc Natl Acad Sci U S A (`core_e56033ef21.json`).

## 3. The decision rules (task 2)

### 3.1 Luppi 2021, NeuroImage: Clinical (opened in full)

- **Tasks and runs** [R]: tennis imagery and spatial-navigation imagery; "Each task was structured to comprise five cycles, alternating 30 s of imagery and 30 s of rest" (LUPPI line 122). One scan per task is described.
- **Statistic and threshold** [R]: a general linear model contrasting imagery with rest, in FSL version 5.0.9 (line 124). "If a patient's fMRI activation was significantly greater than rest in task-relevant regions (cluster-forming voxel-level threshold of z > 2.3, cluster-corrected p < 0.05) during either or both of the two mental imagery tasks, this was taken as evidence that the patient was performing the task" (line 126).
- **Correction across tasks and regions** [R]: none is stated. Either task counts (line 126). The "task-relevant regions" are not listed in the methods. Table 1 records results as "SMA+ ve", "PPA+ ve", "PMC+ ve", or simply "positive" (lines 94-109), with the legend defining supplementary motor area, parahippocampal place area and pre-motor cortex (line 112).
- **Who made the call, and blinding** [R]: not stated for the fMRI classification. The only blinding statements concern exclusion decisions (lines 86 and 88).
- **Not stated** [R, by search of the text for "smooth", "whiten", "mask", "FEAT", "FILM"]: spatial smoothing, noise model, whether the cluster correction covered the whole brain or a mask, and how head motion was handled in the task analysis.
- **Result** [R]: 8 of 21 patients positive; by Table 1, 2 of 10 with unresponsive wakefulness syndrome and 6 of 11 in a minimally conscious state (lines 89-110, 126). Six were positive on tennis, five on navigation and three on both [C, counted from Table 1].
- **Post hoc choices** [J]: none is declared. The undefined phrase "task-relevant regions", the three different region labels and the unlabelled "positive" entries leave room for choosing the region after seeing the map. The paper does not say the regions were fixed in advance.
- The method is attributed to "an established methodology that has previously been applied to DOC patients and healthy individuals (Fernández-Espejo et al., 2014, Monti et al., 2010, Owen et al., 2006)" [R] (line 120).

### 3.2 Edlow 2017, Brain (abstract only)

The abstract gives no decision rule [R] (ABS-EDLOW17). It reports that "Cognitive motor dissociation was identified in four patients, including three whose behavioural diagnosis suggested a vegetative state", out of 16 patients.

Companion, same group, Bodien 2017, Front Neurol. Its link to Edlow 2017 is stated in the paper [R]: the patient criterion is "consistent with a recently proposed definition (24)" (BODIEN17 line 102; reference 24 is Edlow 2017, line 272); hand-squeeze data for patients 1-5 and controls 1-10 "have been previously reported" there (line 94); and "Additional details on analysis have been published elsewhere (24)" (line 100). What follows is the Bodien 2017 rule. Whether Edlow 2017 states it identically was not verified.

- **Runs** [R]: "two runs, with each run containing three 24-s rest blocks and two 24-s stimulation blocks" per paradigm (line 94), combined with "a fixed effects model" (line 100).
- **Statistic and threshold** [R]: FSL 5.0.7; "Z statistic images were thresholded (Z > 3.1) and a corrected cluster significance threshold of P = 0.05 was used"; the threshold and the 10 mm smoothing kernel "were both selected to decrease false positive cluster activations (40)" (line 100; reference 40 is Eklund 2016, line 288).
- **Region and positivity** [R]: one combined region, bilateral supplementary motor area plus premotor cortex (line 106). A positive needs "(1) >0% of ROI voxels met the statistical threshold; and (2) the percentage of activated ROI voxels was above the 2.5th percentile of a normal range" from healthy subjects (line 102). The second criterion had no effect: "at least one healthy subject demonstrated 0% activated voxels. Therefore, all patients with >0% activated voxels in each paradigm met the predetermined criteria" (line 192).
- **Sizes of the positives** [R]: the three positives in bedside-unresponsive patients covered 0.9%, 1.3% and 0.5% of the region's voxels (BODIEN17-S Table S4, patients P3, P4, P7). Positive healthy volunteers ranged from 1.0% to 21.6% (BODIEN17-S Table S2).
- **Correction across paradigms** [R]: none stated; hand-squeeze and tennis imagery are reported separately.
- **Who made the call, and blinding** [R]: "completely automated" (line 102), but "the investigator conducting the imaging analysis was not blinded to the behavioral assessment" (line 212).
- **Choices made after data collection began** [R]: the tennis paradigm "was added as part of a secondary study aim after initiation of data collection" (line 96).
- **Other conditions** [R]: hand movements were not recorded during scanning (line 206). Five of ten patients received propofol during the scan (BODIEN17-S Table S3). Two of the three positives among bedside-unresponsive patients were on a propofol infusion during imaging: P3 at 25 mg/hr and P4 at 200 mg/hr (Tables S3 and S4).

### 3.3 Bardin 2011, Brain (abstract only)

The abstract gives no decision rule [R] (ABS-BARDIN11). It describes "a novel hierarchical functional magnetic resonance imaging assessment utilizing mental imagery responses" in seven patients and 14 controls.

Same-site sources, none of which is Bardin 2011 itself:

- Forgacs 2014, Ann Neurol [R]: "eight blocks of 16 second long imagery task alternated with 16 seconds of rest"; the difference between conditions "was deemed to be significant after correction with False Discovery Rate (pFDR = 0.05). Details of the paradigms and analysis methods have been previously published by our group7" (FORGACS14 line 97; reference 7 is Bardin 2012, line 276).
- Bardin 2012, Arch Neurol [R]: "Univariate analysis methods are given in the eAppendix" (BARDIN12 line 145). The eAppendix was not available to me. The paper counts responses outside the region of interest as responses (lines 113 and 123) and says "the SMA ROI may be an overly limited region" (line 123).
- Jain 2023, Brain Commun [R]: fMRI followed "Forgacs et al.8 and Bardin et al.12"; "a single investigator (author HUV) conducted the fMRI studies and analyses" (JAIN23 line 136). Blinding of that investigator is not stated.
- Post hoc interpretation in Bardin 2012 [R]: for one patient the analysis "demonstrated a statistically significant response to more than 1 potential stimulus" in a multiple-choice task (line 115), which the authors explain by a hypothesised "cognitive delay" of one response block (lines 125-127).

[C] The pooled study says "fMRI data used established statistical cut-points and cluster-correction for multiple comparisons" (POOLED-v1 line 145). The rule written in Forgacs 2014, which supplied 17 of Weill Cornell's 49 pooled participants (APPENDIX p. 3), is a false-discovery-rate threshold, not a cluster correction. The two descriptions do not match for that site.

### 3.4 Monti 2010, N Engl J Med (abstract only)

The abstract gives no decision rule [R] (ABS-MONTI10): 54 patients at Cambridge and Liège, "two established mental-imagery tasks", "5 were able to willfully modulate their brain activity".

One-hop source for the same tasks in the same research lineage, Fernández-Espejo 2014, PLoS One, which Luppi 2021 cites alongside Monti 2010. This is a seventh site (London, Ontario), so it documents the task family, not Monti 2010's rule:

- [R] 30-second imagery and rest periods for 5 minutes 30 seconds (FE14 line 79); SPM8 with 8 mm smoothing (line 93); "the statistical threshold was set at a Family Wise Error (FWE) corrected p<0.05 on 10 mm spherical ROIs" centred on four regions for tennis and six for navigation (line 95).
- [R] A positive in any of the regions counted: two volunteers without supplementary-motor activation "activated other anatomically appropriate areas" (line 105).
- [C] The paper states no correction across the four or six regions or across the two tasks. If each regional test holds exactly 5% and the tests are independent, the per-task rate is 18.5% for four regions and 26.5% for six, and 40% for either task; without independence the bounds are 5% to 20%, 5% to 30% and 5% to 50% (`work/chance_positives.out` section 4).

Secondary descriptions of Monti 2010's results, not verified against the paper: four of 23 vegetative-state patients and one of 31 minimally conscious patients were positive (PETERSON15 lines 86 and 108; FORGACS14 line 143).

### 3.5 What the pooled study says about the rules

- [R] Sites "followed local, previously published, validated procedures" and "fMRI and EEG data processing and interpretation procedures were automated to minimize bias" (POOLED-v1 line 145). Masking is stated only for EEG artefact rejection (same line). No statement says fMRI analysts were masked to the bedside result.
- [R] "All sites used a 3T MRI scanner and a region of interest (ROI) approach for data analysis" (APPENDIX p. 11, footnote b).
- [R] A person has cognitive motor dissociation when bedside command-following is absent "in the setting of a positive response to at least one task-based fMRI and/or EEG paradigm" (POOLED-v1 line 151). This is an any-positive rule across paradigms and across the two techniques.
- [R] "Confidence intervals are not adjusted for multiplicity" (line 155).
- [R] The Cambridge "Communication" paradigm is described only in a footnote (APPENDIX p. 11, footnote b). Table S2 names no method paper for it [C].

## 4. Negative controls (task 3)

### 4.1 In the assigned method papers

| Paper | Negative control of the fMRI decision rule |
|---|---|
| Luppi 2021 (full text) | None reported [R, whole text and supplement read] |
| Bardin 2011 | Not opened. The abstract mentions none |
| Edlow 2017 | Not opened. The abstract mentions none. The companion Bodien 2017 reports none |
| Monti 2010 | Not opened. The abstract mentions none |

No source opened for any of the four fMRI sites (Luppi 2021, Bodien 2017, Bardin 2012, Forgacs 2014, Jain 2023, Fernández-Espejo 2014) reports the decision rule applied to a scan without commands, to an uninstructed or differently instructed run, or to a person known to be unable to respond [R, each text searched for "false positive", "negative control", "resting", "null"]. The pooled study reports none either; its only validation statement concerns healthy volunteers who did follow the command (POOLED-v1 line 145).

[C] It follows that, for every site, the false-positive rate of the fMRI rule in the material I could open is the nominal level asserted by the statistical correction. No measured rate exists there.

### 4.2 Nominal level versus measured rate in studies of the same software

These studies did measure how often single-subject analyses call a response on data with no task. None used a site's complete rule.

| Source | Data with no task | Analysis | Counted as positive | Measured rate | Nominal |
|---|---|---|---|---|---|
| Olszowy 2019, Nat Commun | 73 task-free scans from the Cambridge Research into Impaired Consciousness group, 3 T, 300 volumes at 2 s (OLSZOWY line 146); same ethics reference, 99/391, as Luppi 2021 (OLSZOWY line 139; LUPPI line 82) | Noise models of FSL 5.0.10, SPM 12 and AFNI; cluster inference run in FSL for all, cluster-defining threshold 3.09, level 5%, whole-brain mask (lines 161-175) | "proportion of subjects with at least one significant cluster" (line 159) | For a dummy design of 30 s rest and 30 s stimulus, 8 mm smoothing: FSL about 21%, SPM about 38%, AFNI about 16%. At 4 mm: FSL about 52%, SPM about 66%, AFNI about 22% (my readings of OLSZOWY-S Supplementary Figs 3 and 2) | 5% |
| Same | Healthy adults, Beijing set of the 1000 Functional Connectomes Project | Same | Same | 30 s design, 8 mm: FSL about 43%, SPM about 48%, AFNI about 19% (reading) | 5% |
| Eklund 2012, NeuroImage (abstract only) | 1484 rest data sets | SPM8, single subject | Any significant activity at a familywise threshold of 5% | "significant activity was found in 1%-70% of the 1484 rest datasets, depending on repetition time, paradigm and parameter settings" (ABS-EKLUND12) | 5% |
| Huang 2018, Sci Rep | Rest scans of 10 healthy volunteers, repetition time 0.8 s, 6400 analyses with shuffled task timing (HUANG18 lines 135, 153) | AFNI, voxel p < 0.001 with a 100-voxel cluster | At least one surviving cluster | "the FPRs was 93% for activation and 95% for deactivation" (line 155) | Cluster-level 1% |

What Olszowy 2019 says in words [R]: "For none of the pre-whitening approaches were the positive rates around 5%" (line 109); "Low-frequency boxcar designs were affected the most" (line 131); and "For FSL and SPM, many significant clusters were found in the posterior cingulate cortex, while most of the remaining significant clusters were scattered within gray matter across the brain" (line 67).

My readings for the three block lengths the sites use, Cambridge patients' task-free scans, 8 mm (`work/digitise_olszowy_suppfig3_8mm.out`): 16 s blocks (Weill Cornell): SPM about 12%, AFNI about 3%, FSL unreadable because curves overlap. 24 s blocks (Massachusetts General): FSL about 8%, SPM about 22%. 30 s blocks (Luppi 2021): FSL about 21%, SPM about 38%.

Limits on using these numbers, applying the same caution I apply to the method papers:

- [R] They are whole-brain, any-location rates (line 175). [C] A rule that also requires the cluster to overlap a region of interest can only be positive less often, so these are upper bounds for such a rule. How much lower is unmeasured. The statement that many false clusters lie in the posterior cingulate cortex (line 67) is a reason the reduction could be large for motor regions [J].
- [R] Olszowy 2019 used a cluster-defining threshold of 3.09 (line 175). Luppi 2021 used 2.3. [R] In group analyses the more lenient threshold performs worse: "CDT p = 0.001 having much better FWE control than CDT p = 0.01" (EKLUND-ARXIV, page 2, Introduction). [J] No first-level measurement at 2.3 was found, so the direction is suggestive for single subjects, not established.
- [R] The "SPM" figures are SPM's noise model followed by FSL's cluster inference (line 175), not SPM's own small-volume correction as written in Fernández-Espejo 2014.
- [R] Olszowy 2019 itself warns that "resting state data are not perfect null data for task fMRI analyses" (line 127).
- The Olszowy figures are my readings of a plotted curve and are approximate to about one or two percentage points [J]. The paper prints no table of them.
- Huang 2018 used a different package, a fast sequence and its own design; its 93% does not transfer to any site's rule [J]. It is included because it is the only measured null rate I found for a tennis-imagery pipeline.
- [R] The Eklund 2012 abstract reports a range that starts at 1%, so some settings were conservative.

### 4.3 The nearest thing to a "no response possible" control

Huang 2018 scanned healthy volunteers during propofol-induced loss of responsiveness [R]: "We found robust brain activation in SMA/PreM for tennis imagery and PreM for squeeze imagery during LOR in one (P04) out of five studied subjects" (HUANG18 line 77), at a threshold tightened until the measured null rate was below 5%. The authors read this as covert consciousness, not as a false positive (line 95).

[J] This shows why a negative control must fix in advance what counts as "no response possible". If a positive in a sedated or anaesthetised person is re-read as awareness, the control cannot yield a false-positive rate. Young 2026 makes the same point [R]: "demonstration of covert command-following during general anesthesia may not necessarily indicate a false-positive result" (YOUNG26 line 109). A scan with no command at all does not have this problem.

## 5. Healthy volunteers who followed the command (task 4)

This is the mirror number: among people assumed to be following the command, how many did the rule call positive? No source checked independently that volunteers were following it.

| Source | Status | Positive | Not positive |
|---|---|---|---|
| Bardin 2011, Brain | Abstract only | Controls "showed consistent and accurate (for communication) blood-oxygen-level-dependent responses without exception"; 14 controls; no counts per task (ABS-BARDIN11) | None, by the abstract's wording |
| Edlow 2017, Brain | Abstract only | "in 16 matched healthy subjects ... responses to motor imagery (... 68.8-75.0%)" (ABS-EDLOW17). [C] 68.8% and 75.0% of 16 are 11 and 12 | [C] 5 and 4 of 16. The abstract does not say which figure is fMRI |
| Bodien 2017, Front Neurol (companion; its ten controls' hand-squeeze data were first reported in Edlow 2017, line 94) | Full text | Hand squeeze 7 of 10; tennis 9 of 10 (BODIEN17 lines 141, 190) | 3 of 10; 1 of 10 |
| Luppi 2021, NeuroImage: Clinical | Full text | None tested with the fMRI tasks (LUPPI line 130) | - |
| Monti 2010, N Engl J Med | Abstract only | Not in the abstract | - |
| Fernández-Espejo 2014, PLoS One (one hop) | Full text | Tennis, any region: 12 of 14 at 3 T; 12 of 14 (one run) and 13 of 14 (two runs) at 1.5 T. Supplementary motor area alone: 12, 10 and 11 of 14. Navigation, any region: 14 of 14 at 3 T; 12 of 14 and 14 of 14 at 1.5 T [C, counted from Tables 1 and 3, FE14 lines 111-139, 172-218] | The complements; one volunteer "failed to show any significant activation for any scanning session" on tennis (line 105) |
| Bardin 2012, Arch Neurol (same site as Bardin 2011) | Full text | "all controls demonstrated a statistically significant BOLD response"; 8 controls (BARDIN12 lines 75, 109) | 0 of 8 |
| Boly 2007, NeuroImage (one hop) | Abstract only | Classification "was correct for every volunteer"; number not in the abstract (`core_0ae2a3ca0a.json`) | - |
| Osborne 2015, Front Hum Neurosci | Full text | "13 out of 15 participants showed significant activity in the SMA (cluster level uncorrected p < 0.001)" (OSBORNE15 line 92) | 2 of 15 |

The pooled study's summary [R]: sites tested their fMRI and EEG methods "in healthy participants ...; across these studies, which included 5 - 16 healthy participants, 70-100% demonstrated responses to command" (POOLED-v1 line 145; the fMRI references given are Monti 2010, Bardin 2011 and Edlow 2017).

[C] These figures estimate sensitivity in the best case. A sensitivity of 70% to 100% is compatible with any false-positive rate, so they do not answer the question set.

## 6. Repeated testing (task 5)

### 6.1 Sessions, runs and tasks per person

| Source | What is stated |
|---|---|
| Pooled study | Participants were assessed "a variable number of times" (POOLED-v1 line 179). The numbers are not reported. Paradigms per site from APPENDIX p. 11 (Table S3): Weill Cornell four lines (hand, active and imagined; tennis; swim; spatial navigation); Massachusetts General one (hand imagery); Cambridge three (tennis, spatial navigation, communication); Liège two (tennis, spatial navigation); Columbia and Paris none |
| Luppi 2021 | Two tasks, one scan each, during a five-day admission (LUPPI lines 86, 122). Number of sessions not stated |
| Bodien 2017 | Two paradigms, two runs each combined into one test per paradigm, one session (BODIEN17 lines 94, 100) |
| Bardin 2012 | "One run of 16 trials each" (BARDIN12 line 85); one patient at two visits (line 113) |
| Jain 2023 | Up to three visits per patient (JAIN23 lines 88-132, Table 1) |
| Bardin 2011, Edlow 2017, Monti 2010 | Not opened. Edlow 2017's abstract gives a single fMRI time point, "post-injury Day 9.2 ± 5.0" |

### 6.2 The rule for combining results

Across paradigms the pooled study's rule is any-positive (line 151, quoted in section 3.5). Across sessions it gives three statements that are not the same rule [R]:

1. Methods: "If participants were tested across multiple days with either fMRI or EEG, we included only the best performance on the first day in our analyses" (POOLED-v1 line 147; POOLED-v2 line 113 has "only the best response on the first day").
2. Appendix: "When multiple fMRI assessments were available, we analyzed the first assessment" (APPENDIX p. 11, footnote b).
3. Limitations: "for consistency, we analyzed the best performance from each modality and are unable to determine the number of assessments that were excluded due to poor performance" (POOLED-v1 line 179; POOLED-v2 line 157 has "the best response on each imaging technique").

[C] Statement 2 allows one session. Statement 1 allows the best of several results within one day. Statement 3 allows the best of an unknown number of sessions. They imply different chance-positive rates (section 8.2).

[R] The study database recorded the "number of task-based fMRI and/or EEG sessions attempted, and number of task-based fMRI and/or EEG sessions with a positive or negative result" (POOLED-v1 line 147). [J] That sits uneasily with being "unable to determine the number of assessments that were excluded", and it means session-level counts exist.

### 6.3 Error rate per run, per session and per person

None is reported in any source opened [R, by reading]. The only per-test figures are nominal thresholds. Per-person rates under the any-positive rule are derived in section 8.

### 6.4 Every retest or within-person repeat result found

| Source | Who | Result |
|---|---|---|
| Bardin 2012, Arch Neurol | One patient, two visits | First visit: "activity in and near the ROI". Second visit: "a BOLD response outside of the ROI near the dorsolateral prefrontal cortex, without significant activity in the ROI" (BARDIN12 line 113). Both visits are treated as responses (line 123) |
| Jain 2023, Brain Commun, Table 1 (JAIN23 lines 88-132) | Five patients with two or more fMRI visits | PS01 negative, negative. PS08 negative, negative. PS11 negative, then positive. PS12 positive, then negative. PS20 negative three times. [C] Three concordant negative, two discordant, none positive twice |
| Fernández-Espejo 2014, PLoS One, Table 1 | 14 healthy volunteers, two sessions 4 to 114 days apart (FE14 line 83) | Tennis, any region: 11 positive at both, 1 negative at both, 2 discordant. Supplementary motor area alone: 9, 1 and 4 [C, counted] |
| Bodien 2017, Front Neurol | Two paradigms in one session | "All of the patients who demonstrated an fMRI response to hand squeezing or tennis playing failed to show an fMRI response to the other paradigm" (BODIEN17 line 214). Agreement between paradigms "was 60% in healthy subjects and 50% in patients" (line 192) |
| Luppi 2021, NeuroImage: Clinical, Table 1 | Two tasks | Of 8 positive patients, 3 were positive on both tasks [C] |
| Pooled study, Table S11b (APPENDIX p. 19) | 79 bedside-unresponsive people with both fMRI and EEG | fMRI positive 26, EEG positive 15, both 5; kappa 0.02 (-0.20, 0.21) |

How serial testing is treated elsewhere [R]: Fernández-Espejo 2014 says its healthy-volunteer misses stress "the need for repeated testing before strong conclusions can be made" (FE14 line 304). A 2026 meta-analysis counted patients "only once, that is, at the time CMD was identified" (LAIGAARD26 line 132), and found that concerns about the tests "were mainly related to lack of blinding to the reference standard" (line 264). A 2025 review by authors of the method advises "testing on multiple occasions to reduce the possibility of false negative findings" (KAZAZIAN25 line 215). [C] None of the three mentions that the same practice raises the number of chance positives.

## 7. One hop along the validation references, and the search (task 6)

### 7.1 References followed

| From | Reference followed | Outcome |
|---|---|---|
| Pooled study line 153, reference 28, cited for "minimizes spurious responses on fMRI" | Eklund 2016, Proc Natl Acad Sci U S A | Abstract only, plus part of the arXiv preprint. The abstract says parametric methods are "conservative for voxelwise inference and invalid for clusterwise inference" in group analyses (ABS-EKLUND16) |
| Pooled study line 153, references 31 and 32, cited for false negatives | Boly 2007, NeuroImage; Peterson 2015, NeuroImage: Clinical | Abstract only; full text |
| Luppi 2021 line 120 | Fernández-Espejo 2014; Monti 2010; Owen 2006 | Full text; abstract; abstract |
| Bodien 2017 line 100, reference 40 | Eklund 2016 | As above |
| Forgacs 2014 line 97, reference 7 | Bardin 2012 | Full text; its eAppendix with the analysis methods was not available |
| Huang 2018 line 95, reference 26 | Owen 2007, Science, "Response to comments" | Not found in Europe PMC (three queries, no hits). Known only through Huang 2018's sentence that imagery-region activation "was absent when healthy participants listened to but failed to follow instructions" |
| Fernández-Espejo 2014 line 304, reference 25, cited for "several methods have been used to ensure that the signature patterns of activity only occur when the participants wilfully ... follow the commands" | Owen 2007, Science, "Response to comments" | Not found, as above. The claim that the paradigm "was designed to minimise the possibility of false positives" (FE14 line 304) therefore rests, in what I could open, on a reference I could not read |
| Eklund arXiv preprint, Introduction | Eklund 2012, NeuroImage | Abstract only |

[J] On reference 28: the pooled study cites a paper whose finding is inflated cluster-wise false positives in support of a sentence saying its tasks minimise spurious fMRI responses. The paper documents that the problem exists. It does not show that these sites' rules avoid it.

### 7.2 The argument offered in place of a measurement

[R] Peterson 2015: "The probability of a participant - patient or healthy volunteer - activating the supplementary motor area merely by chance, at exactly the right point in the experimental task, sustaining that activity for precise 30-second intervals, and repeating the process several times, is incalculably low (Owen, 2013)" (PETERSON15 line 128). The pooled study argues similarly that the cognitive demands of the task "over minutes of sustained engagement ... minimizes spurious responses" (POOLED-v1 line 153).

[C] This is an argument about the brain, not about the statistic. The decision rule does not test for sustained activity at the right moments; it tests whether a regression against a block design passes a threshold. Olszowy 2019 measured how often that happens with no task, and found slow block designs the worst case (section 4.2). The argument therefore does not bound the rule's false-positive rate.

### 7.3 Searches run

All were Europe PMC searches; every query, time and hit count is in `work/search_log.tsv`, and raw results are in `src/searches/`. Hits were screened by title. Queries, with hit counts:

- Exact-title or identifier look-ups for the papers in section 2 (one to six hits each).
- `(TITLE:"false positive" OR TITLE:"false positives" OR TITLE:"false-positive") AND (ABSTRACT:"single-subject" OR ABSTRACT:"first level" OR ABSTRACT:"first-level" OR ABSTRACT:"single subject") AND ABSTRACT:"fMRI" AND (ABSTRACT:"resting" OR ABSTRACT:"null data")`: 0 hits.
- `("mental imagery" OR "motor imagery") AND fMRI AND ("disorders of consciousness" OR "vegetative state") AND ("false positive" OR "false positives" OR "false-positive" OR "specificity") AND OPEN_ACCESS:y`: 147 hits.
- `CITES:21354974_MED AND OPEN_ACCESS:y AND (healthy OR "false positive" OR specificity) AND (fMRI)` (papers citing Bardin 2011): 49 hits.
- `CITES:29050383_MED AND OPEN_ACCESS:y AND ("motor imagery") AND (fMRI) AND ("false positive" OR ... OR "healthy volunteers")` (citing Edlow 2017): 35 hits.
- `CITES:20130250_MED AND (TITLE:"false positive" OR ... OR TITLE:"reanalysis" OR TITLE:"re-analysis")` (citing Monti 2010): 1 hit, an EEG reanalysis reply.
- `("imagine playing tennis" OR "tennis imagery" OR "imagining playing tennis") AND fMRI AND ("did not follow" OR "not to follow" OR "uninstructed" OR ... OR "negative control" OR "control condition") AND OPEN_ACCESS:y`: 64 hits.
- `("covert command following" OR "covert awareness" OR "cognitive motor dissociation") AND fMRI AND ("test-retest" OR "retest" OR "reproducibility" OR "repeated sessions" OR "repeat scan" OR "second scan") AND OPEN_ACCESS:y`: 63 hits.
- `("mental imagery" OR "motor imagery") AND fMRI AND (propofol OR sevoflurane OR anesthesia OR anaesthesia OR sedation) AND "tennis" AND OPEN_ACCESS:y`: 60 hits.
- `CITES:39141852_MED AND ("false positive" OR ... OR "chance") AND (fMRI OR EEG)` (citing the pooled study): 68 hits.
- `DOI:"10.1126/science.1135583"`, `AUTH:"Owen AM" AND TITLE:"Response to Comments"`, `AUTH:"Owen AM" AND JOURNAL:"Science" AND PUB_YEAR:2007`: no hits.

### 7.4 What the search found, stated both ways

- **A negative-control study of any site's fMRI rule: searched, none found.** The nearest are Huang 2018 (its own pipeline) and Olszowy 2019 (whole-brain rates on Cambridge patients' task-free scans).
- **A test-retest study of the fMRI tasks in patients: searched, none found.** Retest results exist only as rows in tables (section 6.4).
- **A reanalysis of an fMRI method paper: searched, none found.** For EEG, one of Weill Cornell's listed method references is itself a reanalysis that, according to Peterson 2015, concluded that all patients called positive in another group's study "had instead generated false positives" (PETERSON15 line 140), with a published reply. That concerns EEG and I did not open it.
- **Critiques found and opened:** Nachev 2007, Science: "the presence of brain activation is not sufficient evidence for the associated behaviour ... unless one has also shown that the same activation cannot occur without it" (NACHEV07 line 51), with a proposed control instruction "Do not imagine playing tennis" (line 59). Young 2026, Neurocrit Care, lists five checks, including analysing "scans wherein no such task was presented" (YOUNG26 line 113), and says "they have not been directly tested" (line 109). Elwell 2023, J Neurosurg Anesthesiol, notes that "~25% of healthy participants do not demonstrate the expected functional neuroimaging responses" (ELWELL23 line 74). Bodien 2016, Open Neuroimag J: "few studies have determined the sensitivity, specificity, and diagnostic accuracy of this method" (BODIEN16 line 117).
- **Critiques and replies located but not opened:** Greenberg 2007, Science (abstract only: "the activity could reflect unconscious reactions to the last word in the command"); the Owen 2007 reply (not found); an editorial and four letters with an authors' reply on Monti 2010 (PubMed identifiers 20130248, 20484402, 20496461, 20496462, 20496463, listed in the Europe PMC record, no open text); a commentary on Edlow 2017 (identifier 29050402).
- **Support for specificity found:** only the argument in section 7.2 and the secondary report of the Owen 2007 reply. I found no measured specificity.
- **Not searched:** citation databases other than Europe PMC; papers citing Luppi 2021; preprint servers other than one arXiv item; conference abstracts; non-English literature. Hits beyond the first 25 to 60 per query were not screened.

### 7.5 One standard applied both ways

- The pooled study treats a missing response in healthy volunteers and bedside command-followers as test failure, "i.e., 'false negative'" (POOLED-v1 line 153), and treats a positive in a bedside-unresponsive person as "specific" (same line). [J] If the test is accepted as fallible in one direction on the evidence of volunteers, the other direction needs evidence of the same kind, and there is none.
- Low agreement between paradigms and between techniques is attributed to fluctuation in arousal or awareness (BODIEN17 line 214; POOLED-v1 line 177). [C] Chance positives predict the same low agreement (section 9).
- On my side: the measured null rates are whole-brain, come from different settings, and include my approximate figure readings. They show that nominal levels cannot be assumed. They do not show what any site's rate is.

## 8. What this implies for the pooled study (task 7)

All numbers in this section come from `work/chance_positives.py`; its output is `work/chance_positives.out`. The script reads no data files; every input is typed in with its source.

### 8.1 Inputs taken from the pooled study [R]

- Bedside-unresponsive participants and positives on fMRI or EEG, by site (APPENDIX p. 15, Table S7): Weill Cornell 22 and 10; Columbia 39 and 6; Massachusetts General 15 and 5; Cambridge 70 and 26; Liège 52 and 12; Paris 43 and 1. The table does not split fMRI from EEG.
- Pooled fMRI result (APPENDIX p. 16, Table S8; p. 18, Table S10b): 140 bedside-unresponsive participants had fMRI and 37 were positive. Of 75 participants who did follow commands at the bedside and had fMRI, 26 were positive.
- Both techniques (APPENDIX p. 19, Table S11b): 79 bedside-unresponsive participants; fMRI positive only 21, EEG positive only 10, both 5, neither 43.
- Paradigms per site: section 6.1.
- [R] The limitations paragraph attributes site differences to "heterogeneous strategies to acquire, analyze, and interpret data, leading to differences in the number, type, and ordering of the tasks" and gives the range of site proportions as "2% to 45%" (POOLED-v1 line 179).

### 8.2 Derivation [C]

Let *a* be the chance that one paradigm is called positive in a person who produces no task-related response. Let *k* be the number of paradigms per session and *m* the number of sessions that could contribute.

- Any-positive rule, independent tests: chance that the person is called positive = 1 − (1 − *a*)^(*k*·*m*).
- Without independence, for the same *a*: between *a* (errors perfectly correlated) and the smaller of 1 and *k*·*m*·*a*.
- First session only, one paradigm: *a*.
- Same paradigm positive in both of two sessions, any of *k* paradigms: 1 − (1 − *a*²)^*k*.
- Expected chance positives among *n* people: *n* times the per-person value; the count is binomial if people are independent.

Assumptions, each of which can fail:

1. The same *a* applies to every person, paradigm and site.
2. Tests within a person are independent. Correlated noise or motion would make errors cluster in the same people, which lowers the number of people affected and moves the result towards the lower bound.
3. Every participant received every paradigm listed for the site. The pooled study does not say.
4. People are independent.
5. Site denominators from Table S7 are used as if all had fMRI. The study gives only the total, 140 of 241.
6. For the pooled fMRI figure, the 140 are spread over the four fMRI sites in proportion to their Table S7 denominators.

How fast the any-positive rule inflates the per-person rate (section 1 of the output):

| Per-paradigm rate *a* | 1 test | 2 tests | 3 tests | 4 tests | 5 tests |
|---|---|---|---|---|---|
| 5% | 5% | 10% | 14% | 19% | 23% |
| 10% | 10% | 19% | 27% | 34% | 41% |
| 20% | 20% | 36% | 49% | 59% | 67% |

Effect of the rule for repeats (section 3 of the output), at *a* = 10% and two paradigms per session: first session only 19%; best of two sessions 34%; best of three 47%; replication required in a second session 2%.

### 8.3 Chance positives if every rule held its nominal 5% [C]

| Site | Bedside-unresponsive *n* | Observed positive on fMRI or EEG | fMRI paradigms assumed | Expected chance fMRI positives [central 95% range] |
|---|---|---|---|---|
| Weill Cornell | 22 | 10 | 4 or 5 | 4.1 [1-8] or 5.0 [1-9] |
| Massachusetts General | 15 | 5 | 1 | 0.8 [0-3] |
| Cambridge | 70 | 26 | 2 or 3 | 6.8 [2-12] or 10.0 [5-16] |
| Liège | 52 | 12 | 2 | 5.1 [1-10] |
| All fMRI-assessed, pooled | 140 | 37 on fMRI | Site mix | 14.7 to 18.3 |

Reading: at the nominal level and under assumptions 1 to 6, chance alone would supply between about four tenths and one half of the 37 fMRI positives, and the observed 37 lies above the range chance produces (section 6 of the output). So if the nominal level held, chance would not account for all the fMRI positives. In the site rows the observed count is above the central range at all four sites, but those rows compare fMRI-only expectations with counts that include EEG positives, so they overstate the excess.

### 8.4 What per-paradigm rate would make chance sufficient [C]

For the pooled fMRI result (37 of 140, 26%), the per-paradigm rate at which chance alone gives that proportion in expectation is 26% with one test per person, 14% with two, 10% with three, 7% with four and 6% with five (section 6 of the output).

By site, against the fMRI-or-EEG counts and counting fMRI paradigms only: Weill Cornell 11% to 14%; Massachusetts General 33%; Cambridge 14% to 21%; Liège 12% (section 5 of the output). If every listed fMRI and EEG paradigm is treated as one test with a common rate, the values are Weill Cornell 8% to 10%, Massachusetts General 18%, Cambridge 9% to 11%, Liège 4%, Columbia 15% and Paris 2% (section 5b). EEG false-positive rates were not reviewed here, so the second set is arithmetic only.

### 8.5 Putting in the measured rates [C]

The only measured rates are whole-brain (section 4.2). Taken at face value as the per-paradigm rate, they predict more positives than were observed: with FSL's noise model at 8 mm (about 21%), 54 to 64 of 140; with SPM's (about 38%), 88 to 98 (section 7 of the output). So the complete rules, with their region-of-interest step, must have a lower rate than the whole-brain figures. That is expected, since those figures are upper bounds.

Let *f* be the unmeasured share of whole-brain false positives that would also satisfy a site's region-of-interest rule. *f* is a scenario setting, not an estimate.

| Whole-brain measured rate | *f* = 1 | *f* = 0.5 | *f* = 0.25 | *f* = 0.1 |
|---|---|---|---|---|
| About 21% (FSL noise model, 8 mm) | 54 to 64 | 29 to 36 | 15 to 19 | 6 to 8 |
| About 38% (SPM noise model, 8 mm) | 88 to 98 | 51 to 60 | 27 to 33 | 11 to 14 |
| About 52% (FSL noise model, 4 mm) | 108 to 116 | 66 to 76 | 36 to 44 | 15 to 19 |

Cells are expected chance positives among the 140 fMRI-assessed, bedside-unresponsive participants; 37 were observed.

[C] The per-paradigm rate at which chance would suffice (7% to 14% for two to four paradigms) lies between the nominal level and the measured whole-brain rates. [J] The evidence opened therefore cannot say how the 37 positives divide between chance and real responses. A division in which chance supplies most of them and a division in which it supplies well under half are both compatible with what has been measured. The missing quantity is *f*, or equivalently the rule's false-positive rate measured directly.

For which methods no measured rate exists or could be opened:

- **Weill Cornell (Bardin 2011):** paper not opened; the analysis details are in an unavailable eAppendix; no measured rate found for a false-discovery-rate rule with 16-second blocks.
- **Massachusetts General (Edlow 2017):** paper not opened. For the companion rule there is no measurement; the nearest is the whole-brain FSL reading for 24-second blocks (about 8% in Cambridge patients, about 40% in healthy adults of the Beijing set), from single long runs, whereas the site combines two runs of 120 analysed seconds each. I judge these not comparable.
- **Cambridge (Luppi 2021; Monti 2010):** whole-brain rates exist for the same research group's patients (about 21% for FSL's noise model at a stricter cluster-defining threshold than Luppi 2021 used). No rate with the region-of-interest step. Monti 2010's rule not opened.
- **Liège (Monti 2010):** rule not opened; no measured rate found.
- **Cambridge "Communication" paradigm:** no method paper named, no rate.

### 8.6 The same arithmetic for the original cohorts [C]

From section 11 of the output. In Luppi 2021, 8 of 21 patients were positive on either of two tasks; chance at the nominal 5% gives 2.0 [0-5], and a per-task rate of 21% would give 8. In Bodien 2017, 3 of 7 bedside-unresponsive patients were positive on either of two paradigms; chance at 5% gives 0.7 [0-2].

For Monti 2010 the abstract reports 5 of 54 patients positive across two tasks. If the rule were "either task positive" and each task held exactly 5%, chance alone would give 54 × (1 − 0.95²) = 5.3 [1-10]. If the rule required both tasks, chance would give 0.1. Which rule applies could not be checked because the paper was not opened, so this is a conditional calculation and no more.

### 8.7 Two checks inside the pooled study's own tables [C]

**Bedside command-followers versus bedside-unresponsive.** fMRI was positive in 26 of 75 (35%) people who follow commands at the bedside and in 37 of 140 (26%) who do not. The difference is 8 percentage points, with a 95% interval from −5 to +21 (section 8 of the output). Suppose a person who really follows the command in the scanner is called positive at the same rate whether or not they also respond at the bedside, and call the per-person chance-positive rate *c*. Then the share of the bedside-unresponsive group who are covert followers is (0.264 − *c*) / (0.347 − *c*):

| Per-person chance-positive rate *c* | 0% | 5% | 10% | 20% | 26% |
|---|---|---|---|---|---|
| Implied share of covert followers | 76% | 72% | 67% | 44% | 0% |

So the two proportions, taken together with a low chance-positive rate, imply that roughly three quarters of bedside-unresponsive participants were covertly following commands, three times the proportion the study reports as having cognitive motor dissociation on either technique: "60 (25%) responded to the command-following task on fMRI, EEG, or both" (POOLED-v1 line 163). The alternatives are that the per-person chance-positive rate is substantial, or that the assumption of equal sensitivity fails, for example because the two groups came from different sites and paradigms. The tables do not allow that to be checked. Jain 2023 shows the same pattern at one site: 4 of 10 bedside command-followers and 3 of 9 bedside-unresponsive patients were fMRI-positive at first visit [C, counted from JAIN23 Table 1].

**Agreement between fMRI and EEG.** Among the 79 with both, 26 were fMRI-positive, 15 EEG-positive and 5 both. Independence predicts 26 × 15 / 79 = 4.9, with a central 95% range of 2 to 8 (section 9 of the output). If instead a subgroup were covertly following commands and each technique detected its members independently, with no chance positives, the expected number of double positives would be 14.1 [8-21] for a subgroup of 35%, 9.9 [5-16] for 50%, 6.6 [2-12] for 75%, and 4.9 only if all 79 were covert followers. The observed 5 is below the range for a 35% subgroup, at the edge for 50%, and unremarkable for 75% or more, or for pure chance. Adding chance positives to the subgroup account pulls its prediction towards 5. The interval is wide, so this check is weak on its own; it points the same way as the first.

## 9. Rival explanations and the most informative observation (task 8)

### 9.1 What each explanation predicts [J, reasoning from the definitions]

| Explanation of a positive scan in a bedside-unresponsive person | Scan with no commands, task timing imposed | Commands played but a different instruction (for example "do not imagine"), or listener cannot understand | Retest of positives | Agreement across paradigms and with EEG | Other marks |
|---|---|---|---|---|---|
| Statistical false positive: slow noise fitting a slow block design, cluster inference, many paradigms and regions | Positive at about the same rate as in the task scans | Positive at the same rate | Replicates at about the per-test rate, so rarely | At the independence level | Rate rises with the number of paradigms, with longer blocks, with less smoothing; small clusters; location not tied to the task |
| Artefact locked to the spoken cues: head motion, startle, breathing or arousal changes at each cue | Negative, since there are no cues | Positive | Replicates if the person's reaction to cues is stable | Across fMRI paradigms yes; with EEG not necessarily | Correlates with motion or physiological traces at cue times |
| Automatic, non-volitional response to the words (Nachev 2007; Greenberg 2007 abstract) | Negative | Positive | Replicates | Unclear for EEG | Brief response at cue onset, not sustained through the block |
| Analyst flexibility: region or threshold chosen after seeing the map, unblinded reading | Depends on the analyst | Depends on the analyst | Poor | Poor | Positive rate falls when the rule is frozen and run blind; positives outside the stated region |
| Real, stable covert command-following | At the true false-positive rate of the rule | Negative | Replicates at about the sensitivity seen in volunteers (roughly 70% to 90%) | Above independence, unless nearly everyone is a covert follower | Task-specific location; correct answers to questions with known answers |
| Real but fluctuating covert command-following | At the true false-positive rate of the rule | Negative when the person complies | Low | Near independence | As above, when present |

Two points follow [C]. First, retest and cross-technique agreement cannot separate chance positives from real but fluctuating awareness, because both predict low agreement. Second, the scan with no commands separates chance from every other row, and a changed-instruction run separates the two cue-driven rows from real command-following.

What exists bears on the first, second and fourth rows:

- Positives were recorded outside the stated region (BARDIN12 line 113), with unlabelled regions (LUPPI Table 1), and at a seventh site at "an uncorrected p < 0.001" after no activation survived the corrected threshold (GIBSON14 line 121).
- The positives in bedside-unresponsive patients in Bodien 2017 were small (0.5% to 1.3% of the region) and none repeated on the second paradigm.
- Hand movements were not monitored in Bodien 2017 (line 206), so the cue-locked artefact row is untested there.
- The Monti 2010 abstract reports one patient who answered yes-or-no questions in the scanner. That is the mark of the fifth row. The abstract gives no number of questions, and I could not open the paper.

### 9.2 The single most informative observation existing recordings could supply

**Run each site's fMRI decision rule, unchanged and automated, on the same patients' task-free scans with the site's task timing imposed, and count how many people are called positive, with the region-of-interest step and the any-paradigm rule included.**

Reasons [J]:

- It measures directly the quantity this review was asked about, for the real rule, in the real population and scanner. Every number in section 8 would then stop being conditional on an assumed rate.
- It separates the first row of the table from all others, including fluctuating awareness, which retests cannot do.
- It needs no new scanning for at least one site. Task-free scans of 73 people from the Cambridge impaired-consciousness group have already been run through FSL's and SPM's noise models with a 30-second dummy design at the whole-brain level (OLSZOWY lines 146, 175), and those scans "can be obtained from us upon request" (line 203). Only the region-of-interest step of the site's rule is missing. Whether the other three sites hold task-free scans of their participants was not verified.
- A closely related check uses the task scans themselves with the block timing shifted or scrambled, as Olszowy 2019 did for task data with wrong designs (line 161) and as Young 2026 proposes (YOUNG26 lines 113 and 115).

Two further observations would come from existing material and are cheaper, though each settles less:

- **From the consortium database:** among bedside-unresponsive participants with two or more fMRI sessions and at least one positive, how many were positive more than once. The database holds sessions attempted and sessions positive (POOLED-v1 line 147). This distinguishes stable real responses from everything else, but not chance from fluctuation.
- **From an open data set:** Huang 2026, Sci Data, released fMRI from 26 healthy volunteers performing tennis, navigation and hand-squeeze imagery under graded propofol, with rest scans, on OpenNeuro (accession ds006623; HUANG26 lines 58, 100, 269). Each site's rule could be run on the rest scans and on the unresponsive periods. The second use carries the interpretive problem described in section 4.3.

## 10. Not verified

- **Bardin 2011, Brain; Edlow 2017, Brain; Monti 2010, N Engl J Med:** full texts and supplements not opened. Everything about their decision rules, negative controls, sessions per person and retests is unverified. Tried: open-data mirror listing (no files for PMC3044833 and PMC6059097; Monti 2010 has no PubMed Central copy); Europe PMC full-text and supplementary-file endpoints, five rounds between 07:26 and 18:09 UTC, all HTTP 500 or 503. Publisher pages were not fetched, as instructed.
- **Whether Bodien 2017's rule is the rule of Edlow 2017, and whether Forgacs 2014's is the rule of Bardin 2011:** stated or implied by the later papers, not checked against the originals.
- **Bardin 2012 eAppendix** (univariate analysis methods): not available.
- **Eklund 2012 and Eklund 2016:** abstracts only; the arXiv preprint of the latter was read in part (abstract, introduction, and one passage of the discussion).
- **Owen 2006, Boly 2007, Greenberg 2007, Stender 2014:** abstracts only. **Owen 2007 reply:** not found.
- **Correspondence on Monti 2010 and the commentary on Edlow 2017:** located by identifier, not opened.
- **Olszowy 2019 positive rates:** read from 300-dpi renderings of Supplementary Figs 2 and 3 with `work/digitise_olszowy.py`; approximate; some values unreadable where curves overlap. The paper's code repository, which may hold exact values, was not attempted.
- **Secondary figures for Monti 2010** (4 of 23 vegetative, 1 of 31 minimally conscious): taken from Peterson 2015 and Forgacs 2014 only.
- **Per-site numbers of participants given fMRI, paradigms actually administered per participant, and sessions per participant in the pooled study:** not reported, so assumptions 3, 5 and 6 of section 8.2 are untested.
- **Independence of tests within a person** (assumption 2): untested; no source reports within-person correlation of results under no-task conditions.
- **Sources only searched by keyword, not read through:** Kazazian 2025, Laigaard 2026, Bodien 2016, Gibson 2014, Elwell 2023, Osborne 2015. Downloaded and not used: Eklund 2019, Hum Brain Mapp; Schnakers 2020, Brain Sci; Schnakers 2025, Brain Commun; the Huang 2018 supplementary PDF; the Jain 2023 and Laigaard 2026 supplements.
- **Whether task-free scans exist for the pooled participants at Weill Cornell, Massachusetts General and Liège:** not verified.
- No result in this report was reproduced from raw imaging data. Nothing here measures a site's false-positive rate.

## 11. Tools and access

- **Interruption:** the run was interrupted once by a usage limit and resumed. Work before and after the interruption used the same directory, scripts and logs. No work was delegated.
- **Routes used:** `curl` through the preconfigured proxy to (a) the Europe PMC search service at `www.ebi.ac.uk/europepmc/webservices/rest/search`, (b) the Europe PMC full-text and supplementary-file endpoints, (c) the PubMed Central open-data mirror at `pmc-oa-opendata.s3.amazonaws.com`, and (d) `arxiv.org` for one preprint.
- **Local tools:** `pdftotext` and `pdftoppm` for PDFs; Python 3 run with `-I` for every script that reads a downloaded file.
- **Scripts and outputs in `work/`:** `chance_positives.py` and `chance_positives.out` (section 8); `digitise_olszowy.py` with `digitise_olszowy_suppfig2_4mm.out` and `digitise_olszowy_suppfig3_8mm.out` (section 4.2); `epmc_search.py` with `search_log.tsv`; `epmc_abstract.py`; `mirror_fetch.sh` with `fetch_log.tsv`; `docx2txt.py`; `ctx.py` (prints text around a search term with line numbers); `manifest_sha256.txt` (SHA-256 of every downloaded file). Queries made in the first minutes of the run, before the search helper existed, were the four DOI look-ups whose results are in `src/status/`.
- **Unavailable or failing:**
  - Europe PMC full-text endpoint: HTTP 500 or 503 for PMC3044833 and PMC6059097 at 07:26, 07:30, 07:31-07:32, 18:04 and 18:09 UTC (responses saved in `src/status/`). The endpoint was unstable for open-access papers too: for PMC8102619 it returned an error page, then the article once, then 503. A 500 or 503 therefore does not show whether a paper is withheld or the service was down.
  - Open-data mirror: no files for PMC3044833 (Bardin 2011), PMC6059097 (Edlow 2017), PMC4948312 (Eklund 2016), PMC5917770 (Curley 2018, Brain) or PMC11515113 (Bodien 2025, Neurol Clin Pract).
  - Europe PMC index: no record for the Owen 2007 reply in Science.
- **Not attempted, as instructed or because the host was not among the stated routes:** article pages at `europepmc.org`, `pmc.ncbi.nlm.nih.gov` and `www.sciencedirect.com`; publisher sites; the code repository of Olszowy 2019; the OpenNeuro data set. No paywall, login, bot check or text-mining reservation was worked around, and no network or permission setting was changed.
- **A point for the reader to judge:** five files read from the open-data mirror carry the mirror's licence code "TDM" and are author manuscripts, not open-access articles: version 2 of the pooled study, Bardin 2012, Forgacs 2014, Nachev 2007 and Young 2026. I read that code as marking manuscripts the mirror distributes for text mining, and did not verify it against a licence text. If those files should be set aside, the affected statements are: the version 2 wording in section 6.2 (the version 1 wording stands alone); the Weill Cornell rule and the two-visit patient (sections 3.3 and 6.4); and the quotations from Nachev 2007 and Young 2026 (sections 4.3, 7.4 and 9.2).
