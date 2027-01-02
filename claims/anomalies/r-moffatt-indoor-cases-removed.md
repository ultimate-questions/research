---
id: r-moffatt-indoor-cases-removed
kind: record
question: q-anomalies-tukdam-baseline
statement: Moffatt, Simmons and Lynch-Aird (2016), refitting the model of Megyesi and colleagues, removed all indoor cases from the data, writing that it is shown elsewhere that these have a slower rate of decomposition, as occurs where insects are excluded or at least inhibited. They rescaled the Total Body Score to run from 0 to 32 by subtracting 3 from the original 3 to 35. Their equation for bodies on the ground surface is score^1.6 = 125 × log10 of accumulated degree-days − 212. For a score of 10 their table gives an estimate of 103 degree-days with 95% limits of 46 and 223.
evidence:
  - source: moffatt2016
    locator: Prepublication version supplied by the owner, which states that it has the same content as the published article without the publisher's formatting (7 pages). Materials and Methods, paragraph beginning 'The dataset used', for the removed cases. Same section, sentence beginning 'Treated as a continuous response', for the rescaling. Results, third paragraph, for the equation. Table 1, row for a score of 10.
    quote: all indoor cases, as it is shown elsewhere (10) that these have a slower rate of decomposition as occurs where insects are excluded or at least inhibited
created: {session: 20270102-fb6341, by: founder, date: 2027-01-02}
checks:
  - type: source-verified
    result: pass
    of: s4b932a644
    session: 20270102-fb6341
    by: founder
    date: '2027-01-02'
    fresh_context: true
    note: 'Fresh-context reviewer. Read the owner''s PDF of the prepublication version (7 pages, headed as having the same content as the published article) and the MEDLINE record (PMID 26293169), whose abstract is identical to the PDF''s. Matched, in Materials and Methods, paragraph beginning ''The dataset used'', the quote, exact, and ''TBSsurf was rescaled to range from 0 to 32 from the original of 3 to 35 (by simple subtraction of 3)''. Results, third paragraph, the equation, read on the page image. Table 1, row for a score of 10: 46, 66, 80, 103, 132, 158, 223. Locator right. The rescaling sentence stands under an italic subheading ''Statistical Analysis'' within Materials and Methods. Body notes: the paper asserts slower indoor decay in one clause citing its own group''s earlier work, which is weaker than ''known'', and of the five Swedish bodies the body compares, the one dead 8 days is inside the model''s upper limit. MEDLINE lists one ''Comment in'', the letter of Smith and colleagues already recorded in the ledger, which calls the cut to 15 cases unnecessary and does not dispute the equation or the table. No erratum or retraction. The published version was not opened.'
---

This is the paper that `ceciliason2021` cites for its scale from 0 to 32. It was read in a prepublication version that the owner supplied. It settles two points left open earlier in this session.

**The scale.** The paper's words: the score "was rescaled to range from 0 to 32 from the original of 3 to 35 (by simple subtraction of 3), as the state of no decomposition (Megyesi et al.'s 'fresh') is more logically quantified by zero". So the Swedish scores are the original scores lowered by three, as `r-ceciliason-indoor-412-cases` and `c-megyesi-room-temperature-scores` had inferred.

**Indoor bodies are treated as slower.** The authors took out three groups of cases before refitting: those whose time since death came from insects, the two with more than 3000 degree-days, and all indoor cases. For the last they cite an earlier paper of their own group (Simmons, Adlam and Moffatt, "Debugging decomposition data"), which was not opened. The wider literature is not of one voice: a thesis on indoor decay reports three studies that found slower decay indoors and one that found faster (`r-ceciliason-thesis-indoor-courses`, p. 16 of its source). Fifteen of the 68 cases remained, as `r-smith-megyesi-corrected-model` reports from a later letter.

**What their model gives.** It is built for bodies on the ground surface with no barrier to insects. On the scale from 0, a score of 10 goes with about 103 degree-days and a score of 18 with about 323, with upper 95% limits of 223 and 726. At 21 °C those upper limits are about 11 days and about 35 days. The division is mine.

**Set beside bodies in homes.** In the Swedish file, bodies with a score of 10.5 had been dead 8, 23, 38 and 52 days, and the body with a score of 18 had been dead 106 days (`r-ceciliason-indoor-scores-by-time`). The body dead 8 days is inside the model's upper limit. The other four lie far outside what a model for the open ground allows, in the direction these authors give for indoor cases. The comparison is mine.

**Why it matters here.** The forensic report on two tukdam cases says two formulae failed for its bodies and that one of them has been shown to be more precise than the other "even in regions similar to those described herein" (`r-tidwell-forensic-report-conditions`). The same report also says that the two formulae "do not apply to the indoor context" (`r-tidwell-forensic-report-conditions`). This paper agrees: its authors did not expect a model fitted to bodies in the open to fit bodies indoors, and took the indoor cases out.

**Grading.** A technical note that reanalyses another group's data. MEDLINE lists one comment on it, the letter recorded as `r-smith-megyesi-corrected-model`, which calls the cut to 15 cases unnecessary and does not dispute the equation or the table. The version read is not the published one, so its page numbers are not the journal's.
