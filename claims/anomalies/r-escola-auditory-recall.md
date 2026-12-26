---
id: r-escola-auditory-recall
kind: record
question: q-anomalies-nde
statement: Escolà-Gascón and colleagues report that 142 cardiac arrest survivors who reported near-death experiences, out of 677 survivors of 2,418 arrests at 13 hospitals and clinics that took part anonymously, took a recognition test of ten sounds, five of which the paper says had been played from 120 seconds into the arrest, and that mean scores were 6.68 and 6.00 in two groups whose sounds were selected by an entangled quantum circuit and 4.94 in a group whose sounds were selected without entanglement (F = 15.198, p < 0.001).
evidence:
  - source: escola2026
    locator: Europe PMC full text XML of PMC13556340, opened 2026-12-26. Materials and methods, "Inclusion-exclusion criteria" (last two paragraphs), "Double-blinded sampling controls" (first paragraph), "Characteristics and conditions of experimental group A", "Characteristics and conditions of control groups B and C". Results, Table 3, rows "Sounds identification", and its footnote a. Supplemental Document S1, Figure A1.
    quote: "Following this extensive screening process, a final cohort of 142 patients was assembled: 47 in experimental group A, 49 in control group B, and 46 in control group C"
created: {session: 20261226-f9e023, by: sina, date: 2026-12-26}
revisions:
  - {session: 20261226-f9e023, by: sina, date: 2026-12-26, note: "After a failed fresh-context check. Added the section that states the sites' anonymity to the locator, wrote 'hospitals and clinics' as the source does, and attributed the count of five played sounds to the paper, whose Methods also say 'up to 5'."}
checks:
  - type: source-verified
    result: fail
    of: s2e151994d
    session: 20261226-f9e023
    by: sina
    date: '2026-12-26'
    fresh_context: true
    note: 'Fresh-context subagent opened the Europe PMC full text XML of PMC13556340, the MEDLINE record for PMID 42719279 and Document S1 of the supplement, with Figure A1 read from a rendered page. Every number matches: 13 institutions, 2,418 arrests, 677 survivors, 142 in groups of 47, 49 and 46, 120 s, means 6.68, 6.00 and 4.94, F 15.198, p below 0.001; quote verbatim. Fail on the locator: ''anonymous'' is stated only in ''Double-blinded sampling controls'' (first paragraph), which the locator does not name. Also: the Methods say ''up to 5'' sounds where the statement says five. No retraction, correction or citing paper found on Europe PMC or Crossref; PubPeer not queried.'
---

This record and the extraction fields below follow the plan in `log/20261226-f9e023.md`, which was committed before the source was opened. The fixed search found this paper (query 2). The agent did not know of it beforehand.

**What the source reports.** [Escolà-Gascón and colleagues](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13556340/fullTextXML), The Innovation, first published 25 March 2026:

