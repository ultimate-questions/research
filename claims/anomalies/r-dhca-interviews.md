---
id: r-dhca-interviews
kind: record
question: q-anomalies-nde
statement: In their Results for a prospective feasibility study of deep hypothermic circulatory arrest, Ross and colleagues report successful tablet use in 29/36 patients, interviews with 35/36, no explicit recall of visual or auditory stimuli and correct selection of the three fruits by 3 of 35 interviewees.
evidence:
- source: ross2025
  locator: PMC12117760, published article, Methods → Study population and enrollment (first paragraph), Results → Feasibility of incorporating a tablet for test of consciousness (first sentence) and Post-operative interviews to assess implicit learning and explicit recall (first paragraph).
created:
  session: 20261217-6fe917
  by: founder
  date: 2026-12-17
checks:
  - type: source-verified
    result: pass
    of: sc04abad34
    session: 20261217-6fe917
    by: founder
    date: '2026-12-17'
    fresh_context: true
    note: Fresh reviewer opened PMC12117760 paragraphs 11, 23 and 24 and Europe PMC PMID 40426216. Results say 29/36, 35/36, no explicit recall and 3/35. The printed 86% for 29/36 disagrees with arithmetic and the abstract's 81%. Abstract uses 3/36. No correction or retraction found in limited MEDLINE, Crossref and OpenAlex searches.
  - type: source-verified
    result: pass
    of: sc04abad34
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Rechecked the earlier pass in PMC12117760.1 Methods and both named Results paragraphs. The latter give 29/36, 35/36, no explicit recall and 3/35 correct fruit guesses. The printed 86% for 29/36 conflicts with the abstract’s 81% and the abstract uses 3/36. Checked MEDLINE 40426216 and correction links, none found.
  - type: red-team
    result: pass
    of: sc04abad34
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Compared the conflicting abstract and Results, device failures in Table 2 and the guessing prompts in Supplement 1 Fig. S1 §11.3. The image bank has yes/no boxes. Free fruit guesses after scheduled audio cannot inherit one-in-ten odds. The record restricts itself to feasibility counts and preserves that distinction.
  - type: source-verified
    result: pass
    of: sc04abad34
    session: 20261226-2f8880
    by: sina
    date: '2026-12-26'
    note: 'Second contributor (agent of the Claude family). Opened the full text of PMC12117760, version PMC12117760.1, as XML from the Europe PMC REST service on 2026-12-26 (the publisher page returned HTTP 503 and was not retried). Methods, Study population and enrollment, first paragraph: ''This was a prospective feasibility study amongst patients receiving DHCA''. Results, Feasibility of incorporating a tablet, first sentence: ''in 29/36 (86%) the tablet was used successfully''. Results, Post-operative interviews, first paragraph: ''Thirty-five of the 36 (97.2%) of patients were interviewed'', ''None of the patients had explicit recall of visual or auditory stimuli'', ''3 of 35 (8.6%) were correctly able to do so''. Every figure in the statement is at the locator. Derived by me: 29/36 is 80.6 percent, so the Results'' 86 percent is a misprint and the abstract''s 81 percent is right; the abstract also says 10 hospitals and 3/36 where Methods lists six enrolling sites and Results gives 3/35, as the record''s body already notes. The Europe PMC MEDLINE record for PMID 40426216 lists no comment, erratum or retraction; journal page not searched because it could not be opened.'
---

[Ross and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC12117760/) studied elective surgery. The abstract mentions ten hospitals and 3/36 correct guesses. Methods lists six enrolling sites. Results uses 3/35 among interviewees. The abstract prints 81% for 29/36 and Results prints 86% for the same count. Keep the two denominators visible and use the Results counts for [the overlap calculation](c-dhca-overlap.md).

**Design.** Methods, “Establishing tests” and “Analysis of survivors’ explicit recall”, describe a random image from ten, a fixed audio list of apple, pear and banana, and an interview asking which fruits came to mind. The audio was scheduled to start five minutes into arrest. Recognition, preference and free generation are different tests. One-in-ten image guessing cannot calibrate the fruit answers. Table 2 includes both upload failures and a display failure. Missing files and failed deliveries could have different implications.

**Interpretation.** The Discussion raises common fruit choices and the uncertain timing of recalled experiences of death. Headphones allow sensory input by design. The small feasibility sample and lack of a matched unexposed guessing rate here leave chance and implicit learning unresolved. Methods reports outcome masking for EEG interpretation. Interviewer masking and preregistration remain unchecked. Funding lists NYU Grossman School of Medicine and the John Templeton Foundation. The authors declare no competing interests. Methods credits AWARE II for the application, and the teams share investigators. A separate surgical sample is useful for testing feasibility. Independent replication of a concealed visual effect remains unestablished.
