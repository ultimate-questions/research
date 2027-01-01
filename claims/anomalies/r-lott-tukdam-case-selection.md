---
id: r-lott-tukdam-case-selection
kind: record
question: q-anomalies-tukdam
statement: Lott and colleagues (2021) report that a phone interview determined whether a death met their criteria (no history of neurological disease, no odor or other signs of decomposition, body not preserved) and that physicians then examined the body in person or from images to confirm that decomposition had not set in. They report learning of 12 potential cases in 2013–2016 and 15 in 2017–2019 and being permitted to record 13, and that in some cases decomposition had begun before the team arrived. They write that the delay in decomposition "has not yet been confirmed through objective measures".
evidence:
  - source: lott2021
    locator: PubMed Central full text (PMC7876463). Materials and Methods, "Ethics and Recruitment", last paragraph, for the criteria, the examination and the cases that had begun to decompose. "Participants", "Tukdam Subjects", for the counts. Introduction, last paragraph, for the quoted words.
    quote: "We hypothesized that some residual brain activity might persist in tukdam practitioners for a period following clinical death and that this might be a factor associated with the delay in decomposition which—although culturally recognized—has not yet been confirmed through objective measures."
created: {session: 20270101-472386, by: founder, date: 2027-01-01}
revisions:
  - {by: founder, date: '2027-01-01', note: 'After a failed source check: the first sentence now gives the three criteria to the phone interview and says the examination was to confirm that decomposition had not set in, as the source does. No figure changed. The body was corrected on the reviewer''s points.', session: 20270101-472386}
checks:
  - type: source-verified
    result: fail
    of: s313019b8b
    session: 20270101-472386
    by: founder
    date: '2027-01-01'
    fresh_context: true
    note: 'Fresh-context reviewer. Europe PMC full-text XML of PMC7876463. The counts (12 and 15 potential cases, five and eight recorded), the quote and all three locators match. Failed on scope of the first sentence. The statement says a phone interview and then an examination found no odor or other signs of decomposition and no preservation. In the source the three criteria, which also include no history of neurological disease, belong to the phone interview, and the examination in person or from digital images is only ''to confirm that decomposition had not set in''. Nothing says that the absence of preservation was verified by examination. The statement also omits that on arrival the team sent images to the physicians, who decided whether to proceed. Same search for corrections as for the EEG record: none found.'
  - type: source-verified
    result: pass
    of: s30dbae447
    session: 20270101-472386
    by: founder
    date: '2027-01-01'
    fresh_context: true
    note: 'Second fresh-context reviewer, on the revised wording. Europe PMC full-text XML of PMC7876463. Matched, in Ethics and Recruitment (last paragraph), ''either TT or TS would perform an initial phone interview to determine if the subject fit our criteria (no history of neurological disease, no odor or other signs of decomposition present, the body had not been preserved in any way)'', ''would examine the decedent in person—or via digital images—to confirm that decomposition had not set in'' and ''the tukdam had concluded and decomposition begun by the time we had reached the location''. In Tukdam Subjects, 12 potential cases with five recorded and 15 with eight recorded, 13 in all. The quote from the Introduction is exact, dashes included. Locator right and complete. The source contradicts itself on the number of notifications and the record says so. Body note: the paragraph on later work asserted the content of a paper that nobody opened. MEDLINE has no comment, correction or retraction.'
---

This record is about how cases reached the study in [Lott and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC7876463/). The EEG result is in `r-lott-tukdam-eeg-null`. Everything below is from the full text unless marked.

**The rule.** The criteria are given as "no history of neurological disease, no odor or other signs of decomposition present, the body had not been preserved in any way". Word of a case came to the Office of the Dalai Lama or to one of two physicians, and occasionally to other team members first. One of the two physicians made the phone interview. Both then examined the body or images of it "to confirm that decomposition had not set in". On arrival the team made its own observations and sent images to one of the physicians, who decided whether to proceed.

**What the rule leaves open.** The paper does not say that the absence of preservation was checked by examination. It rests, as described, on what was said in the phone interview. Odor cannot be judged from images, which is my point and not the paper's.

**Why it matters for the question.** This paragraph is my argument and is not in the paper. A case is enrolled because its body has not visibly decayed. Any group chosen that way will look late against an unselected group, whatever the cause. The paper does not say how many deaths were screened out by phone or how many deaths occurred among comparable practitioners in the same years, so the share of deaths that pass the rule is unknown. The hypothesis `h-tukdam-decay-delayed` is worded around this.

**An inconsistency in the source.** The "Ethics and Recruitment" section says "Between 2013 and 2018, we received notification of 13 postmortem tukdam cases". The "Participants" section gives 12 potential cases for 2013 to 2016 and 15 for 2017 to 2019, with five and eight recorded. The two passages differ in the count and in the last year. The statement above follows the second passage, whose recorded counts sum to the 13 the paper analyses from. The total of 27 potential cases is my sum and is not printed in the paper.

**Timing of recognition.** The subsection "Challenges and Limitations" says the delay before recording is partly "a consequence of the typical Tibetan Buddhist practice of observing the deceased for three days before determination can be made of tukdam".

**The tradition's description, as this paper quotes it.** The Introduction quotes the Dalai Lama: such a person can remain in the state "for a week or even a month", and "Even in the hot season in India people have remained in [this meditative state] for two weeks like someone asleep – no longer breathing, like a corpse but, unlike a corpse, not smelling." The paper adds that when the body starts to smell and signs of decomposition appear, "it is understood that tukdam has been released".

**Other limits the authors name.** The "difficulty of operationalizing the culturally salient signs of tukdam for research (e.g., smell, rate of decomposition, and lasting suppleness of the skin)". Blood, saliva and gut samples could not be collected. They write that ideally they will seek to record lay persons not expected to enter tukdam as a control group.

**Later work.** The quoted words give the position in 2021. A later case report by the same project could not be opened (`tidwell2024forensic` in `sources/tukdam.yaml`). It is known here only by its title and by mentions in other papers, one of which describes it as reporting "delayed decomposition changes among deceased practitioners from the broader study" (source `namdul2025`, Introduction, first paragraph).