| Field | Value as the source gives it |
|---|---|
| Setting | "13 hospitals and clinics in Spain and the United Kingdom—all of which chose to collaborate anonymously", "all of which were operated by Catholic religious orders". Figure A1 of the supplement shows boxes marked "N= 6 UK" and "N= 8 SPA" with hospital icons feeding the count of arrests. The figure does not say what N counts. Read as centres, that is 14. |
| Dates | Not reported. |
| Target | "up to 5 different environmental sounds" played "in 20-s intervals" through a speaker connected to a laptop in the room, starting 120 seconds into the arrest. The description of the test and the footnote to Table 3 say five of the ten test sounds had been played. Group A: natural sounds such as waves, rain, wind, fire and birdsong. Groups B and C: new melodies made for the study with the tools Magenta Studio and Pixabay. |
| How chosen | For each of ten candidate sounds a qubit measurement decided whether it was played. Groups A and B used a circuit with entangled qubits (EM1) and group C a circuit without entanglement (CM1), run on an IBM quantum computer. |
| Who knew the target | The authors state that patients and the authors were blind to group, and that a research assistant at each hospital managed the blinding. The paper does not say who gave the recognition test or whether that person knew which sounds had been played. The sounds were played aloud in the room. |
| Events and survivors | 15,000 to 15,300 patients at high risk monitored, 2,418 arrests with resuscitation, 677 survivors. |
| Entry criteria | Age 45 to 65, intensive care stay of at least 3 days, arrest lasting 120 to 360 seconds, survival with judgement intact, consent given while at risk. |
| Who was tested | "If the patient survived the CA and reported having had some form of NDE", the patient completed the scale and the recognition test. Figure A1 labels the 142 as "142 reported NDEs". Results for the other 535 survivors are not reported. |
| Assignment | "Random assignment was carried out on a 1:1:1 basis prior to the patient entering CA." The analysed groups are those who then had a long arrest, survived and reported an experience. |
| Timing of the test | "following the patient's recovery". No interval is given. |
| Scoring and chance | The patient heard ten sounds, five of which had been played, and said which they had perceived. One point per correct item, range 0 to 10. The paper gives 1.58 as the standard deviation expected by chance. |
| Result | Group A 6.68 (SD 1.353, n 47). Group B 6.00 (SD 1.581, n 49). Group C 4.94 (SD 1.665, n 46). The authors conclude that groups A and B scored above chance and group C did not. |
| Exclusions | Patients with a neurodegenerative or terminal illness or in palliative care were excluded at entry. If the patient was resuscitated within 120 seconds the procedure was cancelled. If the patient died or entered an irreversible coma the data were discarded. No counts are given for either. |
| Ethics | "favorable evaluations from the institutional ethics committees of the universities affiliated with the authors and were further reviewed and approved by the two corresponding authors". No hospital committee or approval number is named. |
| Registration | None stated. A search of the full text for a trial registry or a registration number found none. |
| Data | "available from the first corresponding author upon reasonable request". |
| Funding | Two NIH NINDS grants and Spanish ministry grants through one author. Sampling "supported by the international research consultancy CIE Consulting". |
| Overlap | None stated. The paper presents itself as an independent test of the findings of Parnia and colleagues. |

**How it differs from the visual target studies.** The target was a sound in the room. The paper describes a speaker and says nothing about the patient's ears. This session infers that staff present could hear the sounds and that the design does not exclude ordinary hearing during resuscitation. The paper's claim does not rest on that. It rests on the contrast between group B and group C, which heard the same kind of melody and differed only in the circuit that chose which melodies to play. The authors write that "The sounds presented during CA resuscitation were conventional acoustic stimuli, devoid of any quantum encoding."

**What follows from the paper's own numbers, by argument.** If the group C mean is at the chance value, then in that group hearing the sounds during the arrest, by any route, left no measurable recognition. Groups A and B together are 96 people.

**Judgement of this session, to be tested by others.** The same standard applies here as to the null studies above.
- The analysed sample is conditioned on events after assignment: a long arrest, survival and a reported experience. The paper gives no count of patients assigned to each group, so the comparison cannot be read as randomised without the missing flow.
- No registration, no dates, anonymous sites and data on request make the report hard to audit. An ethics statement that names the authors as approvers is unusual.
- The claimed effect depends on how the playlist was generated and not on what was played. No ordinary mechanism and no proposed physical mechanism connects the two. That is a reason to ask for the raw data and a replication. It is not a reason to discard the report.
- The text's count of centres (13) and the natural reading of the figure (14) disagree. The Methods say "up to 5" sounds were played and elsewhere that five were.
- Europe PMC listed no comment, correction or citing paper on 2026-12-26. No independent replication was searched for beyond the plan's queries.

**Exact documents needed.** The per-patient scores with the list of sounds played and the answers given; the allocation log with times; the protocol as approved by a named committee; the number assigned, treated, deceased and interviewed in each group.
