---
id: r-ceciliason-indoor-412-cases
kind: record
question: q-anomalies-tukdam-baseline
statement: Ceciliason and colleagues (2021) report 412 adults found dead indoors in Sweden with a known time of death, at room temperatures they give as about 21 to 22 °C, scored for external decay at autopsy on a scale from 0 to 32. In 209 there was no visible decay, with 0 to 6 days since death. In the 203 with decay the time since death ranged from 0 to 106 days, median 4, with 5 cases of 30 days or more. Scores ranged from 0 to 18. Of the 203, 176 were in early decay with scores of 1 to 8, 12 in transition to bloating, 13 in the bloating stage at about 10 to 13, and two higher, at 14.5 and 18.
evidence:
  - source: ceciliason2021
    locator: 'Europe PMC full text (PMC7782407). Materials and methods: ''Forensic autopsy cases'' for the inclusion rule, ''Ambient temperature, accumulated degree days, and morgue time'' for the temperature, ''Assessing the degree of decomposition'', second paragraph, for the scale. Results, ''Overall description'', second and third paragraphs, for the counts, the times and the scores.'
    quote: 'Only two cases had reached higher TBS: one case with TBS 14.5, within the active decomposition stage (post-bloat, brown to black discolouration of skin), and one case with TBS 18, in the transition into advanced decomposition stage (presence of partial desiccation).'
created: {session: 20270102-fb6341, by: founder, date: 2027-01-02}
checks: []             # never typed by hand: use 'uq.py check --write'
---

[This study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7782407/) is about alcohols formed by microbes after death. It is recorded here for its description of the bodies, which is the closest match found to a body lying in a room at about 21 °C. The full text was read. Its supplementary spreadsheet was not opened: the Europe PMC service answered with a server error and two other official copies answered with a robot check.

**Who the bodies were.** Autopsy cases from Uppsala and Gothenburg, 2011 to 2017, adults found in a house or apartment, with some deaths in hospital included. Bodies in water, burned bodies and bodies with major trauma were left out. Median age 59, range 19 to 94, four men to one woman. The authors say access for insects was limited.

**How the time since death was known.** From when the person was last seen alive, with newspapers, telephone records, receipts or food dates where the police report had them. The authors note a possible systematic overestimate, since death need not follow directly on the last sighting.

**Temperature.** Not measured. The authors give "approximately + 21 to + 22 °C, with a typical range of + 18 to + 23 °C due to building regulations". After discovery the bodies lay in a morgue at about 5 °C, mostly for 2 to 6 days, before they were scored.

**The scale.** The Total Body Score of Megyesi and colleagues with its original descriptions, counted from 0 for a fresh body to 32 for a skeleton. The original scale runs from 3 to 35 (`r-smith-megyesi-corrected-model`), so these scores appear to be the original ones lowered by three. That reading is mine. Scoring was done at autopsy, on the front and the back of the body.

**What the counts allow.** The paper does not give scores by time since death. Two things follow from its counts, and both inferences are mine. Five bodies had been dead for 30 days or more and only two bodies in the whole series scored above the bloating stage, so at least three of those five were at the bloating stage or before it. And nobody in 412 scored above 18, which is 21 on the original scale, while the model of Megyesi and colleagues puts a body with a month at room temperature at about 25 (`c-megyesi-room-temperature-scores`). So ordinary bodies indoors in this series lay below that model, as the two bodies of the forensic report did.

**What it does not give.** Build and weight. How many bodies had dried. The share without discoloration or without bloating at one, two and five weeks. The spreadsheet may hold the score and the time for each body, which would answer the last point.

**Can it stand as a comparison?** Better than any other series found: the same room temperature, indoors, few insects, a known time of death. Against it: the bodies were found and not watched, the first sighting is days to weeks after death, they were scored after days in a morgue, and only five lay a month or more.

**Grading.** A retrospective series collected for another purpose. MEDLINE lists no comment or correction.
