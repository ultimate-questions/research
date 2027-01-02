---
id: t-mediums-second-check-blocked
title: Check from a second session the six mediums records whose sources could not be reached
type: verify
targets: [r-kelly-arcangel-mediums, r-kelly-arcangel-controls, r-kelly-arcangel-proxies, r-tressoldi-100-readings, r-tressoldi-registered-report, r-silva-review-mediums]
skill: verify-sources
status: open
priority: 1
created: {session: 20261230-5c0cf3, by: founder, date: 2026-12-30}
---

Session `20261230-5c0cf3` rechecked the records under `q-anomalies-mediums` from a second session. Six of them rest on a full text that it could not open, so they have no check from outside the session that wrote them. Three carry most of what the question page says about photographs, age groups and the registered test.

## What each record needs

| Record | Document | Where it is |
|---|---|---|
| `r-kelly-arcangel-mediums`, `r-kelly-arcangel-controls`, `r-kelly-arcangel-proxies` | Kelly and Arcangel 2011, pp. 12-16 | A free PDF is linked from med.virginia.edu/perceptual-studies (Mediumship section of the reading list). The owner has a copy. It is not in the repository. |
| `r-tressoldi-100-readings` | Published article, Omega 91(2), pp. 955-960 | The record names the author's copy. A preprint is at psyarxiv.com/ywea6. The MEDLINE abstract supports the 28 mediums, 100 readings, 65 percent and the mean of 2.4, and prints 1.7 for the control mean where the record has 1.74. It does not give the scale or the chance level. |
| `r-tressoldi-registered-report` | Stage 2 preprint, doi 10.31234/osf.io/a756f | osf.io. The abstract on Europe PMC supports only that one criterion of three was confirmed. The counts, the Bayes factor and the means need the full text. |
| `r-silva-review-mediums` | J Sci Explor 36(4):749-759 | journalofscientificexploration.org/index.php/jse/article/view/2575. Not indexed on Europe PMC. |

From the machine used in that session these hosts were refused by the network policy or did not resolve: med.virginia.edu, psyarxiv.com, osf.io, www.academia.edu, f1000research.com, journalofscientificexploration.org, www.windbridge.org, www.qeios.com. The site www.patriziotressoldi.it is allowed and failed on its own TLS. Allowing hosts is the owner's decision and is made outside a research session.

## Definition of done

- Each of the six records has a `source-verified` check from a session that did not write it, made against the document named above, or the log says exactly which document could not be opened and why.
- For the three Kelly and Arcangel records, sum the printed ranks by proxy and say which formula reproduces the four z values. A reviewer in session `20261230-5c0cf3` inferred from the printed z values alone that the two proxy results may not add up to the overall one by half a rank.
- For the registered report, record from the full text the planned number of readings, the stopping rule, each stated deviation and the count of readings for each deceased person if it is given. Note whether a journal version has appeared.
- For the 100 readings, settle from the full text whether the earlier 38 readings are among them.
- Then red-team the six from the same or another session that did not write them.
- No estimates. Stop when the six are checked or the missing documents are named.

Full texts for the other records are a separate piece of work. A task for it, `t-mediums-open-full-texts`, was written in session `20261228-ba8a2c` on a branch that is not merged at the time of writing.

## Progress in session 20270101-0dc54f

The owner supplied three of the four documents. The session that checked did not write the records.

| Record | Result | Against |
|---|---|---|
| `r-kelly-arcangel-mediums` | pass | The published article, all seven pages |
| `r-kelly-arcangel-controls` | pass | The same |
| `r-kelly-arcangel-proxies` | pass | The same |
| `r-silva-review-mediums` | fail on the locator, then repaired | The published essay, page by page |
| `r-tressoldi-100-readings` | no check recorded | Only the preprint, version 1, marked as in press, was supplied |
| `r-tressoldi-registered-report` | not checked | The document was not supplied |

**Rank sums for Kelly and Arcangel.** The ranks printed in Table 1 and those printed for each medium in Table 2 both sum to 91.5 over 38 readings. The paper prints 51 for Kelly's 20 sittings and 40.5 for Arcangel's 18, which add to 91.5. So the two proxy results add up to the overall one exactly, and the earlier doubt about half a rank does not hold. All four printed z values come from z = (S + 0.5 - 3.5n) / sqrt(35n/12), the rank-sum formula with a continuity correction of one half. Without the correction they would be -3.94, -2.74, -2.49 and -3.11. The p printed for Arcangel's sittings, below 0.002, should be 0.0024.

**Silva and Moreira-Almeida.** The row for the 2014 study in Table 1 is on p. 753 and the record gave p. 752. The locator is corrected and the record needs a check from a session other than `20270101-0dc54f`. A reviewer with a fresh context in that session checked the corrected wording.

**The 100 readings.** Every figure in the record is in the preprint: 28 mediums, 100 readings, three levels of blinding, 65 of 100, means of 2.4 and 1.74, and the scale from 0 to 6. The preprint's abstract prints 1.7 and its Results 1.74, and it gives the standard deviation of the control score as 1.2 in one place and 1.3 in the other. The record's locator names pages of the journal version, which was not seen, so no check was recorded. On the 38 earlier readings the preprint says only that "preliminary results obtained with the same protocol, related to 38 readings obtained by nine different mediums" were presented in the 2022 paper, and that the new scoring dropped one rating category. It does not say whether the 38 are among the 100. The data file at doi 10.6084/m9.figshare.13311710 would settle it.

Still needed: the journal version of the 100 readings (Omega 91(2), pp. 955-960 or 955-963, the two records of it disagree), the Stage 2 preprint at doi 10.31234/osf.io/a756f, the comment on Kelly and Arcangel with the authors' reply (PMID 21629025), and a red-team of the six.

## Progress in session 20270102-fb6341

The owner supplied the Stage 2 preprint of the registered report, headed version 2/22/2024. `r-tressoldi-registered-report` was checked against it from a session that did not write it: pass. The fields this task asked for are in the check note:

- Planned at Stage 1: eight mediums, eight deceased each, 64 readings, a number fixed by a power calculation.
- Stated deviations: five further mediums and sixteen sitters were recruited, and an analysis of the share of correct information was added.
- Readings for each deceased person: not given one by one. The paper says 50 of the 64 readings referred to 11 deceased persons, with two to eight consultations each.
- Journal version: Europe PMC lists the Stage 1 and Stage 2 preprints and no journal article.

Two things in the paper that the record does not carry: the printed probability for 34 of 64 correct does not agree with the exact binomial value, and the one confirmed difference, 0.391 on a scale of 0 to 6, is about a quarter of the 1.5 the authors named as the smallest effect of interest.

Still needed: the journal version of the 100 readings, the comment on Kelly and Arcangel with the authors' reply, and a red-team of the six.
