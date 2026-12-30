---
id: r-weiler-obe-targets
kind: record
question: q-anomalies-obe-volunteers
statement: In a study of attempted out-of-body experiences, Weiler and colleagues report that 21 individuals affiliated with an institute specializing in out-of-body training attempted to perceive a randomly selected target displayed in a separate, inaccessible room, that ten reported an out-of-body experience and 13 provided target descriptions for analysis, that no individual trial showed statistically significant above-chance correspondence with the correct target among 100 candidates, and that a combined rank-based test across all 13 trials showed no evidence of above-chance performance.
evidence:
  - source: weiler2026
    locator: MEDLINE abstract, PMID 42617381, opened through Europe PMC on 2026-12-30. Sentences three to five (from “Twenty-one individuals” to “for analysis”), the sentence beginning “For each trial” and the sentence beginning “No individual trial”.
created: {session: 20261230-7804db, by: founder, date: 2026-12-30}
checks:
  - type: source-verified
    result: pass
    of: sc426d340c
    session: 20261230-7804db
    by: founder
    date: '2026-12-30'
    fresh_context: true
    note: Fact-checker subagent with a fresh context, given only the checker brief and the record id. Opened the MEDLINE record for PMID 42617381 through the Europe PMC REST search (core result, JSON) on 2026-12-30, abstract only. Matched sentence 3 'Twenty-one individuals affiliated with an institute specializing in OBE training attempted to perceive a randomly selected target displayed in a separate, inaccessible room', sentence 5 'Ten participants reported an OBE, and 13 provided target descriptions for analysis', the sentence 'For each trial, cosine similarity between the participant's description and each of 100 candidate targets was computed' and 'No individual trial showed statistically significant above-chance correspondence, and a combined rank-based test across all 13 trials likewise showed no evidence of above-chance performance'. Counts 21, 10, 13 and 100 match and the locator is right. The checker notes that the statement reads the correct target as one of the 100 candidates, which the abstract implies and does not say in those words. Recomputed the derived overlap in the body, 2 to 10. The record has no comment, correction or grant list. Crossref and the publisher were unreachable, so a publisher notice cannot be excluded. Full text not opened. The checker flagged two body wordings, corrected by the author after the check, outside the stamped content.
---

Everything in the statement is from the abstract of [the MEDLINE record](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A42617381%20AND%20SRC%3AMED&resultType=core&format=json). The full text was not opened. Europe PMC lists it as needing a subscription. The DOI resolves to a host this session could not reach, and the journal page on sciencedirect.com answered this session with a 403.

**Design, from the abstract.** Targets came from a standardized database and "remained unknown to participants and researchers". Each description and each target caption was turned into a vector by a pretrained language model. The similarity of a description to each of 100 candidate targets was computed, and the rank of the correct target among the 100 was the primary measure. Standardized scores were a secondary, descriptive measure.

**What the abstract leaves open.** These are the fields a reader needs before the null result can bound anything.

- Ten people reported an experience and 13 gave descriptions. The abstract does not say how many of the 13 descriptions came from the ten. Derived here from the three counts: at least two and at most ten people did both. A description from someone who reported no experience is not an opportunity under an account that ties perception to the experience.
- It does not say whether anyone reported looking at the target, how many attempts each person made or whether the description was fixed before anyone could know the target.
- The authors write that their control analyses "do not establish sensitivity to naturalistic human language". How large an effect the scoring could have detected in 13 free descriptions is therefore not established in the abstract.
- It does not mention advance registration, the country or the dates. The author affiliations in the record are the University of Virginia, Entangled Labs in Irvine, California, and the University of Auckland. The record lists no grant.

**The two spontaneous reports.** The abstract says two participants "spontaneously reported accurate details about experimenters' locations and activities in an adjacent room" and that the target results "did not support anomalous cognition". It gives no scoring rule for these two reports and does not say whether sound or other ordinary access from the adjacent room was excluded. They were not the measure the study set.

**Grading.** One laboratory team, one study, small sample, automated scoring. No replication is recorded here. The first author has also argued in [a perspective article](r-weiler-review-tart.md) that fixed targets of this kind fit the experience poorly, so a reader should not take the null result as the team's own verdict on the claim. MEDLINE lists no comment, erratum or retraction as of the date above.
