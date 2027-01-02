---
id: r-ceciliason-indoor-scores-by-time
kind: record
question: q-anomalies-tukdam-baseline
statement: 'The supplementary spreadsheet of Ceciliason and colleagues (2021) gives time since death and decay score for each of 412 bodies found indoors. Of the 53 dead 8 days or more, none has a score of 0 and 51 have 13 or less on the paper''s scale from 0 to 32. Of the 25 dead 14 days or more, 12 have 10 or less. Seven had been dead 27 days or more: at 27, 27, 30, 34, 38, 52 and 106 days, with scores of 2.5, 12.75, 12, 9.5, 10.5, 10.5 and 18.'
evidence:
  - source: ceciliason2021
    locator: 'Supplementary file 1 of the article (414_2020_2436_MOESM1_ESM.xlsx), a copy supplied by the owner. Sheet ''412 fall'', rows 2 to 413, column B ''PMI (days)'' and column D ''Total body score (TBS)''. The counts are tabulated from these two columns. That the bodies were found indoors and that the scale runs from 0 to 32 are from the article itself (Europe PMC full text, PMC7782407): Materials and methods, ''Forensic autopsy cases'', and ''Assessing the degree of decomposition'', second paragraph.'
    quote: Total body score (TBS)
created: {session: 20270102-fb6341, by: founder, date: 2027-01-02}
revisions:
  - {by: founder, date: '2027-01-02', note: 'After a failed source check: two phrases of the statement, the indoor setting and the range of the scale, are in the article and not in the spreadsheet, and the locator did not name the article. Added. Statement unchanged.', session: 20270102-fb6341}
checks:
  - type: source-verified
    result: fail
    of: s8a4a452a5
    session: 20270102-fb6341
    by: founder
    date: '2027-01-02'
    fresh_context: true
    note: 'Fresh-context reviewer. Read the owner''s copy of the spreadsheet with an own parser and again with a spreadsheet library, with no mismatch. Its size (54503 bytes) and MD5 (f1370754c40518bf62a3dc835d444b87) equal those that the Europe PMC full-text XML of PMC7782407 lists for 414_2020_2436_MOESM1_ESM.xlsx, so the copy is byte-identical to the official supplement. Every number in the statement matches an own tabulation: 412 bodies; 53 dead 8 days or more, none with a score of 0, 51 at 13 or less; 25 dead 14 days or more, 12 at 10 or less; seven at 27 days or more, at 27, 27, 30, 34, 38, 52 and 106 days with scores of 2.5, 12.75, 12, 9.5, 10.5, 10.5 and 18. Sheet name, rows, column letters and header texts are right and the quote is cell D1. The fail is the locator, which covers only part of the statement: ''the paper''s scale from 0 to 32'' and ''found indoors'' are not in the spreadsheet. They are in the article, Materials and methods, ''Assessing the degree of decomposition'', second paragraph, and ''Forensic autopsy cases''. Body: all 36 cells of the count table match, the 53 rows are identical to the file, and the list of slow bodies leaves out two, aged 51 with 2.5 after 14 days and aged 56 with 3 after 13 days. MEDLINE lists no comment or correction for the article.'
  - type: source-verified
    result: pass
    of: sfb320e1c6
    session: 20270102-fb6341
    by: founder
    date: '2027-01-02'
    fresh_context: true
    note: 'Second fresh-context reviewer, on the revised locator. Read the owner''s copy of the spreadsheet (54503 bytes, MD5 f1370754c40518bf62a3dc835d444b87, both equal to what the Europe PMC full-text XML gives for the supplement) with an own parser and with a spreadsheet library, and the article''s full-text XML (PMC7782407). Own tabulation matches every number: 412 bodies; 53 dead 8 days or more, none with a score of 0, 51 at 13 or less; 25 dead 14 days or more, 12 at 10 or less; seven dead 27 days or more, at 27, 27, 30, 34, 38, 52 and 106 days with 2.5, 12.75, 12, 9.5, 10.5, 10.5 and 18. Locator: ''412 fall'' is the only sheet, rows 2 to 413 hold the data, B1 is ''PMI (days)'' and D1 is ''Total body score (TBS)'', which is the quote. In the article, ''Forensic autopsy cases'' has ''found in an indoor setting with a known time of death'', and ''Assessing the degree of decomposition'', second paragraph, has ''The scale starts at 0 points (fresh or no decomposition changes) and ends at 32 points (fully skeletonised body)''. One judgment call: ''time since death'' rests on the header ''PMI (days)'', and the article defines the term in a section the locator does not name. Body: the count table, the 53 rows, the old bodies and the slow ones all match. Two wordings are off: the cited ledger record says ''two of the longer cases'' where the body has ''the longest of 28'', and the article does not say the room temperature was unmeasured. MEDLINE lists no comment or correction.'
---

The article's text is recorded in `r-ceciliason-indoor-412-cases`. This record holds what its data file adds: the time since death and the score of each body. The owner supplied the file after three official routes had failed from the session's machine. It is not in the repository. `calc/extract/ceciliason_rows.py` reads it. A reviewer in this session found that the copy's size and MD5 checksum equal those which the Europe PMC record of the article lists for its supplement, so the copy is the authors' file unchanged. The body below also uses column C, days in the morgue, and column N, age.

**The file matches the article.** 412 bodies, 209 with a score of 0 and all of those within 6 days of death, times since death from 0 to 106 days, five bodies at 30 days or more, and the highest score, 18, at 106 days.

