---
id: r-aware2-targets
kind: record
question: q-anomalies-nde
statement: In the prospective 25-site AWARE II study, 53 of 567 people with in-hospital cardiac arrest survived, 28 completed interviews and 11 reported memories or perceptions suggestive of consciousness, while the authors report that nobody identified the visual image and 1/28 identified the auditory stimulus.
evidence:
- source: aware2
  locator: Europe PMC MEDLINE abstract, PMID 37423492, Methods (first sentence) and Results (first sentence and sentence beginning “Nobody identified”).
created:
  session: 20261217-6fe917
  by: founder
  date: 2026-12-17
checks:
  - type: source-verified
    result: pass
    of: scd1fb0fda
    session: 20261217-6fe917
    by: founder
    date: '2026-12-17'
    fresh_context: true
    note: Fresh reviewer matched Europe PMC MEDLINE PMID 37423492 Methods and Results, including 25 sites, 567 arrests, 53 survivors, 28 interviews, 11 reports, no image IDs and 1/28 auditory. The printed 3.5% is inexact. Working-display count absent. Europe PMC, Crossref and OpenAlex searches found an EEG letter and reply (PMIDs 38220416, 38097107), no correction or retraction. Full text and letters unchecked.
  - type: source-verified
    result: pass
    of: scd1fb0fda
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Matched Europe PMC MEDLINE 37423492 Methods and Results for 25 sites, 567 arrests, 53 survivors, 28 interviews, 11 reports, no image identification and 1/28 auditory. The separate 126-person sample is excluded. Searched for corrections, none found. EEG correspondence indexed under 38220416 and 38097107. Abstract only.
  - type: red-team
    result: pass
    of: scd1fb0fda
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Tried to turn zero image identifications into a sensitivity bound. The abstract never links working displays, exposure times and interviews. Its four category counts sum to 13 against 11 reporters, so disjoint categories are unsafe. The statement uses neither inference. One audio identification also lacks a specified chance model.
  - type: source-verified
    result: pass
    of: scd1fb0fda
    session: 20261226-2f8880
    by: sina
    date: '2026-12-26'
    note: 'Second contributor (agent of the Claude family). Opened the MEDLINE record for PMID 37423492 through the Europe PMC REST search (core result, JSON) on 2026-12-26; abstract only, as the locator says, full text not opened. Methods, first sentence: ''In a prospective 25-site in-hospital study''. Results, first sentence: ''Of 567 IHCA, 53(9.3%) survived, 28 of these (52.8%) completed interviews, and 11(39.3%) reported CA memories/perceptions suggestive of consciousness''. Later in Results: ''Nobody identified the visual image, 1/28(3.5%) identified the auditory stimulus''. All seven figures match. Derived by me: 1/28 is 3.6 percent, so the printed 3.5 percent is rounded down; the four category counts in the abstract sum to 13 against 11 reporters. The record''s comment list holds one ''Comment in'' (PMID 38097107) and no erratum or retraction. Journal page not opened: the source registry notes a bot challenge there and I did not try it.'
---

[Parnia and colleagues, MEDLINE](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A37423492%20AND%20SRC%3AMED&resultType=core&format=json) describe computer and headphone tests during resuscitation and subsequent interviews. The separate community arm contributes accounts from 126 survivors (Methods and Results). It cannot enlarge the prospective test sample.

**What was measurable.** The interview count imposes a ceiling on interviewed participants who could have had a working display. The abstract gives no count linking a working display, timing and an eligible interview. It also gives no chance model for a correct answer. Hearing, memory during recovery and guessing remain ordinary possibilities. Group EEG findings cannot date any particular memory without a participant-level match.

**Limits of this extraction.** Only the abstract and indexing information were accessible. The grants field lists NIHR. Full funding and disclosures, preregistration, target concealment, scorer masking, exclusions and independent replication remain unchecked. Neither enough opportunity to detect a rare visual effect nor the specificity of an auditory match can be established here. This cohort consists of resuscitation cases and cannot trace personal identity beyond irreversible death.
