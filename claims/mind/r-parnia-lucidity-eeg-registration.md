---
id: r-parnia-lucidity-eeg-registration
kind: record
question: q-mind-physicalism-lucidity
statement: The ClinicalTrials.gov record NCT05234866, “Paradoxical Lucidity in Severe End-Stage Dementia” (sponsor NYU Langone Health, principal investigator Sam Parnia), first submitted on 2022-01-31, describes an observational, prospective cohort study whose first phase assesses symptom diaries and real-time video EEG monitoring. As returned on 2026-12-31 it is recruiting and has no results posted. None of its nine primary outcomes is a measurement of EEG activity. Its two secondary outcomes concern the average number of changes in EEG rhythm, one of them “during PL”, each over “Baseline, up to Day 7”.
evidence:
  - source: nct05234866
    locator: ClinicalTrials.gov public API, version 2, the study record as JSON, opened 2026-12-31, when derivedSection gave versionHolder 2026-12-29. In protocolSection, identificationModule for the number and the title, sponsorCollaboratorsModule for the sponsor, contactsLocationsModule (overallOfficials) for the principal investigator, statusModule for studyFirstSubmitDate and overallStatus, designModule for studyType and designInfo, descriptionModule (briefSummary) for the diaries and the video EEG monitoring, and outcomesModule for the nine primaryOutcomes and the two secondaryOutcomes with their timeFrame. The field hasResults, at the top level, is false.
    quote: Phase II - Average number of changes in EEG rhythm during PL
created: {session: 20261231-438ee6, by: founder, date: 2026-12-31}
checks:
  - type: source-verified
    result: pass
    of: sec183185b
    session: 20261231-438ee6
    by: founder
    date: '2026-12-31'
    fresh_context: true
    note: 'Fact-checker subagent with a fresh context, given the checker brief and the record id and no word on what to expect. Opened https://clinicaltrials.gov/api/v2/studies/NCT05234866 on 2026-12-31 (HTTP 200, the study record as JSON, versionHolder 2026-12-29, the same bytes with a named client and with curl''s default client). Matched field by field: nctId; briefTitle and officialTitle; leadSponsor ''NYU Langone Health''; overallOfficials[0] ''Sam Parnia, MD, PhD'' with role PRINCIPAL_INVESTIGATOR; studyFirstSubmitDate 2022-01-31; overallStatus RECRUITING; studyType OBSERVATIONAL with observationalModel COHORT and timePerspective PROSPECTIVE; hasResults false, with no resultsSection; nine primaryOutcomes, each with timeFrame ''up to Day 7'', of which four mention the video EEG device or monitoring and none measures EEG activity; two secondaryOutcomes, each with timeFrame ''Baseline, up to Day 7''. The quote is the whole of secondaryOutcomes[1].measure, compared as a string. The locator is correct and complete. One remark on the statement, which the checker did not count as a contradiction: ''assesses symptom diaries and real-time video EEG monitoring'' shortens the summary''s ''assess the safety and feasibility of using'' them. The change history at /api/int/studies/NCT05234866/history answered 403 and was not opened. What happened next: no later version than the one posted 2026-07-10, no results posted, no publication linked in the register, and nothing for the number in PubMed or in the full text of Europe PMC. The checker also listed seven points in the body, which is not part of the verdict.'
---

This is a registration. It says what the sponsor declared that it plans to do. It reports no observation. Everything below is from the register's record as its public API returned it on 2026-12-31, except where another document is named.

**Which version.** The API returns the present version only. That version was last submitted on 2026-07-08 and posted on 2026-07-10, with the status verified in July 2026. The first version was posted on 2022-02-10. The register's change history was asked for and refused (HTTP 403), so it is not established here whether the outcomes below are the ones registered in 2022 or were changed later.

**Design as registered.** Observational, cohort, prospective, with a non-probability sample. Two groups are named, “Phase I (Feasibility Study)” and “Phase II (Prospective Study)”. The start date is 2022-06-02, marked actual. The estimated primary completion date is 2027-03-31 and the estimated completion date is 2027-05-31. One location is listed, NYU Langone Health in New York. The National Institute on Aging is listed as collaborator. The study population has three parts: adults diagnosed with advanced dementia, hospice workers and other healthcare providers, and family, friends and caregivers. The summary says Phase I collects data “through an online survey and focus groups” and assesses “the safety and feasibility of using symptom diaries (also known as daily trackers or journals) and real-time video EEG monitoring (vEEG)”, and that after a review “the PI will decide whether to move onto the Phase II”. One stated aim is “identifying the potential electro cortical biomarkers of PL in advanced dementia”. The estimated enrollment of 520 is not divided between patients, providers and caregivers.