**Counts by time since death.** The plan for this table was committed before any row was read. The paper places scores of 1 to 8 in early decay, which it describes as greenish discoloration of the skin, marbling and skin slippage, about 8 to 10 in the transition to bloating and about 10 to 13 in the bloating stage.

| Dead at least | Bodies | Score 0 | 8 or less | 10 or less | 13 or less | Above 13 |
|---|---|---|---|---|---|---|
| 8 days | 53 | 0 | 30 | 39 | 51 | 2 |
| 12 days | 32 | 0 | 17 | 19 | 30 | 2 |
| 14 days | 25 | 0 | 10 | 12 | 23 | 2 |
| 27 days | 7 | 0 | 1 | 2 | 6 | 1 |
| 30 days | 5 | 0 | 0 | 1 | 4 | 1 |
| 37 days | 3 | 0 | 0 | 0 | 2 | 1 |

The two bodies above 13 are one at 14.5 after 18 days and the one at 18 after 106 days.

**Old bodies.** Twelve of the 53 were aged 75 or more. Ten of them had been dead 14 days or more, with scores from 3 to 11.25, five of them at 8 or less. Only one, aged 78 and dead 38 days, lay 27 days or more.

**Slow ones.** A body aged 56 had a score of 2.5 after 27 days. Two bodies aged 78 and 94 had a score of 3 after 16 days. A body aged 51 had 2.5 after 14 days. Bodies aged 71 and 56 had 2.5 and 3 after 13 days.

**All 53 bodies dead 8 days or more.**

| days / morgue days / score / age | | |
|---|---|---|
| 8 / 3 / 3 / 77 | 8 / 3 / 9 / 73 | 8 / 4 / 4.5 / 21 |
| 8 / 5 / 4.75 / 63 | 8 / 5 / 10.5 / 60 | 8 / 6 / 5 / 74 |
| 8 / 6 / 6.5 / 57 | 9 / 2 / 3.75 / 30 | 9 / 2 / 4.5 / 71 |
| 9 / 5 / 3.5 / 41 | 10 / 2 / 7 / 60 | 10 / 3 / 3.5 / 62 |
| 10 / 4 / 9.5 / 30 | 10 / 5 / 7.5 / 65 | 10 / 8 / 6 / 63 |
| 10 / 8 / 9 / 55 | 11 / 2 / 9 / 63 | 11 / 3 / 8.5 / 61 |
| 11 / 4 / 7.25 / 79 | 11 / 4 / 10 / 68 | 11 / 5 / 10 / 68 |
| 12 / 2 / 5.75 / 64 | 12 / 2 / 6 / 73 | 12 / 5 / 6.5 / 69 |
| 13 / 2 / 3 / 56 | 13 / 2 / 4.75 / 67 | 13 / 4 / 7.5 / 74 |
| 13 / 5 / 2.5 / 71 | 14 / 2 / 2.5 / 51 | 14 / 3 / 6 / 60 |
| 14 / 3 / 7 / 75 | 14 / 3 / 12 / 69 | 14 / 6 / 6.5 / 76 |
| 14 / 7 / 13 / 31 | 15 / 4 / 11.25 / 75 | 16 / 4 / 3 / 78 |
| 16 / 4 / 3 / 94 | 16 / 5 / 9.25 / 76 | 17 / 2 / 8 / 60 |
| 17 / 4 / 11 / 85 | 18 / 4 / 14.5 / 46 | 20 / 4 / 6.5 / 74 |
| 21 / 2 / 5.5 / 88 | 21 / 5 / 11.25 / 52 | 23 / 3 / 10.5 / 88 |
| 25 / 3 / 12.75 / 65 | 27 / 5 / 2.5 / 56 | 27 / 5 / 12.75 / 73 |
| 30 / 3 / 12 / 72 | 34 / 4 / 9.5 / 62 | 38 / 3 / 10.5 / 78 |
| 52 / 4 / 10.5 / 71 | 106 / 4 / 18 / 64 |  |

**How to read the times.** The article defines the time since death as running from the recorded time of death to the finding of the body, with the time of death estimated from when the person was last seen alive and from newspapers, telephone records or receipts. So it may be too long for some bodies (`r-ceciliason-indoor-412-cases`). Each body was scored once, at autopsy, after 1 to 18 days in a morgue at about 5 °C. The article reports no measurement of the room temperature.

**Who ends up in the late rows.** The reading is mine. A body that decays fast smells, and a smell gets a body found. So the bodies found after four weeks may be the slow ones among all who died alone, and the table would then overstate how common a slow course is. The same kind of selection shapes the reports on tukdam, where a body is recognised because it has not decayed and the two described are two of the longer of 28 cases (`r-tidwell-forensic-report-cases`). Neither set gives a rate among all deaths.

**Set beside the two bodies of the forensic report.** The reading is mine and rests on the report's text, which nobody has scored blind. That report describes green discoloration of the trunk by day 12 and day 8, minor bloating with purge fluid on day 27 in one body and no bloating reported by day 37 in the other (`r-tidwell-forensic-report-timelines`). In this file no body dead 8 days or more is without visible decay, and six of the seven dead 27 days or more are at or before the bloating stage: all four dead 27 to 34 days and two of the three dead 38 days or more. On the rule fixed in the plan, a state at or before the bloating stage at four to five weeks is inside what ordinary bodies found indoors show.

**What the file does not hold.** Odor, drying (so a low score after weeks may belong to a body that dried), which part of the body was discoloured, build, how each body looked on any earlier day. So it cannot give the share that `h-tukdam-decay-delayed` asks for, and it says nothing on the report's late onset of odor.

**Grading.** The authors' own data file, collected for another question. No comment or correction is listed for the article.
