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
checks: []             # never typed by hand: use 'uq.py check --write'
---

**Why it is here.** The abstract of [r-huang-epothilone-mice](r-huang-epothilone-mice.md) refers to "a recent study in mice using a similar drug given daily over two weeks, which found increased sensitivity to isoflurane" and does not name it. This paper is in that article's reference list and fits the description. The identification is an inference from those two facts. The [open article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11869693/) was read in full. Its supplementary material was not.

**What was measured.** The share of mice that lose the righting reflex as isoflurane is raised from 0.4 to 1.4 percent in steps of 0.1 every 15 minutes, which gives a dose-response curve and the concentration at which half respond. A lower value means a more sensitive animal. This is a different measure from the time to lose the reflex at one fixed high concentration that [r-khan-epothilone-rats](r-khan-epothilone-rats.md) uses. When this paper measured latency at a fixed 1.2 percent, epothilone D showed only trends (P = 0.08 for induction and 0.09 for emergence).

**Design, against the questions in docs/evidence.md.**

- *Preregistered?* Not mentioned. The article says it follows the ARRIVE reporting guidelines.
- *Blind and randomised?* Mice "were randomly divided" into treatment groups, behavioural experiments were done "with the investigators blinded to treatment conditions" and the analysis was done by an investigator blinded to the groups (Methods).
- *Control.* A separate saline group tested in parallel, so drug and control are different animals measured over the same period. The article names one weakness of this control itself: the drugs were dissolved in ethanol and diluted in saline, and a vehicle control would have been better than saline (Discussion, limitations).
- *Sample.* Twelve mice given epothilone D and twelve given saline. The article says the sample size was based on an earlier study and that all animals tested were included.
- *Ordinary explanations.* Blood pH and carbon dioxide were changed in the mice given epothilone D (Results and Table 1, four animals per group). Two weeks of a chemotherapy drug may affect the animals in ways other than through microtubules in neurons. The article does not claim a mechanism and says a causal relationship between microtubule dynamics and the anaesthetic effect remains to be established.
- *Who ran it and who paid.* Massachusetts General Hospital, funded by NIH grants and hospital and university funds, with no competing interests declared. The authors are not the group behind the rat and mouse studies with epothilone B.
- *Replication.* Not searched.

**How it differs from the rat study.** A different drug of the same family (epothilone D, not B), a different species, daily doses for two weeks and not a single dose, a test about 24 hours after the last dose and a different outcome measure. The two results are therefore not a direct contradiction. The Discussion cites the rat study as showing, like its own data, that drugs acting on microtubules affect the action of isoflurane.

**Direction of the drugs.** The Discussion describes epothilone D and paclitaxel as microtubule stabilizers and vinblastine as a destabilizer. One stabilizer and the destabilizer made mice more sensitive and the other stabilizer made them slightly more resistant. The authors suggest that the drugs bind tubulin at distinct sites.

**What the paper says about quantum theories.** One sentence of the Introduction says a study with xenon isotopes "lent support to microtubule quantum channels theory" of anaesthetic action. The paper draws no conclusion of its own about such theories or about consciousness beyond using loss of the righting reflex as its measure.