**Who can enter.** Age over 18. Advanced dementia by a score of 7 on the Global Deterioration Scale or under 30% on the Palliative Performance Scale. Accepted for hospice care under the Medicare guidelines. “No longer being provided with nutrition or fluids”. “Anuria (dry diaper) or less than 200cc urine (almost dry diaper) in any 24-hour period”. One primary outcome speaks of patients “identified by hospice staff with a life expectancy </= 7 days”. Read here: the recording is aimed at the last days of life.

**Primary outcomes, as registered.** Each has the time frame “up to Day 7”. They count reports of distress or discomfort, families interested, consents, days to death, diaries returned, and the setting up and duration of video EEG monitoring.

1. “Phase I and II - Number of self-reports of patient distress/discomfort in relation to symptom diary use and recording of potential episodes of paradoxical lucidity (PL) using mobile devices”
2. “Phase I - Number of self-reports of informants' distress or discomfort due to the presence of the video EEG device.”
3. “Phase I - Number of families who express interest in the study and contact the research team”
4. “Phase I - Number of successful informed consents obtained from family members/legally authorized health care proxies”
5. “Phase I - Number of days taken for patients to die after being identified by hospice staff with a life expectancy </= 7 days”
6. “Phase I - Number of diary reports completed and returned to research staff”
7. “Phase I - Time taken to establish video EEG monitoring in homes or nursing homes”
8. “Phase I - Total number of instances in which video EEG monitoring was successfully initiated”
9. “Phase I - Average number of days for which video EEG monitoring was completed”

**Secondary outcomes, as registered.** Two, and no others: “Phase II - Change in average number of changes in EEG rhythm” and “Phase II - Average number of changes in EEG rhythm during PL”, each with the time frame “Baseline, up to Day 7”.

**What the registration does not say.** It does not define a change in EEG rhythm. It names no comparison beyond the word “Change” and the time frame “Baseline, up to Day 7”. It does not say how an episode is to be identified, whether the people who read the EEG will know when an episode was reported, or whether the measure will first be shown to follow a person's ordinary better and worse periods. It lists no publication.

**Results.** None is posted in the register. A full-text search of Europe PMC for the registration number on 2026-12-31 returned nothing. A search of Europe PMC on the same day for the phrases “paradoxical lucidity”, “terminal lucidity”, “lucid episode” or “lucid episodes” in title or abstract, together with EEG, electroencephal*, neurophysiolog*, biomarker* or neuroimaging, returned three items, the same three that session 20261230-d91075 found: a 2026 preprint with a model, a 2025 scoping review and a paper on lucid dreaming. Their abstracts were not read in this session. No published recording during an episode was found.

**Whether [the poster abstract](r-tollock-lucidity-caregiver-logs.md) reports this study.** Not established. For it: the sponsor is the same, the principal investigator is the abstract's last author, a contact named in the registration (Natalia Leontovich) is its second author, both use diaries or logs kept by caregivers, and both call the study prospective. Against it: the abstract names three services where the registration lists one location, and the abstract's criteria are moderate or severe dementia with a life expectancy under 12 months, where the registration requires the most severe grade, hospice care, no nutrition or fluids and almost no urine. The abstract cites no registration number and mentions no EEG. A page of the sponsor's laboratory, opened on 2026-12-31 (med.nyu.edu, Parnia Lab, “Consciousness at End of Life: Paradoxical Lucidity”), describes “a five-year study” of periods of mental clarity in people with severe dementia near the end of life. It names no registration, no EEG and no result.

**Other registered studies.** A search of the same register on 2026-12-31 through its API (`query.term`) gave this study alone for “paradoxical lucidity”, for “terminal lucidity” and for “lucidity AND dementia”. “lucid episode” and “lucid episodes” each gave one unrelated study of diabetes treatment (NCT05103306). “lucidity” alone gave eight: this one and seven on lucid dreaming, hypoglycaemia or diabetes. No other register was searched.

**What it bears on.** A judgment made here. The registration shows that a recording of brain activity around episodes has been planned since 2022, in people in their last days, and that the register holds no result at the end of 2026. As registered, the EEG outcomes are secondary and undefined, and nothing registered matches the conditions [the question](../../questions/q-mind-physicalism-lucidity.md) sets for an answer: a rule for episodes fixed in advance, coders who do not know which segments were flagged, and a measure checked in each person. A plan is not evidence for or against any account of the episodes.

**Grading.** A registration by the investigators themselves. The principal investigator is also an author of the cardiac arrest studies recorded under [another question](../../questions/q-anomalies-nde.md).
