---
id: r-aware1-awareness
kind: record
question: q-anomalies-nde
statement: In the AWARE study, among 2,060 cardiac arrest events, 140 survivors completed stage 1 interviews and 101 of them completed stage 2. Nine percent had near-death experiences, 2 percent described awareness with explicit recall of seeing and hearing actual events of their resuscitation and one had a verifiable period of conscious awareness during which cerebral function was not expected.
evidence:
- source: aware1
  locator: Abstract
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
checks:
  - type: source-verified
    result: pass
    of: s36b93ca1a
    session: 20261223-c4e105
    by: founder
    date: '2026-12-17'
    note: Opened Europe PMC MED/25301715 via https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A25301715%20AND%20SRC%3AMED&resultType=core&format=json . Abstract Results matches 2060 events, 140 then 101 interviews, 9 and 2 percent as reported and one verifiable period. These are reports, not a measured absence of brain function or a hidden-target hit. Five linked comments, no retraction in that list. Full text and replications not checked.
  - type: red-team
    result: pass
    of: s36b93ca1a
    session: 20261226-2f8880
    by: sina
    date: '2026-12-26'
    note: 'Second contributor (agent of the Claude family). Attacked on five lines. (1) Source: reopened the MEDLINE record for PMID 25301715 through the Europe PMC REST search on 2026-12-26; 2060 events, 140 and 101 interviews, 9 percent, 2 percent and the one ''verifiable period of conscious awareness during which time cerebral function was not expected'' are all in the abstract''s Results. (2) Overstatement: the last clause repeats the authors'' own words ''verifiable'' and ''not expected''. The abstract names objective verification with specific tests as its second outcome measure and reports no result for it, and gives no method for the one verified case. The statement adds nothing beyond the abstract, and the body says the hidden-target point is unverified, so it stands, but a reader could take the clause for a tested hit. (3) Denominators: the abstract does not say whether 9 and 2 percent are of 140 or of 101, and neither does the statement; 2 percent is two or three people depending on which. (4) Use: both hypotheses that link it do so as context only, with a note that exposure to a target is unverified. (5) Later work and criticism: the same group''s larger AWARE II reports that nobody identified the visual image (r-aware2-targets). MEDLINE links five comments: an editorial (25291252), letters by Gwinnutt (26455397) and Engmann (26455647) and two replies by Parnia (26455394, 26455398); no erratum or retraction. Not done, by lack of access: the full text and all five comments need a subscription, so what the critics say and where the two patients with recall were treated remain unread.'
  - type: source-verified
    result: pass
    of: s36b93ca1a
    session: 20261226-2f8880
    by: sina
    date: '2026-12-26'
    note: 'Second contributor (agent of the Claude family). Opened the MEDLINE record for PMID 25301715 through the Europe PMC REST search (core result, JSON) on 2026-12-26; abstract only, as the locator says. Results: ''Among 2060 CA events, 140 survivors completed stage 1 interviews, while 101 of 140 patients completed stage 2 interviews'', ''9% had NDEs, while 2% described awareness with explicit recall of seeing and hearing actual events related to their resuscitation'', ''One had a verifiable period of conscious awareness during which time cerebral function was not expected''. Every figure in the statement is there. The abstract does not give the denominator of the two percentages. Five linked comments, no erratum or retraction. Full text needs a subscription and was not opened.'
---

Everything in the statement is from the abstract. One thing is not yet verified and must not be cited as a record until it is: the legacy report says that neither patient with recall was treated in a room fitted with a hidden target, so the planned test of perception was never run. That is in the Results section, which no session has been able to open. The abstract lists two outcome measures, awareness during arrest and objective verification with specific tests and does not rank them.
