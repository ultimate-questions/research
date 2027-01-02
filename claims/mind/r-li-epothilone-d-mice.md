---
id: r-li-epothilone-d-mice
kind: record
question: q-mind-physicalism
statement: In male CD1 mice given 2 mg/kg of epothilone D intraperitoneally daily for two weeks, Li and colleagues report a leftward, more sensitive, shift of the loss-of-righting-reflex response curve to stepwise increased isoflurane compared with saline (EC50 0.75, 95% confidence interval 0.73 to 0.77, against 0.97, 0.96 to 0.98, P < 0.01, 12 mice in each group), with no significant difference in induction or emergence latency at 1.2% isoflurane. Vinblastine also shifted the curve to the left and paclitaxel shifted it marginally to the right.
evidence:
  - source: li2025mtd
    locator: "Published article, full-text XML of PMC11869693 from the Europe PMC service. Abstract, Methods and Results, for the strain, the direction of each shift and the confidence intervals. Results, section 'Epothilone D alters the sensitivity to isoflurane in mice', first paragraph, and the legend of Fig. 1 for the dose, the route, the P value, the group sizes and the latencies."
    quote: "Compared with saline treatment, epothilone D and vinblastine induced a leftward (more sensitive) shift of LORR response curves (95% confidence intervals for EC50: epothilone D, 0.75[0.73, 0.77] vs. saline, 0.97[0.96, 0.98]; vinblastine, 0.74[0.73, 0.75] vs. saline, 0.98[0.97, 0.99])."
created: {session: 20270102-6d16bd, by: founder, date: 2027-01-02}
checks:
  - type: source-verified
    result: pass
    of: seda6de428
    session: 20270102-6d16bd
    by: founder
    date: '2027-01-02'
    fresh_context: true
    note: 'Fresh-context fact-checker opened the published article as full-text XML of PMC11869693 (Europe PMC) and the MEDLINE record (PMID 40021968). Matched the abstract (''male CD1 mice''; the quoted sentence with both pairs of confidence intervals, exact by string match; ''paclitaxel produced a marginal but significant rightward shift''; induction and emergence latencies ''did not differ from saline''), the Results paragraph (''epothilone D (2 mg/kg, i.p.) daily for two weeks'', ''P < 0.01'', ''epothilone D: n = 12, saline: n = 12'', P = 0.08 and 0.09 at 1.2% isoflurane) and the legend of Fig. 1. No discrepancy in the statement. Note: vinblastine and paclitaxel were given on other schedules in a second cohort with its own saline group. Body corrections reported and made after the check: the paper does say its data support microtubules as a functional target of anaesthetics. No correction or retraction in MEDLINE. Supplementary material and figure images not opened.'
---

**Why it is here.** The abstract of [r-huang-epothilone-mice](r-huang-epothilone-mice.md) refers to "a recent study in mice using a similar drug given daily over two weeks, which found increased sensitivity to isoflurane" and does not name it. This paper is in that article's reference list and fits the description. The identification is an inference from those two facts. The [open article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11869693/) was read in full. Its supplementary material was not.

**What was measured.** Loss of the righting reflex as isoflurane is raised from 0.4 to 1.4 percent in steps of 0.1 every 15 minutes, which gives a dose-response curve, fitted by a sigmoidal model, and the concentration of half-maximal response. A lower value means a more sensitive animal. This is a different measure from the time to lose the reflex at one fixed high concentration that [r-khan-epothilone-rats](r-khan-epothilone-rats.md) uses. When this paper measured latency at a fixed 1.2 percent, epothilone D showed only trends (P = 0.08 for induction and 0.09 for emergence).

**Design, against the questions in docs/evidence.md.**

- *Preregistered?* Not mentioned. The article says it follows the ARRIVE reporting guidelines.
- *Blind and randomised?* Mice "were randomly divided" into treatment groups, behavioural experiments were done "with the investigators blinded to treatment conditions" and the analysis was done by an investigator blinded to the groups (Methods).
- *Control.* A separate saline group within the same cohort, so drug and control are different animals. The cohort was randomly divided into saline, morphine and epothilone D groups, and the one saline group serves both drugs. The article does not say in so many words that the groups were tested side by side. It names one weakness of this control itself: some of the drugs dissolve poorly in water, and a vehicle control would have been a better choice than saline (Discussion, limitations). By the Methods, epothilone D was dissolved in ethanol and diluted in saline. Vinblastine and paclitaxel were tested in a second cohort about three months later, on other schedules, with its own saline group.
- *Sample.* Twelve mice given epothilone D and twelve given saline. The article says the sample size was based on an earlier study and that all animals tested were included.
- *Ordinary explanations.* Blood pH and carbon dioxide were changed in the mice given epothilone D (Results and Table 1, four animals per group). Two weeks of a chemotherapy drug may affect the animals in ways other than through microtubules in neurons. The article says a causal relationship between microtubule dynamics and the anaesthetic effect remains to be established.
- *Who ran it and who paid.* Massachusetts General Hospital, funded by NIH grants and hospital and university funds, with no competing interests declared. The authors are not the group behind the rat and mouse studies with epothilone B.
- *Replication.* Not searched.

**How it differs from the rat study.** A different drug of the same family (epothilone D, not B), a different species, daily doses for two weeks and not a single dose, a test about 24 hours after the last dose and a different outcome measure. The two results are therefore not a direct contradiction. The Discussion cites the rat study as showing, like its own data, that drugs acting on microtubules affect the action of isoflurane.

**Direction of the drugs.** The Discussion describes epothilone D and paclitaxel as microtubule stabilizers and vinblastine as a destabilizer. One stabilizer and the destabilizer made mice more sensitive and the other stabilizer made them slightly more resistant. The authors suggest that the drugs bind tubulin at distinct sites.

**What the paper says about quantum theories.** One sentence of the Introduction says a study with xenon isotopes "lent support to microtubule quantum channels theory" of anaesthetic action. The Discussion says the study provides "additional experimental evidence to support the hypothesis" that microtubules are a functional target of anaesthetics, and the fact-checker reports that one of the two references given for that hypothesis is a paper on quantum channels in microtubules. The paper states no conclusion of its own about quantum theories.
