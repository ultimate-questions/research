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
checks: []             # never typed by hand: use 'uq.py check --write'
---

This is the paper that `ceciliason2021` cites for its scale from 0 to 32. It was read in a prepublication version that the owner supplied. It settles two points left open earlier in this session.

**The scale.** The paper's words: the score "was rescaled to range from 0 to 32 from the original of 3 to 35 (by simple subtraction of 3), as the state of no decomposition (Megyesi et al.'s 'fresh') is more logically quantified by zero". So the Swedish scores are the original scores lowered by three, as `r-ceciliason-indoor-412-cases` and `c-megyesi-room-temperature-scores` had inferred.

**Indoor bodies are known to be slower.** The authors took out three groups of cases before refitting: those whose time since death came from insects, the two with more than 3000 degree-days, and all indoor cases. For the last they cite an earlier paper of their own group (Simmons, Adlam and Moffatt, "Debugging decomposition data"), which was not opened. Fifteen of the 68 cases remained, as `r-smith-megyesi-corrected-model` reports from a later letter.

**What their model gives.** It is built for bodies on the ground surface with no barrier to insects. On the scale from 0, a score of 10 goes with about 103 degree-days and a score of 18 with about 323, with upper 95% limits of 223 and 726. At 21 °C those upper limits are about 11 days and about 35 days. The division is mine.

**Set beside bodies in homes.** In the Swedish file, bodies with a score of 10.5 had been dead 8, 23, 38 and 52 days, and the body with a score of 18 had been dead 106 days (`r-ceciliason-indoor-scores-by-time`). So the ordinary bodies found in homes lay far outside what a model for the open ground allows, in the direction the authors of this paper say is known. The comparison is mine.

**Why it matters here.** The forensic report on two tukdam cases says two formulae failed for its bodies and that one of them has been shown to be more precise than the other "even in regions similar to those described herein" (`r-tidwell-forensic-report-conditions`). This paper shows that, within forensic work itself, a model fitted to bodies in the open is not expected to fit bodies indoors.

**Grading.** A technical note that reanalyses another group's data. The version read is not the published one, so its page numbers are not the journal's.
