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
