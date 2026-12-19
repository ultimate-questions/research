---
id: r-jain-repeat-visits
kind: record
question: q-mind-physicalism
statement: In Table 1 of Jain et al. 2023, five patients had fMRI command-following assessed at two or more visits and none was positive at every visit; six had EEG assessed at two or more visits and three were positive at every visit, all three classed MCS+ or eMCS at the bedside at each visit.
evidence:
  - source: jain2023
    locator: 'Table 1 "Subject details", columns "Bedside classification" and "Command-following" (EEG, fMRI), rows PS01, PS08, PS11, PS12, PS20 and PS23; quote from the table footnote.'
    quote: Patient subjects with multiple visits have multiple rows in the last four columns.
created: {session: 20261219-531e56, by: founder, date: 2026-12-19}
checks:
  - type: source-verified
    result: pass
    of: s60fb87db6
    session: 20261219-531e56
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Opened the PMC open-data XML PMC10088487.1.xml and parsed Table 1 ''Subject details''. All 14 visit cells in the body table for PS01, PS08, PS11, PS12, PS20 and PS23 match (bedside class, EEG, fMRI), and the footnote quote is word for word. Recounted: fMRI done at two or more visits in 5 patients (PS23 first fMRI ''not done''), none positive at every visit; EEG at two or more visits in 6, positive at every visit in PS08, PS11 and PS20, all MCS+ or eMCS at every visit. Body claims (fMRI never positive twice in one patient; no patient VS or MCS- at every visit) also hold.'
---

Rows with more than one visit, in table order (bedside class; EEG; fMRI):

| Patient | Visit 1 | Visit 2 | Visit 3 |
|---|---|---|---|
| PS01 | MCS−; neg.; neg. | MCS+; pos.; neg. | |
| PS08 | MCS+; pos.; neg. | eMCS; pos.; neg. | |
| PS11 | eMCS; pos.; neg. | MCS+; pos.; pos. | |
| PS12 | MCS+; pos.; pos. | MCS+; neg.; neg. | |
| PS20 | eMCS; pos.; neg. | eMCS; pos.; neg. | eMCS; pos.; neg. |
| PS23 | eMCS; neg.; not done | eMCS; neg.; neg. | |

**What it shows.** Repeat results disagree often. fMRI was never positive twice in the same patient. EEG was positive at every visit only in patients who already followed commands at the bedside (MCS+ or eMCS), where a positive is expected to be real.

**What it does not show.** It gives no false-positive rate. None of the six patients was vegetative or MCS− at every visit, so stability in people without observable command-following cannot be read from it. A change between visits may be a change in the patient. Several eMCS visits were fMRI negative, which speaks to sensitivity, not to false positives. The fMRI reviewer of this round reported the fMRI rows. The lead added the EEG rows from the same table.
