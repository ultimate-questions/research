---
id: r-tressoldi-pets
kind: record
question: q-anomalies-mediums
statement: "Tressoldi, Liberale and Sinesio (2024 preprint) report a pilot in which six expert mediums gave 20 readings about deceased pets under a triple-blind protocol. The abstract gives a 63.1 percentage of correct identification of the intended reading. It states no denominator, chance level or test for that figure."
evidence:
- source: tressoldi_pets2024
  locator: "Abstract, version 2, Europe PMC record PPR931053. The count of 12 of 19 in the body is from the Qeios full text of version 2 as reported by a reviewer in session 20261226-4c1cec. Session 20261230-5c0cf3 could not open the full text"
created:
  session: 20261226-4c1cec
  by: founder
  date: 2026-12-26
revisions:
- {session: 20261230-5c0cf3, by: founder, date: 2026-12-30, note: "After a failed red-team check: the statement now says that the abstract gives no denominator, chance level or test for the 63.1 percent, and the locator says where the count in the body comes from. No figure changed."}
checks:
  - type: source-verified
    result: pass
    of: s6dddac6ac
    session: 20261226-4c1cec
    by: founder
    date: '2026-12-26'
    fresh_context: true
    note: Fresh reviewer opened Europe PMC PPR931053 and the Qeios version 2 PDF. Matched six mediums, 20 readings and 63.1 percent. The full text gives 12 of 19.
  - type: source-verified
    result: pass
    of: s6dddac6ac
    session: 20261230-5c0cf3
    by: founder
    date: '2026-12-30'
    note: 'Europe PMC preprint record PPR931053 (Qeios, doi 10.32388/gvrn0g.2, version 2 of 2024-10-25) opened through the Europe PMC API, by me and separately by a checker with a fresh context. Abstract: ''the first to use a triple-blind protocol to test the mediumship for pets'', ''the six expert mediums included in the 20 readings'', ''a 63.1 percentage of correct identification'', ''This pilot study''. The statement stays inside the abstract. The Qeios full text was not reachable from here, so the body''s 12 of 19 is not confirmed by this check. 12 of 19 is 63.16 percent, so the printed 63.1 would be that fraction cut short and not rounded. The locator says the full text was not opened while the body reports a count from it. Europe PMC lists nine open reviews of version 2 and two of version 1 on Qeios, none of which could be opened, and no journal version (searched 2026-12-30).'
  - type: red-team
    result: fail
    of: s6dddac6ac
    session: 20261230-5c0cf3
    by: founder
    date: '2026-12-30'
    note: 'Attack by a red-team subagent with a fresh context and by me, in a session that did not write the record. The statement is faithful to the abstract of version 2 (PPR931053, reopened) and fails on two narrow points. First, the evidence entry says the full text was not opened, while the body takes 12 of 19 with one tie left out from the full text on an earlier reviewer''s report; that count has no locator, and this session could not reach the full text to confirm it. Second, the statement puts 20 readings beside 63.1 percent without saying that the abstract gives no denominator, chance level or test, which the companion statement on the 38 readings does give; 63.1 is not a whole count out of 20, and 12 of 19 would be p = .18 one-sided. Also unmentioned: Europe PMC lists nine open reviews of version 2 on Qeios, none of which could be opened. Repair: say in the statement that the abstract states no denominator, chance level or test, and make the locator say where 12 of 19 comes from or mark it unconfirmed.'
  - type: source-verified
    result: pass
    of: s7e16ec19c
    session: 20261230-5c0cf3
    by: founder
    date: '2026-12-30'
    fresh_context: true
    note: 'Check of the revised record by a subagent with a fresh context, which was not told what to expect. It opened the Europe PMC record PPR931053 (Qeios, doi 10.32388/gvrn0g.2, version 2, first published 2024-10-25, authors Tressoldi, Liberale and Sinesio) and its lists of evaluations. Abstract: ''the first to use a triple-blind protocol to test the mediumship for pets'', ''the six expert mediums included in the 20 readings'', ''a 63.1 percentage of correct identification'', ''This pilot study''. It read the whole abstract and found no denominator, chance level or test for the 63.1. ''Deceased pets'' is an inference from ''survival of animal identity after their body death''. The abstract does not say whether the 20 readings include the control readings. The first sentence of the locator covers the statement; the rest of it says where a count in the body comes from, and the full text behind that count was not reachable. Nine reviews of version 2 and two of version 1 are listed and were not opened. No journal version and no correction on Europe PMC.'
---

A percentage of 63.1 does not correspond to a whole number out of 20. A reviewer in session `20261226-4c1cec` opened the Qeios full text and reported 12 of 19 with one tie left out and no test against one half. Session `20261230-5c0cf3` could not reach the full text, so that count has not had a second look. 12 of 19 is 63.16 percent, so the printed 63.1 would be cut short and not rounded. The abstract alone does not single out that count: 24 of 38 gives the same share. An exact one-sided test of 12 in 19 against one half gives p = .18. The abstract does not state the chance level, and one half is taken from the protocol it calls identical to the one used for humans. With the tie counted as a miss, 12 of 20 gives p = .25.

**Reviews.** Europe PMC lists nine open reviews of version 2 and two of version 1 on Qeios. None could be opened here, so what they say is not recorded. No journal version was found on Europe PMC on 2026-12-30.

The study shares its authors and protocol with the other Padua work. It meets the inclusion rule written before the search, which speaks of a target and not of a human.
