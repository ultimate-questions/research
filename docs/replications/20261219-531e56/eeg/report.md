# EEG command-following tests in the pooled six-site study: how often they call a response when none is possible

| Method paper (site that cites it in appendix Table S2) | What was opened | Decision rule in a few words | Negative control (n positive of n tested) | Healthy volunteers who followed the command | Sessions per person | Retest result |
|---|---|---|---|---|---|---|
| Goldfine 2011, Clin Neurophysiol (Weill Cornell) | Full text, author manuscript, PMC3162107 version 1. Supplementary table and figures not available | Task versus rest spectra, Two Group Test at p ≤ 0.05 for each channel and frequency (4 to 24 Hz). Positive needs (1) the same channel and band in two runs, uncorrected, and (2) at least one difference surviving FDR 0.05 with all runs combined. Any channel, band or direction counts. Rule written after seeing the healthy data | None reported | 5 of 5 positive (motor task 4 of 4 analysable, navigation task 5 of 5) | Healthy: one session, 2 to 4 runs per task. Patients: 1 or 2 visits, 2 to 6 runs per task per visit | 2 patients tested at two visits, both with bedside and fMRI command-following: one positive then indeterminate, one indeterminate on both tasks at both visits |
| Goldfine 2013, Lancet (Weill Cornell). A reanalysis of the Cruse 2011 data, not a validation of the Cornell method | Full text, author manuscript, PMC3641526 version 1. Web appendix not available | Reanalysis: classifier accuracy over all block pairs, permutation test on whole blocks, FDR across people. Second analysis with the Goldfine 2011 spectral test | None (no condition in which following was impossible). On reanalysis 1 of 16 patients significant before FDR, 0 of 16 after, 0 of 16 on the spectral test | "positive normals remained significant" (count not in main text. 2 of 5 according to the original authors' reply as quoted in Peterson 2015, Neuroimage Clin) | One recording per person (the Cruse 2011 data) | None |
| Forgacs 2014, Ann Neurol (Weill Cornell) | Full text, author manuscript, PMC4354809 version 1 | Contains no EEG command-following test. Visual grading of resting EEG and sleep by one neurophysiologist. Command-following was assessed by fMRI only | None reported, and not applicable | None for an EEG task | 62 EEG studies in 44 patients | Not reported for command-following |
| Curley 2018, Brain (Weill Cornell) | Abstract only (Europe PMC record). PMC5917770 is not open access and not in the mirror | Abstract: "Two Group Test, P ≤ 0.05, with false discovery rate correction" | Not opened. None in abstract | 15 of 15 (abstract) | Not stated in abstract | Not stated in abstract. Abstract: 5 of 9 "statistically indeterminate" patients became positive after runs were regrouped by background state |
| Claassen 2019, N Engl J Med (Columbia, Paris) | Abstract only. Method as described in Egbebike 2022, Lancet Neurol (author manuscript PMC9476646 version 1, opened) | Egbebike 2022: linear SVM on band power, AUC, one-tailed permutation test, Benjamini-Hochberg across a patient's recordings. Positive if "at least one recording" is positive | Not opened. None reported in the Egbebike 2022 main text | Not in abstract. Egbebike 2022: "all 14 healthy volunteers" (15 recorded) | Not in abstract. Egbebike 2022: median 1 recording per patient (interquartile range 1 to 2) in the original cohort, 2 (1 to 3) in the combined cohort | No retest concordance in what was opened |
| Cruse 2011, Lancet (Cambridge, Liège) | Abstract only. Described in Goldfine 2013, Peterson 2015 and Cruse 2012, PLoS One (all opened) | Goldfine 2013 and Peterson 2015: linear SVM, hand versus toe imagery in blocks of 15 trials, tested on neighbouring block pairs, binomial test on trial accuracy | Not opened. Cruse 2012 says a healthy not-following contrast was done in Cruse 2011 (C12 L74, citing its reference 9). Its n and result were not seen. Modified 2012 method: 0 of 6 healthy people, 0 of 12 comparisons | 9 of 12 (Peterson 2015) | Not stated in abstract | None in what was opened. Reanalysis by Goldfine 2013: 3 of 16 patients fell to 0 of 16 |
| Lulé 2013, Clin Neurophysiol (Liège) | Abstract only. Reanalysed in Noirhomme 2014, Neuroimage Clin (opened) | Noirhomme 2014: four-choice auditory P3 interface, stepwise LDA, leave-one-out, binomial bound (at least 7 of 14 correct against 25% chance) | None in abstract. Simulation in Noirhomme 2014: this rule calls 8% of random data positive | 13 of 16 "able to communicate" (abstract) | Not stated. Abstract: "4 training trials and 10 -12 questions" | None. Reanalysis by Noirhomme 2014: 3 of 16 patients above the binomial bound, 1 of 16 by permutation test, 0 of 16 after FDR across patients |
| Lesenfants 2018, Clin EEG Neurosci (Liège) | Abstract only | Classification of attention versus rest from spectral entropy. Threshold not in abstract | None in abstract. 0 of 10 VS/UWS patients responded (patients, not a group known to be unable) | 20 of 20 (abstract: "all healthy subjects") | Not stated | Not stated |
| Edlow 2017, Brain (Mass. General, fMRI and EEG) | Abstract only. PMC6059097 is not open access and not in the mirror | Not stated in abstract | Not opened | 68.8 to 75.0% of 16 responded to motor imagery (a range over fMRI and EEG, abstract) | Abstract gives one EEG time point (day 9.8 ± 4.6) | Not stated |

## Findings in brief

1. **No measured false-positive rate was found for any of the EEG methods as used in the pooled study.** Three of the nine method papers could be opened in full. None of the three contains a condition in which following the command was impossible or was not asked. For the other six only abstracts could be opened, and no abstract reports such a condition. The Europe PMC search found no later study that measured it for the Cornell spectral method, the Columbia and Paris classifier method, the Massachusetts General EEG method or the Liège entropy method.
2. **What exists instead is of three kinds.** (a) One small control in people, for a modified version of the Cambridge method: 0 of 6 healthy volunteers were positive when told not to follow (Cruse 2012, PLoS One). A result of 0 of 6 leaves rates up to 0.39 per person unexcluded. (b) Simulations on random data for the family of rules that test cross-validated accuracy against a binomial distribution: 7 to 13% positive at a nominal 5% (Noirhomme 2014). (c) Two reanalyses in which patient positives disappeared when the statistical test was changed: 3 of 16 to 0 of 16 for Cruse 2011 (Goldfine 2013), and 3 of 16 to 1 of 16 by permutation test and 0 of 16 after correction across patients for Lulé 2013 (Noirhomme 2014).
3. **The mirror number is well documented and high.** Healthy volunteers who followed the command were positive in 5 of 5, 15 of 15, 14 of 14 (or 14 of 15), 9 of 12, 13 of 16, 20 of 20 and about 11 to 12 of 16. This shows sensitivity in healthy people. It says nothing about how often the tests are positive when nobody follows.
4. **Repeated testing is not controlled in the pooled study and cannot be reconstructed from it.** The main text says the "best performance on the first day" was used, the appendix says the "first assessment" was used, and the limitations paragraph says the authors "are unable to determine the number of assessments that were excluded due to poor performance". A participant counted as positive after "at least one" positive paradigm. Sites listed 1 to 4 EEG paradigms.
5. **By calculation, the pooled EEG result is not far above what chance would give under assumptions the paper does not let one check.** Among people with no bedside command-following 28 of 180 were EEG-positive. With one session, a 5% rate per test and each listed paradigm as a separate independent test, chance alone gives an expected 13 to 18 of 180 (10 to 15 if hand and toe count as one test). At 8% per test with one session the expected chance count is 15 to 28, and with two sessions at 5% it is 19 to 34. Chance alone at exactly 5% per person does not reproduce 28 of 180.
6. **Internal evidence that EEG positivity carries some signal exists but is modest.** EEG was positive in 23 of 80 people who follow commands at the bedside against 28 of 180 who do not (odds ratio 2.19, Fisher p = 0.018, my calculation). The Claassen 2019 abstract reports an association with 12-month outcome. Against that, EEG and fMRI positivity in the same 79 people were statistically unrelated (5 double positives observed, 4.94 expected under independence), and the test was negative in 57 of 80 people who do follow commands.
7. **The single most informative missing observation** is the positive rate of each site's unchanged pipeline when it is run on the same patients' own command-free EEG with sham command timing, counted per test and per person under the site's own repeat rule. Section 8 explains why.

## Conventions

Three kinds of statement are kept apart and labelled: **Source** (what a file I opened says), **Calculation** (what follows by arithmetic or valid argument, with the script named) and **Judgement** (my assessment). Strength of inference is described in words only.

Locators. "L" followed by a number is the line number in the plain-text file as downloaded from the mirror (one paragraph per line). All paths are relative to `/tmp/claude-0/s/175749385865/scratchpad/round3/eeg/`.

| Tag | File | What it is |
|---|---|---|
| P1 | `src/pooled/PMC7617195.1.txt` | Pooled study, Bodien 2024, N Engl J Med, author manuscript version 1 (EMS197475) |
| P2 | `src/pooled/PMC7617195.2.txt` | Same, version 2 (NIHMS2018757) |
| App | `src/pooled/EMS197475-supplement-supplement.pdf` (text in `work/pooled_supplement_layout.txt`, and in reading order in `work/pooled_supplement_reading_order.txt`) | Supplementary appendix, 21 pages. "App p. N" is the PDF page |
| G11 | `src/PMC3162107/PMC3162107.1.txt` | Goldfine 2011, Clin Neurophysiol |
| G13 | `src/PMC3641526/PMC3641526.1.txt` | Goldfine 2013, Lancet |
| F14 | `src/PMC4354809/PMC4354809.1.txt` | Forgacs 2014, Ann Neurol |
| E22 | `src/PMC9476646/PMC9476646.1.txt` | Egbebike 2022, Lancet Neurol |
| C12 | `src/PMC3503880/PMC3503880.1.txt` | Cruse 2012, PLoS One |
| N14 | `src/PMC4053638/PMC4053638.1.txt` | Noirhomme 2014, Neuroimage Clin |
| Pe15 | `src/PMC4375779/PMC4375779.1.txt` | Peterson 2015, Neuroimage Clin |
| abs | `src/epmc/doi_N.json` | Europe PMC record with abstract (N given in section 1) |

Every passage quoted from a source was checked against the downloaded file with `work/verify_quotes.py` (list in `work/quotes.tsv`, result in `work/verify_quotes_output.txt`: 179 of 179 found). Quotations from abstracts were checked against the abstract text in the Europe PMC record. Quotation marks are also used for search terms, for table labels copied from the appendix and for my own names of decision rules. Those are not in the list.

## 1. Sources obtained and identified

Mirror URL pattern: `https://pmc-oa-opendata.s3.amazonaws.com/<PMCID>.<version>/<PMCID>.<version>.txt` (also `.xml`, `.json`). Abstract URL pattern: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%22<doi>%22&resultType=core&format=json`. SHA-256 values for all 122 downloaded files are in `work/checksums_src.txt`. The md5 of seven main files matched the md5 in the mirror's own metadata (`work/md5_check.txt`).

| Paper | What opened | Identifier and version | Licence code in mirror metadata | SHA-256 of the file read |
|---|---|---|---|---|
| Bodien 2024, N Engl J Med (pooled study) | Full text, two versions, plus appendix PDF and main PDF | PMC7617195 v1 (EMS197475), v2 (NIHMS2018757), DOI 10.1056/NEJMoa2400645 | v1 CC BY, v2 TDM | v1 txt `1c5a595e0e08e074f000a65633b37fb03f3202e484bd7276c8d57e5446e97828`. v2 txt `98733be16c96ac0e41246c494cf004e95b67b91786881cb92df121999d972604`. Appendix PDF `66f7d8bcbfbfde805ac4842a277cb605cf17a10f3b5269bbf4107b8c5e340190`. Main PDF `355e9632c13687a2a763f611cd02cac56892565f27e3fcee75e53193a171e6f9` |
| Goldfine 2011, Clin Neurophysiol | Full text (author manuscript). Supplementary Table S1, Appendix A and Figures S1 to S11 are not in the mirror | PMC3162107 v1 (NIHMS286607), DOI 10.1016/j.clinph.2011.03.022, `doi_1.json` | TDM | `416cbf8679d0f50842428aaf5bfeb2c20a66ec0c19f631c9a61bcce0310f086a` |
| Goldfine 2013, Lancet | Full text (author manuscript). Web appendix not in the mirror | PMC3641526 v1 (NIHMS461227), DOI 10.1016/S0140-6736(13)60125-7, `doi_2.json` | TDM | `088244b3ce5ed304145c15bdb7aada06a8b892d50a4666a373d2d5ec33d0ca2c` |
| Forgacs 2014, Ann Neurol | Full text (author manuscript) | PMC4354809 v1 (NIHMS634890), DOI 10.1002/ana.24283, `doi_3.json` | TDM | `32c282332864424eb5a90c913e80b12ee62873249e2d3ba3072beafe05a61575` |
| Curley 2018, Brain | Abstract only | PMID 29562312, PMC5917770 (not open access, 0 keys in mirror), `doi_4.json` | n/a | `3cbd3f9fd1bce0c5d0857abeca999d9dc596ab95d714da698b710c1c19fe0a04` |
| Claassen 2019, N Engl J Med | Abstract only | PMID 31242361, no PMCID, `doi_5.json` | n/a | `7e70d9ca6d9874fa5af438962c6d9ce04a3d60dac40ff5d1c461c935939eaf4e` |
| Cruse 2011, Lancet | Abstract only | PMID 22078855, no PMCID, `doi_6.json` | n/a | `1c89e96e384187a8de37fc7388b1de8f50806a5c52862fb65342545d5c71510d` |
| Lulé 2013, Clin Neurophysiol | Abstract only | PMID 22920562, no PMCID, `doi_7.json` | n/a | `bb635b6021a3a1dafbf7da273985880d1dbae8765cc8021e874f36bd3e958d5a` |
| Lesenfants 2018, Clin EEG Neurosci | Abstract only | PMID 27821482, no PMCID, `doi_8.json` | n/a | `e8f1742207fe8b234fc653f8c490efdd9d27dc9b4a8de87f51c6e55f572830e3` |
| Edlow 2017, Brain | Abstract only | PMID 29050383, PMC6059097 (not open access, 0 keys in mirror), `doi_9.json` | n/a | `7a5c5dc5694027d6aaad1fc1f0f98e47db1cc8a422b25526b8f445135ad465f0` |
| Egbebike 2022, Lancet Neurol (same group and method as Claassen 2019) | Full text (author manuscript). Supplement not in the mirror | PMC9476646 v1 (NIHMS1825236) | TDM | `874f4ebb54200df206243af444f9a8df26f88a0a4dc76525dddf437f285fe325` |
| Cruse 2012, PLoS One | Full text | PMC3503880 v1 | CC BY | `d414a030d5573ff4ce161d3b14b79ec2717e82eccfbd9399c56d0ba329c80c8d` |
| Noirhomme 2014, Neuroimage Clin | Full text | PMC4053638 v1 | CC BY-NC-ND | `f2ace50739114199f05ba0e6db81478be6bbfe08c0273d8f97efe84dc6dd64da` |
| Peterson 2015, Neuroimage Clin | Full text | PMC4375779 v1 | CC BY-NC-ND | `d7ecc8888e484687a989e33fbff1763b82a84b512385e27d36e2a3d61ffe9b77` |

Other files opened in part are listed in section 6 with their PMCIDs. Their checksums are in `work/checksums_src.txt`.

**Source.** The author manuscripts with licence code "TDM" carry this line in the text file: "License: This file is available for text mining. It may also be used consistent with the principles of fair use under the copyright law." (G11 L42, G13 L48, F14 L46, E22 L64, P2 L74). Only short passages are quoted here.

**Source: errors in the appendix that affect identification.**
- App p. 9 (Table S2) lists "Goldfine et al.15" with year 2013 and DOI 10.1016/S0140-6736(13)60125-7. Reference 15 of the appendix (App p. 20) is the 2012 letter "Bedside detection of awareness in the vegetative state. Lancet 2012;379:1701-2", a different item. I took the DOI as the intended paper.
- App p. 9 lists "Curley et al.16". Reference 16 (App p. 20) is Cunningham 2014, Neurology, on partial seizures. Curley 2018 is reference 6.
- App p. 3 (Figure S1) attributes 9 Cambridge participants and 2 plus 24 Liège participants to "Cruse 2011", 35 in all. The Cruse 2011 abstract reports 16 patients (`doi_6.json`). Not resolved.

## 2. The decision rule of each method

### 2.1 Goldfine 2011, Clin Neurophysiol (full text)

**Source.**
- Subjects: "Five healthy control (HC) volunteers with no history of neurological disease" and three patients. All eight had already shown the same imagery tasks on fMRI: "The five HCs and three PSs in this study demonstrated the capacity to generate mental imagery on the same tasks used here, via independent fMRI studies" (G11 §2.1, L83).
- Task: alternating spoken commands 15 seconds apart ("imagine yourself swimming" and "stop imagining swimming", or a house-navigation pair). "A sequence of 8 contiguous trials of the same start – stop command pair constituted a run" (G11 §2.2, L87). "Subjects performed 2 to 4 runs for each task based on time constraints and subject fatigue" (L89).
- Statistic: power spectra of 3-second snippets, 9 seconds analysed per response period (G11 §2.4, L99, and §2.7, L111). Two Group Test "with a cutoff of p≤0.05 by jackknife method", and "a difference identified by the TGT was only considered significant if it was present for all frequencies contiguously over a range greater than 2 Hz" (G11 §2.8, L117).
- Correction: "To compensate for multiple comparisons (60 frequencies per channel in 29 or 37 channels), the False Discovery Rate (FDR)" [...] "was applied to the TGT p-values determined from analyses of all runs combined" (L117).
- Positive rule: outcome measure 1 needs a significant result in one run and "at least a trend" in the same channel and band in a second run. The paper says of it: "Considered in isolation, outcome measure 1 was subject to false positive results as there was no correction for multiple comparisons" (G11 §2.9, L125). Outcome measure 2 needs at least one difference surviving FDR 0.05 with runs combined (L127). "Overall results were designated “positive” if outcome measures 1 and 2 were met, “indeterminate” when only outcome measure 1 was met, and negative otherwise" (L129).
- No template: any channel, any frequency from 4 to 24 Hz and either direction of change counts (§2.9, L123; §4.2, L191).
- Choices made after seeing data: "we used the responses of the HCs to develop outcome measures to apply to the PSs, with the explicit assumption that the HCs performed the task" and "Based on HC results (Section 3.1), we chose to use the TGT for the primary outcome measure" (L123). The abstract says: "As patterns of signal change were inconsistent between controls, we defined a positive response in patient subjects as consistent spectral changes across task performances" (L59). The analysis window was shortened "based on feedback from the HCs" (L99). One healthy dataset was discarded: "HC 5 performed both tasks, but the motor task data was discarded because the subject’s eyes were inadvertently closed in one of the two runs" (L91).
- Who made the call: the statistics are computed, but two steps are manual. "Snippets with artifact due to subject movements (as determined by review of the video) were removed" (L99). "ICA is successful in removing this artifact, though is time consuming and requires a trained investigator to select components to remove" (§4.2, L205). A keyword search of the file for "blind" and "masked" found nothing. All three patients were known in advance to have fMRI command-following.
- The authors name a non-volitional confound: "One potential limitation to interpretation of PS data is the possibility of changes in the EEG spectra due to non-volitional cortical activation from the auditory command presentation" (L197). Their answer is to skip the first second after the command and to require consistency across runs.

**Calculation.** With FDR 0.05 applied to all channel-by-frequency p-values of one task, the chance of at least one surviving difference when nothing differs is at most 0.05, provided the p-values are valid and independent or positively dependent. This is a nominal level. It rests on the jackknife p-values being valid for 3-second snippets that come three to a response period. The paper handles that dependence for its second, multivariate test only: "the shuffled datasets kept the snippets from the nine-second-response period after each command together during all shuffles" (L119). No equivalent step is described for the Two Group Test, which the paper chose as primary.

**Judgement.** The rule is flexible in where and in which direction an effect may appear, was shaped on the five healthy datasets it was then reported on, and has no template. Its false-positive rate on EEG in which no command is followed has to be measured. It cannot be read off the nominal FDR level.

### 2.2 Goldfine 2013, Lancet (full text; a reanalysis of the Cruse 2011 data)

**Source.**
- What Cruse 2011 did, as described here: a support vector machine "to differentiate EEG signals recorded while subjects were asked to imagine moving their hand, vs. their toes" (G13 L55). "the Cruse et al. methods did not take into account the possibility of slow variations across blocks, as their approach always classified pairs of neighbouring blocks" (L57). "Cruse and colleagues calculated p-values using a binomial distribution for the number of correct trials, an approach that assumes that each trial is an independent assay. We found that this assumption does not hold in the patients." (L59).
- Reanalysis rule: accuracy over all block pairs and "a permutation test that recognized the block design" (L61), then FDR across subjects, then a separate univariate spectral analysis as in Goldfine 2011 (L63).
- Result: "positive normals remained significant, but only one patient (P13) remained significant (p=0·0286; lowest possible p-value with 4 blocks)" and after FDR "normals remained significant but none of the patients were significant at p≤0·05" (L61). "None of the 16 patients had significant changes identified by this measure" (L63). In two of the three positive patients "accuracy decreased to chance (P1), or worse-than-chance (P12) as the test-block-pairs were further apart" (L57).
- The authors separate patients from healthy people: "the model of Cruse et al. generally suffices for normals, where there is minimal artifact contamination" (L65).
- Disclosure: "The authors of the Cruse et al. report receive grant support from the same James S. McDonnell Foundation grant" (L77). One of the authors of Goldfine 2013 (Noirhomme) is also first author of Noirhomme 2014 and a co-author of Lulé 2013 (author lists in `doi_2.json`, `doi_7.json`).

**Calculation.** A permutation test over 8 blocks labelled 4 and 4 has 70 labellings, so the smallest attainable p-value is of the order of 1/35 = 0.0286 (`work/chance_positives_output.txt`, section J). With that floor a single positive patient cannot pass Benjamini-Hochberg at 0.05 across 16 people: the i-th smallest p-value has to be at most 0.05 i/16, so at least 10 of the 16 would have to sit at the floor. How many people the correction covered and how many blocks each person had are in the web appendix, which was not opened.

**Judgement.** The reanalysis shows that the three patient positives of Cruse 2011 depend on the statistical model. It does not show that the three patients were unable to follow. For a participant with four blocks per condition the changed test had little or no capacity to give a positive result after correction, so its negative result is weak evidence of inability. The reanalysis was done by a group with a competing method and with knowledge of the original result.

### 2.3 Forgacs 2014, Ann Neurol (full text)

**Source.** "We used conventional electroencephalographic (EEG) measures to assess a cohort of DOC patients with and without functional MRI (fMRI)-based evidence of command following" (F14 L51). "A subset of patients had fMRI testing of command following using motor imagery paradigms (26 patients)" (L55). "All EEG was visually screened and reviewed by a fellowship-trained clinical neurophysiologist (PBF)" (L87). Four patients had fMRI evidence of command-following (L59).

**Judgement.** This paper contains no EEG test of command-following, so it has no decision rule, control or error rate of the kind asked for. Its listing under "EEG" in Table S2 does not supply one.

### 2.4 Curley 2018, Brain (abstract only)

**Source (abstract, `doi_4.json`).** "Using power spectral density analysis to detect EEG evidence of task performance (Two Group Test, P ≤ 0.05, with false discovery rate correction), we found evidence of the capacity to follow commands in 21 of 28 patients with severe brain injury and all 15 healthy individuals studied." Nine of the 21 also had fMRI evidence. "Five of nine patients with statistically indeterminate responses to one task tested showed a positive response after accounting for variations in overall background state (as visualized in the qualitative shape of the power spectrum) and grouping of trial runs with similar background state characteristics."

**Source (one later paper from the same group, opened).** Jain 2023, Brain Commun (PMC10088487 v1, L136) used "the EEG and fMRI paradigms described in Curley et al." and counted a patient as command-following if positive "during at least one visit": "16 of the 24 PS demonstrated command-following during at least one visit".

**Judgement.** The abstract describes a regrouping of runs chosen by visual inspection of the spectrum after an indeterminate result. Whether those five patients were counted as positive in the headline 21 of 28 cannot be told from the abstract. Everything else about the rule is unverified.

### 2.5 Claassen 2019, N Engl J Med (abstract only) and Egbebike 2022, Lancet Neurol (full text)

**Source (Claassen 2019 abstract, `doi_5.json`).** "Machine learning was applied to EEG recordings to detect brain activation in response to commands that patients move their hands." "A total of 16 of 104 unresponsive patients (15%) had brain activation detected by EEG at a median of 4 days after injury." The abstract gives no threshold, no healthy result and no control.

**Source (Egbebike 2022).** It identifies its "original cohort" with its reference 13, which is Claassen 2019: "CMD was found to predict 12-month functional outcome in the original cohort of 100 acutely brain injured patients" (E22 L185, reference at L321). It adds a secondary cohort of 93 (L75). The Claassen 2019 abstract gives 104 patients, Egbebike 2022 gives 100 for the same cohort. Not resolved.
- Protocol: commands "keep opening and closing your right hand" and "stop opening and closing your right hand", "(3 blocks with 8 consecutive trials each for the left and right hand, respectively)", 21 electrodes (E22 L121).
- Rule: "EEG analysis was subsequently used to identify patients with cognitive-motor dissociation (CMD) detected on at least one recording." Performance is the AUC of a linear SVM, with "significance of the AUC determined by a one-tailed permutation test (after random shuffling with 500 training and evaluation repetitions, significance set at greater than 0.5), and accounting for multiple recordings in a patient (Benjamini–Hochberg false-discovery-rate method)" (L121). The numerical significance level and the unit that was shuffled are not stated in this text.
- Blinding: "The treating physicians, patients, and their families were unaware of the results of the EEG recordings" (L111). "Neither the interviewee nor the interviewer who performed the outcome assessments were aware of the results of the EEG assessment" (L117). Whether the people who processed the EEG knew the clinical state is not stated in the opened text.
- Result: 27 of 193 patients, 16 from the original and 11 from the secondary cohort, "were diagnosed with CMD on at least one bedside EEG recording" (L155).

**Calculation.** If the per-recording p-values are valid and recordings are independent, Benjamini-Hochberg at level q across a patient's m recordings keeps the chance of at least one positive recording at or below q when the patient never follows (`work/chance_positives_output.txt`, section N). Without that correction it would be 0.098 for two recordings and 0.143 for three at q = 0.05.

**Judgement.** Of the rules I could read, this is the only one that states a correction for repeated recordings. Its protection is only as good as the permutation p-value. A label shuffle cannot remove anything that is locked to the labels but is not volition (the two spoken commands differ, and a command-locked reflex movement or artefact would also follow the labels).

### 2.6 Cruse 2011, Lancet (abstract only), with descriptions from opened papers

**Source (abstract, `doi_6.json`).** "Patients completed the task in which they were required to imagine movements of their right-hand and toes to command." "We assessed 16 patients diagnosed in the vegetative state, and 12 healthy controls. Three (19%) of 16 patients could repeatedly and reliably generate appropriate EEG responses to two distinct commands, despite being behaviourally entirely unresponsive (classification accuracy 61-78%)."

**Source (Peterson 2015, a review whose authors include Cruse and Owen, P1 L363).** Blocks were each preceded by an instruction, and "Verbal instructions were followed by a series of 15 beeps, or trials" with 25 electrodes and a linear SVM "in matched block pairs". Result: "75% of healthy participants (n = 9) and 19% of VS/UWS patients (n = 3)", with patient p-values from 0.0015 to 3 × 10^-8 (Pe15 L134). The same review describes the dispute: the original authors replied that with the reanalysis "nearly half of the participants only produced 36 permutations" and that it "returned significant findings in only 40% of healthy participant data (2 out of 5)" (L142). The review's own conclusion: "binomial distribution may bias results toward false positives. However, permutation testing may also bias results toward false negatives" (L146). It also names an artefact route: "even minor electrical activity in a patient's facial musculature may bias linear classification and lead to false positive results" (L130).

**Source (Cruse 2012, PLoS One, on the memory load of the 2011 task).** Patients had to "hold the task instructions in mind across a delay of up to 90-seconds" (C12 L72).

**Source (pooled appendix).** Table S3 lists the Cambridge and Liège EEG paradigms as "Hand (act)" and "Toes (act)", that is, active movement, where the Cruse 2011 abstract says imagined movement (App p. 11).

**Judgement.** The rule as described treats 15 trials inside one instruction block as independent and tests cross-validated accuracy against a binomial distribution. Both steps are known routes to too many positives (sections 3 and 7.4). Whether the pooled study's Cambridge and Liège EEG results used this original rule or a later one is not stated in the pooled paper.

### 2.7 Lulé 2013, Clin Neurophysiol (abstract only), with the description in Noirhomme 2014

**Source (abstract, `doi_7.json`).** "We tested a 4-choice auditory oddball EEG-BCI paradigm on 16 healthy subjects and 18 patients" [...] "Subjects were exposed to 4 training trials and 10 -12 questions." "Thirteen healthy subjects and one LIS patient were able to communicate using the BCI." "One MCS patient showed command following with the BCI while no behavioral response could be detected at bedside."

**Source (Noirhomme 2014 §2.2, L96).** Classification by stepwise linear discriminant analysis, leave-one-out, and "From the 16 patients, 3 patients obtained an accuracy above chance level following the binomial test (accuracy equal or above 50% for a theoretical chance level at 25% and 14 trials)". The three were in a minimally conscious state. The patient counts differ between the abstract (18 patients, one with command following) and this description (16 patients, three above the bound). Not resolved.

**Source (Noirhomme 2014, reanalysis of these data).** For the three patients above the bound: "Their permutation p-values were .06, .08 and .03 respectively" (§3.2, L114). The abstract of Noirhomme 2014 says: "Three out of 16 patients with disorders of consciousness had significant accuracy on binomial testing, but only one showed significant accuracy using permutation testing" (L56). After a false-discovery-rate correction across the 16 patients "no patients survived the corrected threshold" (§4, L128). The count therefore goes from 3 of 16 by the binomial bound to 1 of 16 by permutation test to 0 of 16 after correction across patients. The same paragraph adds: "The threshold may be adapted if the test is repeated or joined to results from other tests" (L128).

### 2.8 Lesenfants 2018, Clin EEG Neurosci (abstract only)

**Source (abstract, `doi_8.json`).** "Spectral entropy was computed during a gaze-independent 2-class (attention vs rest) paradigm". "Spectral entropy classification during the attention-rest paradigm showed 93% and 91% accuracy in healthy volunteers and LIS patients respectively. VS/UWS patients were at chance level." "The entropy system could detect a response to command in all healthy subjects and LIS patients, while none of the VS/UWS patients showed a response to command using this system." The statistic that turns accuracy into "a response" is not in the abstract.

### 2.9 Edlow 2017, Brain (abstract only)

**Source (abstract, `doi_9.json`).** 16 patients and "16 matched healthy subjects". "Cognitive motor dissociation was identified in four patients, including three whose behavioural diagnosis suggested a vegetative state." In healthy subjects "responses to language and music were more frequently observed than responses to motor imagery (87.5-100% versus 68.8-75.0%)". The abstract does not say which figure is EEG and gives no decision rule. It also says: "6-month outcomes were not associated with early functional magnetic resonance imaging and electroencephalography responses for the entire cohort."

### 2.10 The pooled study's own description of the EEG rules

**Source.** "fMRI and EEG data processing and interpretation procedures were automated to minimize bias associated with subjective discrimination of positive from negative responses." "EEG analysis utilized either a comparison of power spectral density at each channel (corrected for multiple comparisons) or a machine learning algorithm. Trained study staff who were masked to the participants’ behavioral assessment conducted EEG artifact rejection." (P1 L145). "CRS-R examiners were blind to fMRI and EEG assessment results" (P1 L143). Sites "followed local, previously published, validated procedures for acquiring, analyzing, and interpreting these data" (P1 L145).

**Judgement.** The word "validated" here rests on the healthy-volunteer results of section 4. The pooled paper cites no negative control.

## 3. Negative controls

A nominal significance level is what the rule claims. A measured false-positive rate is the share of positives in a condition where following is impossible or not asked. The table keeps them apart.

| Method (pooled sites) | Nominal level | Measured where following was impossible or not asked | Simulated on random data |
|---|---|---|---|
| Spectral Two Group Test with FDR, Goldfine 2011 and Curley 2018 (Weill Cornell) | p ≤ 0.05 per frequency, FDR 0.05 over channels and frequencies, plus consistency across runs (G11 L117 to L129) | None reported in Goldfine 2011 (full text). Curley 2018 not opened, none in abstract. Searched, none found | None found |
| SVM with permutation test and Benjamini-Hochberg, Claassen 2019 and Egbebike 2022 (Columbia, Paris) | Not stated numerically in opened text (E22 L121) | None reported in Egbebike 2022 main text. Claassen 2019 not opened. Searched, none found | None found |
| SVM with binomial test, Cruse 2011 (Cambridge, Liège) | 0.05 by binomial test (G13 L59) | Not opened. A healthy not-following contrast is said to exist (C12 L74, citing its reference 9, which is Cruse 2011), n and result not seen | 7 to 13% for binomial tests on cross-validated accuracy (N14 Tables 1 and 2). Assumptions shown to fail in the patient data (G13 L57 to L59) |
| Modified Cambridge method, Cruse 2012 (not listed in Table S2) | 0.025 per comparison, two comparisons (C12 L114) | 0 of 6 healthy people, 0 of 12 comparisons, when "instructed simply to mind-wander rather than to follow the commands" (C12 L96, L157, Table 2) | None |
| Auditory P3 interface, Lulé 2013 (Liège) | 0.05 by binomial bound (N14 L96, L114) | None in abstract | 8% for this design (N14 L114) |
| Spectral entropy, Lesenfants 2018 (Liège) | Not in abstract | None in abstract. 0 of 10 VS/UWS patients is not a control with known truth | None found |
| EEG part of Edlow 2017 (Mass. General) | Not in abstract | Not opened | None found |

**Source, in detail.**
- Cruse 2012, PLoS One, states the logic of a not-following control: "In order to estimate the likelihood of false positives, previous studies have contrasted the results of healthy individuals who listen to the task instructions and are asked to follow the commands, with those same individuals who listen to the instructions and are asked to not follow the commands [9], [19]" (C12 L74). Reference 9 there is Cruse 2011 and reference 19 is a 2007 reply in Science by Owen and colleagues (C12 L210, L220). In the 2012 study itself: "no healthy controls returned significant classification in any comparison (median 57%, range 52–63%)" (L157) and "no significant clusters of ERD or ERS were observed when the same participants were instructed to mind-wander and not to follow the commands" (L136). That study used a different design from Cruse 2011: instructions "presented in a pseudorandom order so that no more than three instructions of the same type were presented consecutively" (L94), a naive Bayes classifier and "a familywise randomization test with 1000 repetitions" (L114).
- Noirhomme 2014 simulated 10,000 random datasets per setting. With leave-one-out cross-validation the binomial test called 8%, 10% and 9% positive at a nominal 0.05 for 100, 50 and 30 trials. With ten-times-repeated 10-fold it was 7%, with 5-fold 4 to 5%, with 2-fold 0 to 1%. The permutation test gave 4 to 5% throughout (N14 Table 1). With a linear SVM, leave-one-out, 100 trials and 40 features the binomial test called 13% positive (N14 Table 2). Text: "More than 8% of the accuracy values from random data were above the binomial accuracy lower bound at p < .05" (L108). For the Lulé 2013 design: "The binomial significant level at p < .05 (50%) was too wide for the LOO CV (8% of the data above the limit)" (L114).
- Goldfine 2013 has no condition without commands. It tests the assumptions of the Cruse 2011 model on the patient recordings and finds them violated (G13 Table, L81 to L86).
- Höller 2013, PLoS One (PMC3839976 v1, L253), a different group and method, treated uncorrected patient positives as false: "in 14 patients and 20 features there were 5 above-chance accuracies before an FDR-correction was applied". This is not a control with known truth.
- A keyword search for a not-following, sham or negative-control condition (pattern and hits in `work/keyword_search_controls.txt`) found such a condition in Cruse 2012 only. It found none in the full texts of Goldfine 2011, Goldfine 2013, Forgacs 2014, Egbebike 2022, Jain 2023 (Brain Commun), Rosenfelder 2023 (Front Comput Neurosci), Kim 2022 (Neurol Clin Pract), Fló 2025 (BMC Med), Rohaut 2019 (Crit Care), Curley 2022 (Cortex), Höller 2013 (PLoS One), Gibson 2014 (Front Hum Neurosci), Laigaard 2026 (Eur J Neurol) and Claassen 2024 (Neurocrit Care). A keyword search can miss a control described in other words.

**Calculation.** A clean control of 6 people cannot exclude a per-person rate below 0.39, and 12 comparisons cannot exclude a per-comparison rate below 0.22, by the one-sided exact binomial limit at the 0.05 level. A control would need about 50 people to exclude rates above 0.06 and about 100 to exclude rates above 0.03 (`work/chance_positives_output.txt`, section H).

**Calculation (illustration, not a measurement of any published method).** `work/block_dependence_sim.py` simulates a block design in outline like the one described for Cruse 2011 (15 trials per block, alternating instruction blocks, classifier tested on one held-out pair of neighbouring blocks, accuracy tested against a binomial distribution) with no true difference between conditions. Gaussian features, 20 features, a nearest-class-mean classifier and the sizes of the block offset are my assumptions. Results over 2000 null datasets per setting (`work/block_dependence_sim_output.txt`):

| Block pairs | Offset shared by a block, in trial SDs | Binomial test, share called positive | Whole-block permutation test, share called positive |
|---|---|---|---|
| 4 | 0.0 | 0.084 | 0.000 |
| 4 | 0.2 | 0.125 | 0.000 |
| 4 | 0.5 | 0.226 | 0.000 |
| 4 | 1.0 | 0.321 | 0.000 |
| 6 | 0.0 | 0.089 | 0.027 |
| 6 | 0.2 | 0.128 | 0.032 |
| 6 | 0.5 | 0.231 | 0.034 |
| 6 | 1.0 | 0.337 | 0.033 |

With independent trials the binomial test is already at 8 to 9% because of cross-validation, which agrees with Noirhomme 2014. A shared offset per block of 0.2 to 1.0 trial standard deviations moves it to between 12% and 34%. The whole-block permutation test stays at or below nominal, and with four block pairs it cannot reach 0.05 at all (smallest attainable p is 1/16), which illustrates the loss of sensitivity that the original authors objected to.

**Judgement.** For none of the methods is there a measured false-positive rate from a condition with known truth that is large enough to bound the rate near its nominal level. For the binomial family there is strong indirect evidence from simulation that the rate exceeds nominal even on random data, and evidence from two reanalyses that the assumptions fail in patient recordings. The size of the excess in patient recordings was not measured. For the spectral method and the permutation-based classifier method there is no evidence either way.

## 4. The mirror number: healthy volunteers who did follow the command

| Method paper | Healthy tested | Positive | Not positive | Locator |
|---|---|---|---|---|
| Goldfine 2011 | 5 (motor task 4 analysable, navigation 5) | 5 | 0 | G11 §3.1, L155: all "met the criteria for outcome measure 1 (consistent differences by the TGT across runs) and outcome measure 2". One had only 3% of results surviving FDR (L147) |
| Curley 2018 | 15 | 15 | 0 | abstract |
| Egbebike 2022 (method of Claassen 2019) | 15 recorded ("10 and 5", E22 L113) | 14 ("all 14", E22 L155) | 0 or 1 | The two counts differ in the source. Not resolved |
| Cruse 2011 | 12 | 9 | 3 | Pe15 L110 and L134. The abstract gives 12 controls and no result |
| Cruse 2011 data under the Goldfine 2013 reanalysis | 5 (per the original authors' reply as quoted) | 2 | 3 | Pe15 L142. G13 L61 says only "positive normals remained significant" |
| Cruse 2012 (modified method) | 6 | 5 | 1 | C12 L157 |
| Lulé 2013 | 16 | 13 "able to communicate" | 3 | abstract |
| Lesenfants 2018 | 20 | 20 | 0 | abstract |
| Edlow 2017 | 16 | 68.8 to 75.0%, that is 11 or 12 of 16 by my arithmetic | 4 or 5 | abstract. Range covers fMRI and EEG |

**Source (pooled study).** "across these studies, which included 5 - 16 healthy participants, 70-100% demonstrated responses to command on task-based fMRI or EEG" (P1 L145). The studies cited for EEG are Edlow 2017, Claassen 2019, Goldfine 2011 and Cruse 2011 (P1 L341, L342, L355, L356).

**Source, related healthy-volunteer studies of other implementations.** Rosenfelder 2023, Front Comput Neurosci (PMC10169631 v1, L284): 8 healthy people, motor imagery against rest, significance "based on p-values from the single-subject binomial tests", 71 to 100% positive with SVM depending on preprocessing. Kim 2022, Neurol Clin Pract (PMC9647802 v1, L195): 80% of typically developing children positive in a single session, in a paediatric study that uses the Two Group Test with a different positive rule (L127). Henriques 2016, Clin EEG Neurosci (abstract only, `src/epmc/core_henriques2016.json`): 20 healthy volunteers, the protocol design of "two recent mental imagery studies" reproduced, and "The lack of robustness in the results advises for further search of alternative protocols".

**Judgement.** The healthy results establish that the tests can detect a cooperating healthy person most of the time. In Goldfine 2011 the rule was developed on the same five people it is reported on, so 5 of 5 is not an independent estimate. None of these numbers bears on the false-positive rate.

## 5. Repeated testing

### 5.1 What each method paper does with runs, tasks and sessions

| Paper | Runs or trials | Tasks | Sessions | Rule that combines them | Error rate stated per |
|---|---|---|---|---|---|
| Goldfine 2011 | 2 to 4 runs per task (patients up to 6), 8 trials per run (G11 L87, L89, L167) | 1 or 2 | Healthy one session. Patients "variably spaced over one to two days of an inpatient visit" (L91), two visits for two patients | Within a task and visit: both outcome measures. Across tasks and visits: each reported separately, no correction described | Task and visit (FDR over channels and frequencies only) |
| Curley 2018 | Not in abstract | More than one, inferred from the abstract's "one task tested" | Not in abstract | Not in abstract. Jain 2023 (L136): positive "during at least one visit" | Not in abstract |
| Egbebike 2022 (Claassen 2019 method) | 3 blocks of 8 trials per hand (E22 L121) | 1 | Median 1 recording, interquartile range 1 to 2, in the original cohort of 100. Median 2, interquartile range 1 to 3, in the secondary cohort and in the combined cohort (E22 Table 1, L255) | "at least one recording", Benjamini-Hochberg across recordings (L121) | Person, if the correction is as described |
| Cruse 2011 | Blocks of 15 trials (Pe15 L134) | Hand and toe, classified against each other (G13 L55) | Not in abstract | Not in what was opened | Person, by binomial test (G13 L59). The correction across people was added by Goldfine 2013 (L61) |
| Cruse 2012 | 5 blocks of 36 trials (C12 L94) | 2 comparisons | 1 | Positive in "at least one comparison" at 0.05/2 each (L114, L157) | Person |
| Lulé 2013 | 4 training trials and 10 to 12 questions (abstract) | 1 | Not stated | Not in abstract | Person, binomial (N14 L96) |
| Lesenfants 2018, Edlow 2017 | Not in abstract | | | | |

**Source, other rules that count the best of several tests.** Kim 2022, Neurol Clin Pract (a paediatric study that uses the same Two Group Test): "We considered a participant to have a positive MCF-EEG response if either the left-hand or right-hand p value was equal to or less than 0.05" (PMC9647802 v1, L127). Laigaard 2026, Eur J Neurol, an individual-participant meta-analysis: "In studies with serial testing, patients were counted only once, that is, at the time CMD was identified" (PMC13428172 v1, L132).

**Calculation.** A rule of "either of two tests at 0.05" has a nominal per-person rate of 0.098 if the two tests are independent. In Goldfine 2011 a patient with two tasks at two visits had four task-and-visit results, which gives 0.185 for at least one positive at 0.05 each if independent (`work/chance_positives_output.txt`, section B).

### 5.2 Every retest result found

**Source.**
- Goldfine 2011, patient 2: three runs at visit 1, positive. Six runs at visit 2: "As such, we designated this subject’s response on visit 2 to be indeterminate" (G11 L167), "despite an improved behavioral exam (emergence from MCS), we measured an indeterminate response" (L177).
- Goldfine 2011, patient 3, motor and navigation tasks at two visits: "The findings on both tasks at both visits were indeterminate" (L171). This patient followed commands at the bedside and on fMRI (L201).
- Goldfine 2011, patient 1: one visit only (L163).
- The authors on what "indeterminate" means: "we simply could not determine whether the changes were merely a statistical artifact from the multiple comparisons, or in fact reflected these fluctuations" (L129). They ask for more: "a larger group of patients will need to be assessed at multiple time points" and "a larger pool of healthy control subject data is required" (L209).
- Egbebike 2022: "the total number of auditory EEG recordings (2 [1,4] vs 1 [1,3]), did not differ between patients with and without CMD" (E22 L155). No count of patients positive on one recording and negative on another is given in the main text. The limitations call for "further larger observational studies" "to clearly define the reproducibility of this measure" (L201).
- Curley 2018 abstract: no retest numbers. The regrouping of runs (section 2.4) is a within-patient reanalysis, not a retest.
- No retest result for Cruse 2011, Lulé 2013, Lesenfants 2018 or Edlow 2017 in what was opened.
- Claassen 2024, Neurocrit Care (gap analysis, PMC12517403 v1, L159): "future studies should investigate the need for serial assessments".

**Judgement.** The retest evidence for these methods amounts to two patients in one paper. One was positive and then indeterminate. The other was indeterminate on both tasks at both visits. Both were known to follow commands by other means. No study was found that retested EEG-positive patients without bedside command-following and reported how many were positive again. Searched (query 11 in section 6), none found among what was opened.

## 6. One hop and the search

### 6.1 One hop on the validation references

| Paper | What its validation rests on | What I could open one step on |
|---|---|---|
| Pooled study, claim that the task design "minimizes spurious responses on fMRI28 and EEG.29,30" (P1 L153) | Reference 29 is Bokil 2007, J Neurosci Methods. Reference 30 is Noirhomme 2017, Neuroimage (P1 L360, L361) | Abstracts only (`src/epmc/core_bokil2007.json`, `core_noirhomme2017.json`). Bokil 2007 derives a test for equality of two spectra with a jackknife variance and applies it "to simulated and real data". Noirhomme 2017 is a review whose abstract says "most studies struggle with the difficulty of establishing a reliable behavioral assessment and fluctuations in the patient's levels of arousal". Neither abstract reports a false-positive rate for a site's method |
| Pooled study, "70-100%" of healthy people positive | Edlow 2017, Claassen 2019, Goldfine 2011, Cruse 2011 | See section 4. The Claassen 2019 abstract has no healthy result |
| Goldfine 2011 | Its own 5 healthy people, the fMRI results of Bardin 2011, Brain, in the same 8 people (G11 L83), and Bokil 2007 for the test (L117) | Bardin 2011 not opened |
| Egbebike 2022 | "reported previously" in its reference 13, which is Claassen 2019 (E22 L121, L321) | Abstract only |
| Cruse 2011 | Its 12 healthy controls and, per Cruse 2012, a not-following contrast | Not opened. Cruse 2012, Neurology (abstract only, `core_cruse2012neurology.json`): 5 of 23 minimally conscious patients positive, 5 of 15 traumatic against 0 of 8 non-traumatic |
| Lulé 2013 | Healthy group in the same paper | Noirhomme 2014 (full text) |
| Lesenfants 2018 | Healthy and locked-in groups in the same paper | Nothing further. 21 citing records (query 10), none testing its false-positive rate by title |
| Edlow 2017 | 16 healthy subjects in the same paper | Curley 2022, Cortex (PMC9759728 v1, L92) notes that in this protocol "five rest blocks were intended to be interspersed within a previously published 2-h battery of task- and stimulus-based EEG paradigms", so command-free EEG from the same sessions exists |

Published comments on the method papers, from the Europe PMC records: Cruse 2011 has six linked comments (PMIDs 22078856, 22559892, 22559893, 23351798, 23351802, 23351803). Of these I opened only 23351802, which is Goldfine 2013. The 2012 letter (22559892) and the authors' reply to the reanalysis (23351803) have no abstract in Europe PMC (`core_goldfine2012.json`, `core_cruse_reply.json`) and no open full text. Curley 2018 has one linked commentary (29701789), Claassen 2019 three (31242367, 31514975, 32752881), Lulé 2013 one (22902247), Edlow 2017 one (29050402). None of these was opened.

### 6.2 Europe PMC searches

All searches used `https://www.ebi.ac.uk/europepmc/webservices/rest/search`. The log is `work/queries.log` and the raw results are `src/epmc/q_*.json` and `src/epmc/cites_cruse_oa.json`. Every hit of every query was returned and its title screened. I then opened the full text of the items whose titles suggested a measured false-positive rate, a healthy-volunteer result, a retest or a reanalysis, and read their methods, results and limitations. I did not open every hit.

| # | Query | Hits |
|---|---|---|
| 1 | `CITES:22078855_MED AND (false positive OR permutation OR "healthy") AND OPEN_ACCESS:y` (citing Cruse 2011) | 88 |
| 2 | `CITES:31242361_MED AND ("false positive" OR "false positives" OR "false-positive" OR "specificity") AND ("healthy" OR "volunteers" OR "controls") AND OPEN_ACCESS:y` (citing Claassen 2019) | 69 |
| 3 | `("cognitive motor dissociation" OR "covert command following" OR "covert awareness" OR "covert consciousness") AND EEG AND ("false positive rate" OR "false-positive rate" OR "false positives" OR "false alarm") AND ("resting" OR "sham" OR "no instruction" OR "uninstructed" OR "anesthesia" OR "anaesthesia" OR "sedated" OR "shuffled") AND OPEN_ACCESS:y` | 50 |
| 4 | `CITES:23351802_MED AND OPEN_ACCESS:y` (citing Goldfine 2013) | 25 |
| 5 | `CITES:29562312_MED AND OPEN_ACCESS:y` (citing Curley 2018) | 48 |
| 6 | `CITES:21514214_MED AND OPEN_ACCESS:y` (citing Goldfine 2011) | 73 |
| 7 | `("two group test" OR "two-group test") AND (EEG OR electroencephalography) AND ("command following" OR "command-following" OR "motor imagery") AND ("brain injury" OR "disorders of consciousness")` | 5 |
| 8 | `CITES:29050383_MED AND OPEN_ACCESS:y AND (EEG AND "motor imagery") AND ("healthy" AND ("false positive" OR "false positives" OR "permutation" OR "specificity"))` (citing Edlow 2017) | 28 |
| 9 | `CITES:22920562_MED AND OPEN_ACCESS:y AND ("healthy" AND ("false positive" OR "false positives" OR "permutation" OR "chance level"))` (citing Lulé 2013) | 25 |
| 10 | `CITES:27821482_MED` (citing Lesenfants 2018) | 21 |
| 11 | `("disorders of consciousness" OR "vegetative state" OR "unresponsive wakefulness") AND EEG AND ("command following" OR "command-following" OR "motor imagery") AND ("test-retest" OR "retest" OR "repeated sessions" OR "multiple sessions" OR "reproducibility across sessions" OR "session-to-session") AND OPEN_ACCESS:y AND (PUB_TYPE:"research-article" OR PUB_TYPE:"Journal Article") NOT PUB_TYPE:"Review"` | 42 |
| 12 to 17 | Single-record lookups for the authors' reply (PMID 23351803), the 2012 letter (22559892), Henriques 2016, Cruse 2012 Neurology (22377810), Bokil 2007 (16945422), Noirhomme 2017 (26690804) | 1 each |

Opened from these searches and read in the relevant parts (full text unless marked): Cruse 2012 PLoS One, Noirhomme 2014, Peterson 2015, Höller 2013 PLoS One (PMC3839976), Rosenfelder 2023 (PMC10169631), Egbebike 2022, Jain 2023 (PMC10088487), Curley 2022 (PMC9759728), Rohaut 2019 Crit Care (PMC6408788), Fló 2025 BMC Med (PMC11803995), Laigaard 2026 (PMC13428172), Kim 2022 (PMC9647802), Claassen 2024 (PMC12517403). Opened by keyword search only: Gibson 2014, Front Hum Neurosci (PMC4244609). Downloaded and not read, so nothing is said about their content: PMC6753948, PMC5992287, PMC4357326, PMC7822274, PMC4264500, PMC4051659, PMC9208423.

**What the search found, by the same standard for support and for criticism.**
- In support of the methods: high positive rates in cooperating healthy people in every method paper and in two further healthy-volunteer studies (section 4). One clean not-following control, 0 of 6, for the modified Cambridge method. A prognostic association in the Claassen 2019 abstract: "7 of 16 patients (44%) with brain activation and 12 of 84 patients (14%) without brain activation had a GOS-E level of 4 or higher", odds ratio 4.6 as reported (Fisher exact p = 0.012 by my calculation from those counts, `work/chance_positives_output.txt`, section R). Egbebike 2022 extends it: "patients with CMD recover earlier after acute brain injury and to a larger degree than those without CMD" (E22 L203). A difference by cause of injury in the Cruse 2012 Neurology abstract: "Etiology had a significant impact on the ability to successfully complete this task", 5 of 15 traumatic against 0 of 8 non-traumatic (Fisher exact p = 0.12 by my calculation from those counts). The Cruse 2011 abstract reports no such relation for its cohort: "We noted no significant relation between patients' clinical histories (age, time since injury, cause, and behavioural score) and their ability to follow commands." Its counts by cause are "two (20%) of the five traumatic and one (9%) of the 11 non-traumatic patients" (as printed in the abstract record, `doi_6.json`. Two of five is 40%. Fisher exact p = 0.21 by my calculation from the counts).
- Against: the two reanalyses and the simulations of section 3. A healthy-volunteer replication reporting lack of robustness (Henriques 2016, abstract only). A meta-analysis noting "lack of blinding" in the index tests (Laigaard 2026, L264).
- Searched, none found: a measured false-positive rate from command-free, sham-labelled, sedated or not-following recordings for the Cornell spectral method, the Columbia and Paris method, the Massachusetts General EEG method or the Liège entropy method. A test-retest study of any of the nine methods in patients without bedside command-following.
- Not searched: PubMed directly, preprint servers other than through Europe PMC, publisher sites, institutional repositories, trial registries, conference abstracts. One preprint hit (Europe PMC id PPR105542) was not opened.

## 7. What this implies for the pooled study

### 7.1 Inputs taken from the pooled study

**Source: design and counts per site.** N and positives are for participants without observable command-following and are positives on fMRI or EEG (App p. 15, Table S7). The appendix gives no EEG-only positives per site. Paradigms and electrodes are from App p. 11 (Table S3). Overlap with earlier papers is from App p. 3 (Figure S1).

| Site | N | Positive on fMRI or EEG | EEG paradigms listed | Electrodes | fMRI paradigms listed | Earlier publication of the same participants (all participants, any behavioural state) |
|---|---|---|---|---|---|---|
| Weill Cornell | 22 | 10 (45%) | 2: Tennis (img), Swim (img) | 37 | Yes | Of 49: 1 unpublished, 2 in Goldfine 2011, 1 in Bardin 2011, 17 in Forgacs 2014, 19 in Curley 2018, 10 in Jain 2023 (these sum to 50) |
| Columbia | 39 | 6 (15%) | 1: Hand (act) | 21 | None | Of 39: 11 unpublished, 27 in Egbebike 2022, 1 in Franzova 2023 |
| Mass. General | 15 | 5 (33%) | 1: Hand (img) | 19 | Yes | Of 27: 15 "published in Edlow et al 2016" (appendix reference 1 is Edlow 2017, Brain) |
| Cambridge | 70 | 26 (37%) | 2: Hand (act), Toes (act) | 25 of 129 | Yes | Of 100: 39 unpublished, 9 "in Cruse et al 2011", 7 in Cruse 2012 (the Neurology paper, appendix reference 12), 29 in Monti 2010, 16 in Luppi 2021 |
| Liège | 52 | 12 (23%) | 4: Hand (act), Toes (act), Counting targets, Attending to color | 25 of 129 | Yes | Of 84: 19 unpublished, 2 plus 24 "in Cruse 2011", 18 in Monti 2010, 21 in Stender 2014. No participant is attributed to Lulé 2013 or Lesenfants 2018 |
| Paris | 43 | 1 (2%) | 1: Hand (act) | 250 | None | Of 54: all unpublished |

**Source: EEG results pooled over sites.** Without observable command-following: 180 had EEG, 28 positive (App p. 16, Table S8, and p. 18, Table S10c). Of these, 101 had EEG only, 13 positive (P1 L281, Table 2), and 79 had both EEG and fMRI (P1 Table 2; App p. 19, Table S11b: EEG-positive 10 + 5 = 15). With observable command-following: 80 had EEG, 23 positive and 57 negative (App p. 18, Table S10c). Table S9 (App p. 17) prints "33 (41%)" positive and "57 (71%)" negative in the same column, which sum to 90. The value 23 agrees with Table S11c (9 + 6 = 15) plus the 8 EEG-only positives of main Table 3 (P1 L313), so I used 23.

**Source: every statement on repeated assessments.**
1. "If participants were tested across multiple days with either fMRI or EEG, we included only the best performance on the first day in our analyses." (P1 L147). Version 2: "our analyses included only the best response on the first day" (P2 L113).
2. "When multiple EEG assessments were available, we analyzed the first assessment. EEG analytic approaches varied (see Table S2)" (App p. 11, Table S3 note c). The same for fMRI in note b.
3. "Although participants were evaluated with CRS-R, fMRI, and EEG a variable number of times, for consistency, we analyzed the best performance from each modality and are unable to determine the number of assessments that were excluded due to poor performance." (P1 L179). Version 2: "we analyzed the best score on the CRS-R and the best response on each imaging technique" and "we are unable to determine the number of assessments that were excluded" (P2 L157).
4. The database held "number of task-based fMRI and/or EEG sessions attempted, and number of task-based fMRI and/or EEG sessions with a positive or negative result" (P1 L147).
5. Definition of a positive person: "a positive response to at least one task-based fMRI and/or EEG paradigm" (P1 L151).
6. "Serial CRS-R, fMRI, and EEG assessments may improve detection of cognitive motor dissociation" (P1 L179).
7. Site differences: "participating sites used heterogeneous strategies to acquire, analyze, and interpret data, leading to differences in the number, type, and ordering of the tasks" (P1 L179).

**Judgement.** Statements 1, 2 and 3 are not the same rule. A rule of "first assessment" fixes one session per person. A rule of "best performance on the first day" allows a choice among sessions or paradigms within a day. A rule of "best performance from each modality" with an unknown number excluded allows a choice among all sessions. The paper does not say which was applied at which site. Statement 4 shows that the counts needed to settle this were collected.

**Source: the pooled study's stance on specificity.** "we interpret positive fMRI and EEG results in participants without observable response to commands [...] as specific for cognitive motor dissociation, but at a potential cost of sensitivity" (P1 L153). The techniques "are intentionally designed to minimize the potential for a false positive result" (P1 L177). "Agreement between cognitive motor dissociation detected by fMRI versus EEG was low" (P1 L179).

### 7.2 Derivation

Script: `work/chance_positives.py`. Output: `work/chance_positives_output.txt`. Nothing is fitted.

Assumptions, stated in full.
- A1. α is the probability that one test (one paradigm, analysed once, in one session) is called positive when no response is possible.
- A2. A person receives T = k × m tests: k paradigms per session and m sessions that enter the choice.
- A3. Rule "any": the person is positive if at least one of the T tests is positive. This is the pooled definition (statement 5) combined with "best performance" (statements 1 and 3).
- A4. If the T tests are independent, P(person positive by chance) = 1 − (1 − α)^T. Without independence the value lies between α (tests perfectly dependent) and min(1, Tα).
- A5. Rule "replicate": positive only if at least r of T tests are positive. For r = 2 this gives 0.0025 at T = 2 and 0.014 at T = 4 for α = 0.05.
- A6. With valid p-values, Benjamini-Hochberg at level q across a person's T tests keeps P(any positive) at or below q when all T are null.
- A7. Columbia and Paris list no fMRI paradigm, so all their participants are taken as EEG-tested (39 + 43 = 82). The other 98 EEG-tested participants (180 − 82) are spread over the four remaining sites in a way the appendix does not give, so expectations for the pooled EEG count are given as a range from "as many as possible at sites with few tests" to "as many as possible at sites with many tests".
- A8. Table S3 lists paradigms, not statistical tests. As Goldfine 2013 describes it, the Cruse 2011 classifier separates hand from toe, which is one test. Two readings are therefore computed: (i) every listed paradigm is a separate test, k = 2, 1, 1, 2, 4, 1; (ii) hand and toe are one test, k = 2, 1, 1, 1, 3, 1.

### 7.3 Results of the derivation

**Calculation: chance of a person being positive for T independent tests under the "any" rule** (output section B).

| α per test | T = 1 | T = 2 | T = 3 | T = 4 | T = 8 |
|---|---|---|---|---|---|
| 0.02 | 0.020 | 0.040 | 0.059 | 0.078 | 0.149 |
| 0.05 | 0.050 | 0.098 | 0.143 | 0.185 | 0.337 |
| 0.08 | 0.080 | 0.154 | 0.221 | 0.284 | 0.487 |
| 0.10 | 0.100 | 0.190 | 0.271 | 0.344 | 0.570 |
| 0.13 | 0.130 | 0.243 | 0.341 | 0.427 | 0.672 |

**Calculation: expected chance positives per site, reading (i), independent tests, rule "any"** (output section C). N is everyone without command-following at the site. At the four sites that also ran fMRI an unknown part of N had no EEG, so those rows are upper limits for EEG. The observed column is positives on fMRI or EEG, the only per-site count published.

| Site | N | k | Observed (fMRI or EEG) | m = 1, α = 0.05 | m = 1, α = 0.08 | m = 1, α = 0.13 | m = 2, α = 0.05 | m = 3, α = 0.05 |
|---|---|---|---|---|---|---|---|---|
| Weill Cornell | 22 | 2 | 10 | 2.1 | 3.4 | 5.3 | 4.1 | 5.8 |
| Columbia | 39 | 1 | 6 | 2.0 | 3.1 | 5.1 | 3.8 | 5.6 |
| Mass. General | 15 | 1 | 5 | 0.8 | 1.2 | 2.0 | 1.5 | 2.1 |
| Cambridge | 70 | 2 | 26 | 6.8 | 10.8 | 17.0 | 13.0 | 18.5 |
| Liège | 52 | 4 | 12 | 9.6 | 14.7 | 22.2 | 17.5 | 23.9 |
| Paris | 43 | 1 | 1 | 2.2 | 3.4 | 5.6 | 4.2 | 6.1 |

**Calculation: expected chance EEG positives among the 180 EEG-tested, against 28 observed** (output section L).

| α per test | Reading (i), m = 1 | Reading (i), m = 2 | Reading (i), m = 3 | Reading (ii), m = 1 | Reading (ii), m = 2 | Reading (ii), m = 3 |
|---|---|---|---|---|---|---|
| 0.02 | 5.2 to 7.5 | 10.3 to 14.6 | 15.2 to 21.3 | 3.9 to 6.0 | 7.6 to 11.8 | 11.3 to 17.4 |
| 0.04 | 10.4 to 14.7 | 20.1 to 27.8 | 29.2 to 39.6 | 7.7 to 12.0 | 15.1 to 22.9 | 22.1 to 33.0 |
| 0.05 | 12.9 to 18.2 | 24.9 to 34.0 | 35.8 to 47.8 | 9.6 to 14.9 | 18.7 to 28.2 | 27.3 to 40.2 |
| 0.08 | 20.5 to 28.4 | 38.4 to 51.0 | 54.1 to 69.1 | 15.4 to 23.4 | 29.3 to 43.0 | 42.1 to 59.6 |
| 0.10 | 25.5 to 34.8 | 47.0 to 61.0 | 65.2 to 81.1 | 19.2 to 28.9 | 36.2 to 52.1 | 51.3 to 70.9 |
| 0.13 | 32.8 to 44.1 | 59.0 to 74.5 | 80.1 to 96.3 | 24.9 to 36.9 | 46.2 to 64.6 | 64.4 to 85.8 |

**Calculation: break-even rate, the per-test α at which chance alone reproduces the observed proportion** (output section D).

| Group | Observed | T = 1 | T = 2 | T = 3 | T = 4 | T = 8 |
|---|---|---|---|---|---|---|
| Pooled EEG, no command-following | 28/180 | 0.156 | 0.081 | 0.055 | 0.041 | 0.021 |
| Pooled EEG-only | 13/101 | 0.129 | 0.067 | 0.045 | 0.034 | 0.017 |
| Columbia | 6/39 | 0.154 | 0.080 | 0.054 | 0.041 | 0.021 |
| Paris | 1/43 | 0.023 | 0.012 | 0.008 | 0.006 | 0.003 |

**Calculation: the pooled count against a single per-person chance rate P** (output section L). P(X ≥ 28 of 180) is below 0.0001 at P = 0.05, 0.009 at P = 0.098, 0.091 at P = 0.12, 0.35 at P = 0.143 and 0.54 at P = 0.156.

**Calculation: the two EEG-only sites** (output sections E, K, Q). Columbia 6 of 39 and Paris 1 of 43 cite the same method paper and differ (Fisher exact two-sided p = 0.049, odds ratio 7.6). Together they give 7 of 82 (8.5%). The other four sites give 21 of 98 EEG-tested (21.4%), of which 6 of 19 with EEG only and 15 of 79 with fMRI as well (p = 0.022 for 7 of 82 against 21 of 98). For Columbia with one valid test per person at 0.05 the expected count is 2.0 and P(X ≥ 6) = 0.012. At a per-person rate of 0.10 it is 0.19. For Paris the expected count at 0.05 is 2.1 and P(X ≤ 1) = 0.36. The one-sided exact limits at the 0.05 level for the per-person positive rate are at most 0.106 for Paris and at least 0.069 for Columbia.

**Calculation: EEG positivity with and without bedside command-following** (output section G). 23 of 80 (0.29) against 28 of 180 (0.16): odds ratio 2.19, Fisher exact two-sided p = 0.018. EEG was negative in 57 of 80 (0.71) people who do follow commands.

**Calculation: how many of the 28 would be chance positives, as a function of the per-person chance rate** (output section O). Model: a fraction π of the 180 can follow as well as the 80 bedside followers and are positive at their rate S = 23/80. The rest are positive at the per-person chance rate P. Then 28/180 = πS + (1 − π)P. Assumptions: the same S in both groups, the same P for everyone.

| Per-person chance rate P | Implied π | Chance positives among the 28 | Other positives |
|---|---|---|---|
| 0.02 | 0.51 | 1.8 | 26.2 |
| 0.05 | 0.44 | 5.0 | 23.0 |
| 0.08 | 0.36 | 9.2 | 18.8 |
| 0.10 | 0.30 | 12.7 | 15.3 |
| 0.13 | 0.16 | 19.6 | 8.4 |
| 0.156 | 0.00 | 28.0 | 0.0 |

**Calculation: agreement between EEG and fMRI in the same people** (output sections F and P). Table S11b, N = 79 without command-following: 26 fMRI-positive, 15 EEG-positive, 5 positive on both, 4.94 expected if independent, odds ratio 1.02, Fisher p = 1.00. P(EEG+ | fMRI+) = 5/26 = 0.19 and P(EEG+ | fMRI−) = 10/53 = 0.19. Table S11c, N = 43 with command-following: 6 positive on both, 5.58 expected, odds ratio 1.20. The source reports kappa 0.02 and 0.04 (App p. 19). Under the two-class model with tests independent given the class and chance rates of 0.05, the expected number positive on both is 5.4 to 6.3 if sensitivities are those seen in bedside followers (EEG 23/80, fMRI 26/75), and 7.9 to 13.3 if sensitivities are 0.70.

### 7.4 Putting in the measured rates

| Rate per test | Where it comes from | Applies to which pooled sites | Expected chance EEG positives of 180, one session, reading (i) | Same, two sessions under "best" |
|---|---|---|---|---|
| 0.05 | Nominal level, not a measurement | All, by assumption | 12.9 to 18.2 | 24.9 to 34.0 |
| 0.04 | Permutation test on random data, simulated (N14 Tables 1 and 3) | Columbia and Paris if their permutation test is valid on patient EEG. Not measured there | 10.4 to 14.7 | 20.1 to 27.8 |
| 0.07 to 0.10 | Binomial test on cross-validated accuracy, random data, simulated (N14 Table 1) | Cambridge and Liège if the Cruse 2011 and Lulé 2013 rules were used as published. Not stated in the pooled paper | 18.0 to 34.8 | 34.0 to 61.0 |
| 0.13 | Binomial test, linear SVM, leave-one-out, 40 features, simulated (N14 Table 2) | As above | 32.8 to 44.1 | 59.0 to 74.5 |
| 0 of 6 people | Healthy told not to follow, modified Cambridge method (C12) | No pooled site cites this method | Rates up to 0.39 per person not excluded | |
| At most 0.106 per person | Paris cohort itself, 1 of 43 (my calculation, output section Q) | Paris pipeline only | | |

Applying one rate to all 180 is a simplification. The simulated binomial rates belong to Cambridge and Liège only, and the other sites have no rate at all.

**No measured rate exists, or none could be opened, for:** the spectral Two Group Test with FDR (Weill Cornell: Goldfine 2011 opened and has none, Curley 2018 not opened). The SVM with permutation test (Columbia and Paris: Claassen 2019 not opened, Egbebike 2022 main text has none). The EEG method of Edlow 2017 (Mass. General: not opened). The entropy method of Lesenfants 2018 (Liège: abstract only). For Cruse 2011 (Cambridge, Liège) a not-following healthy contrast is said to exist and could not be opened. For Lulé 2013 (Liège) only a simulation exists.

### 7.5 What follows and what does not

**Calculation.** The claim that positives are "specific" needs the per-person chance rate P to be small against 28/180 = 0.156. P is set by three things the pooled paper does not report: the true per-test rate of each site's method on patient EEG, the number of paradigms tested as separate tests, and the number of sessions among which the "best" was chosen. At the nominal 0.05 with one session, chance accounts for roughly a third to two thirds of the 28 (10 to 18 expected). At 0.08 with one session the expected chance count is 15 to 28, at 0.10 it is 19 to 35, and with two sessions at 0.05 it is 19 to 34, so each of these ranges includes the observed 28.

**Judgement.**
1. The data are compatible with most of the 28 EEG positives being non-chance and with most of them being chance. Which holds depends on a quantity that none of the opened sources measured. This is a statement about what the evidence can support. It does not say the positives are false.
2. The difference between bedside followers and non-followers (0.29 against 0.16) is real evidence that the EEG tests respond to something related to command-following ability. It is moderate in strength. It also bounds the test: even in people who certainly can follow, the EEG is negative in 71%. The gap between their positive rate (0.29) and the per-person chance rates computed in section 7.3 (0.05 to 0.19 for one to four tests at 0.05) is small.
3. The absence of any association between EEG and fMRI positivity in the same people does not discriminate between chance and a real but low-sensitivity signal. Both predict about 5 to 6 double positives where 5 were seen. It does speak against the two tests detecting the same stable ability with the sensitivity seen in healthy volunteers, which would predict roughly 8 to 13.
4. Paris supplies the only upper bound on a per-person chance rate from within the pooled data (at most about 0.11 for that pipeline, which used 250 electrodes and a 0.5 to 20 Hz band). It cannot be carried over to the other sites, whose methods differ. That Columbia and Paris differ under the same method reference shows that "same reference" does not mean same behaviour of the test.
5. The site with the most EEG paradigms (Liège, four) does not have the highest positive proportion, and the two sites with one paradigm and no fMRI have the lowest. With six sites that differ in case mix, modality and method this pattern is weak evidence in either direction.
6. Participants of the cohorts whose positives were disputed in the reanalyses were pooled (Figure S1 lists participants from Cruse 2011 at Cambridge and Liège). Whether the disputed positives are among the pooled EEG positives cannot be determined from the paper.

## 8. Rival explanations

Each row gives the prediction for three observations: (a) negative controls, (b) a retest of EEG-positive patients, (c) agreement between EEG and another method in the same person.

| Explanation | (a) Negative controls | (b) Retest of the positives | (c) Agreement across methods | What the opened evidence says |
|---|---|---|---|---|
| R1. Covert command-following | Sham labels on command-free EEG: at or below nominal. Healthy told not to follow: at or below nominal | Positive again at about the test's sensitivity: about 8 of 28 if sensitivity is as in bedside followers, about 20 or more if as in healthy people | Positive association, small if sensitivity is low (5.4 to 6.3 double positives of 79), large if high (8 to 13) | Supported by followers against non-followers (p = 0.018) and by the outcome association in the Claassen 2019 abstract. The observed 5 double positives fit only the low-sensitivity version |
| R2. Chance positives from many valid tests (paradigms, sessions, "best performance", "at least one") | Per test: nominal. Per person, after the site's real repeat rule: close to the observed positive rate | Positive again at the base rate: about 4 of 28 | None: 4.94 double positives | Not excluded. Needs T of about 3 at 0.05. The paper cannot say how many assessments were excluded. Does not by itself explain the follower difference or the outcome association |
| R3. Invalid p-values from dependence between trials or from cross-validation | Sham labels on patients' own EEG with the real block structure: above nominal. In healthy people: near nominal (G13 L65) | Above base rate only where the artefact or drift recurs | None | Shown for the binomial family by simulation (7 to 13%) and in the Cruse 2011 and Lulé 2013 patient data. Not examined for the spectral or permutation methods |
| R4. Non-volitional response to the commands themselves (the "start" and "stop" commands differ in words and meaning) | Sham labels on command-free EEG: nominal, so that control cannot see it. Healthy told not to follow, or patients under sedation hearing the commands: positives above nominal | Repeatable in the same people | Tracks preserved auditory and language responses more than motor imagery on fMRI | Named as a limitation by Goldfine 2011 (L197). The 0 of 6 in Cruse 2012 speaks against it for that design, weakly. Edlow 2017 abstract: responses to language and music were more frequent than responses to motor imagery |
| R5. Command-locked movement or muscle artefact, mostly at "act" sites | Sham labels: nominal. Healthy told not to follow: nominal | Repeatable in the same people. Visible on video or EMG | No relation to imagery fMRI. Relation to subtle bedside movement | Named by Peterson 2015 (L130) and by Goldfine 2013 for the Cruse data. Four of six sites list "act" paradigms (App p. 11). If the movement is a real attempt to obey, this is R6 |
| R6. Bedside misclassification or fluctuation: the person can follow, and the CRS-R within 7 days missed it | Nominal | Positive again at about the sensitivity. Bedside following appears soon after | Weak | Claassen 2019 abstract: 8 of 16 EEG-positive against 23 of 88 EEG-negative patients followed commands before discharge (odds ratio 2.8, Fisher p = 0.075, my calculation). The pooled CRS-R was "within seven days" of the test (P1 L147) |
| R7. Analytic flexibility (rule tuned on the reported data, regrouping of runs, manual artefact steps, an "indeterminate" class) | A frozen pipeline run blind: nominal. The pipeline as practised: higher | Low | None | Goldfine 2011 developed its rule on its own healthy data. Curley 2018 abstract describes regrouping after indeterminate results. The pooled study says processing was "automated" and artefact rejection masked (P1 L145) |
| R8. A state marker: better preserved EEG or arousal makes the EEG react to any structured stimulation and also predicts recovery, without volition | Sham labels: nominal. Healthy told not to follow: can be positive (overlaps R4) | Repeatable | Relation to resting EEG organisation and to outcome, not to task fMRI | Forgacs 2014: the four fMRI-positive patients all had well organised EEG (F14 L59). Outcome association in the Claassen 2019 abstract fits R1, R6 and R8 alike |

**Calculation for row (b)** (output section M). With 28 positives retested once, chance at the base rate predicts 4.4 positive again and ability at the sensitivity seen in bedside followers predicts 8.0. These two are close: P(X ≥ 8) is 0.059 under the first and P(X ≤ 4) is 0.063 under the second. A single retest of 28 people separates R1 from R2 only weakly unless sensitivity in true followers is much higher than 0.29.

**Judgement: the single most informative observation that existing recordings could supply.** Run each site's unchanged pipeline, including its artefact handling and its rule for combining paradigms and sessions, on command-free EEG from the same patients with sham command labels at the real task timing, and report positives per test and per person. Such recordings are documented for one site: the Massachusetts General protocol interleaved rest blocks with the tasks (Curley 2022, L92). For the other sites I found no statement on whether command-free EEG from the same sessions was kept. This one number is the missing α of section 7 measured where it matters, in injured brains with their artefacts and drift. It separates R2, R3 and R7 (which predict a per-person sham rate near the observed 16%) from R1, R4, R5, R6 and R8 (which predict a rate near nominal). It cannot separate R1 from R4, R5 or R8. For that the informative recordings are healthy people who hear the commands and are told not to follow, which Cruse 2012 says exist for Cruse 2011 and which exist for Cruse 2012.

Second, and already in the pooled database: the per-participant numbers of EEG sessions attempted, positive and negative (P1 L147). They give T for every person, show whether "first" or "best" was applied, and give the repeat-positive count among people tested more than once.

## 9. Not verified

Could not be opened, with what was tried:
- **Curley 2018, Brain, full text and supplement.** Mirror listing for `PMC5917770.` returned 0 keys. Europe PMC `fullTextXML` (three attempts) and `supplementaryFiles` (one attempt) returned HTTP 500 or 503 each time (see section 10). Everything said about it comes from its abstract.
- **Edlow 2017, Brain, full text and supplement.** Same two routes, same results for `PMC6059097`. Its EEG method, threshold, per-modality healthy result and any control are unverified.
- **Claassen 2019, N Engl J Med, full text and supplement.** No PMCID. Its method is taken from Egbebike 2022, which may differ in detail from the 2019 paper.
- **Cruse 2011, Lancet, full text and web appendix.** No PMCID. The not-following healthy control that Cruse 2012 attributes to it, the number of sessions, and the exact cross-validation were not seen.
- **Lulé 2013, Clin Neurophysiol** and **Lesenfants 2018, Clin EEG Neurosci**, full text. No PMCID.
- **Goldfine 2013 web appendix** (methods, per-subject table, figures) and the **authors' reply** (PMID 23351803) and the **2012 letter** (PMID 22559892). The reply is known to me only through quotations in Peterson 2015.
- **Goldfine 2011 supplementary material** (Table S1, Appendix A, Figures S1 to S11) and the **Egbebike 2022 supplement**.
- **Bardin 2011 (Brain), Bokil 2007 and Noirhomme 2017 full texts, Henriques 2016 full text, Cruse 2012 Neurology full text.** Abstracts only for the last four, nothing for Bardin 2011.

Could not be resolved or reproduced:
- Whether the pooled study used the first EEG assessment or the best one, at any site.
- How many EEG sessions each participant had, and how many EEG-tested participants each of the four mixed sites contributed.
- EEG-only positives per site, except for Columbia and Paris (inferred from the absence of fMRI paradigms in Table S3).
- Which statistical rule produced the Cambridge and Liège EEG results in the pooled data.
- Whether listed paradigms were separate statistical tests (assumption A8).
- The discrepancy between 15 healthy volunteers recorded and "all 14" positive in Egbebike 2022, between 18 and 16 patients for Lulé 2013, between 33 and 23 EEG-positive bedside followers in appendix Tables S9 and S10c, and between the 16 patients of Cruse 2011 and the 35 participants attributed to it in Figure S1.
- Whether "positive normals remained significant" (Goldfine 2013) and "2 out of 5" healthy significant (reply as quoted in Peterson 2015) describe the same analysis.
- No published analysis was reproduced from data. No recordings were available. The simulation in `work/block_dependence_sim.py` is an illustration under my own assumptions and measures nothing about any published method.
- The two-class model of section 7.3 assumes one sensitivity and one chance rate for everyone. It is a device for showing dependence on P and is not an estimate.
- Search results were screened by title. Hits not opened may contain relevant results.

## 10. Tools and access

- **Used.** `curl` through the preconfigured proxy. The Europe PMC REST search at `www.ebi.ac.uk` (abstracts, citation searches, single-record lookups). The PMC open-data mirror at `pmc-oa-opendata.s3.amazonaws.com` (listing and download of text, XML, metadata, the pooled PDF and its appendix). `pdftotext` 24.02.0 for the appendix. Python 3.13 run with `-I`, with numpy 2.5.3 and scipy 1.18.1, for `work/chance_positives.py`, `work/block_dependence_sim.py`, `work/verify_quotes.py` and `work/show_epmc.py`. Shell helpers `work/mirror_ls.sh`, `work/mirror_get.sh`, `work/epmc_search.sh`. `grep` for the keyword search saved in `work/keyword_search_controls.txt`. Checksums of the work files are in `work/checksums_work.txt`.
- **Unavailable.** The Europe PMC full-text routes `.../rest/<PMCID>/fullTextXML` and `.../rest/<PMCID>/supplementaryFiles` failed on every attempt on 2026-12-19, at about 07:28 to 07:30, 17:58 and 18:13 UTC, with HTTP 503 ("Service Temporarily Unavailable") or HTTP 500 (an HTML page titled "Error: 500", or a JSON body with "Internal Server Error" for PMC5917770). They failed equally for PMC4375779, PMC7617195 and PMC3162107, which are available from the mirror, so the failures say nothing about whether Curley 2018 or Edlow 2017 are served there. Saved responses: `src/epmc/ft_*.xml`, `ft2_*.xml`, `ft3_*.xml`, `supp_*.bin`.
- **Not attempted, as instructed.** Article pages at `europepmc.org`, `pmc.ncbi.nlm.nih.gov` and `www.sciencedirect.com`, and publisher sites. No paywall, login, bot check or reservation was worked around. No change to network, permission or environment settings was requested.
- **Not used.** Web search engines, preprint servers, PubMed.
- **Files.** Downloads are under `src/`, each PMCID in its own directory. Scripts and outputs are under `work/`. Nothing outside this directory was created or changed.
- **Interruption.** The run was interrupted once and resumed. After the interruption every quotation in this report was checked again against the downloaded files (`work/verify_quotes.py`), both scripts' outputs were read again, and `work/chance_positives.py` was extended and rerun (sections L to R of its output).
