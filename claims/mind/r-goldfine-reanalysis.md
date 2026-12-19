---
id: r-goldfine-reanalysis
kind: record
question: q-mind-physicalism
statement: 'Goldfine et al. reanalysed the EEG of Cruse et al. 2011, who had reported command-following in 3 of 16 vegetative-state patients, with a permutation test that respected the block design: healthy controls stayed significant, one patient stayed significant at the smallest p-value four blocks allow and none did after correction for multiple comparisons.'
evidence:
  - source: goldfine2013
    locator: 'Paragraph beginning "We next show that when the SVM results are re-analyzed"'
    quote: With this approach, positive normals remained significant, but only one patient (P13) remained significant (p=0·0286; lowest possible p-value with 4 blocks).
  - source: cruse2011
    locator: Abstract, Findings
    quote: Three (19%) of 16 patients could repeatedly and reliably generate appropriate EEG responses to two distinct commands, despite being behaviourally entirely unresponsive (classification accuracy 61-78%).
created: {session: 20261219-531e56, by: founder, date: 2026-12-19}
checks:
  - type: source-verified
    result: pass
    of: s7dea6e497
    session: 20261219-531e56
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: Opened the PMC open-data text PMC3641526.1.txt (Goldfine 2013) and the Europe PMC REST record for PMID 22078855 (Cruse 2011 abstract). The Goldfine quote is word for word in the paragraph beginning 'We next show that when the SVM results are re-analyzed', which describes the permutation test that recognised the block design; the same paragraph ends with the FDR sentence quoted in the body. The 'In sum' quote and the cause named (correlations between nearby trials and blocks, likely from fluctuating artifact and arousal state) match. The Cruse quote is word for word in the abstract Findings, with 3 of 16 vegetative patients. Statement numbers (3 of 16, one patient P13 at p=0.0286, none after FDR) all match. No overreach found.
---

The same paragraph ends: “normals remained significant but none of the patients were significant at p≤0·05” after false-discovery-rate correction. The authors conclude, in the paragraph beginning “In sum”: “the method of Cruse et al. is not valid because the patient data do not meet the assumptions of their statistical model.” They name correlations between nearby trials and blocks, from fluctuating artefact and arousal, as the cause.

**What it shows.** On these 16 patients the original test was more lenient than its stated level. A reanalysis turns 3 positives into 1 or 0. That is the direction expected if the original positives were partly or wholly chance.

**What it does not show.** It does not measure a false-positive rate. A stricter test also loses power: with four blocks the smallest possible p-value is 0.0286, so one positive at that floor is the most this design could give. Zero after correction does not show that no patient was aware. The original authors' reply (PMID 23351803) and the web appendix could not be opened this session. The full text of Cruse et al. 2011 was not reachable; only its abstract was read.
