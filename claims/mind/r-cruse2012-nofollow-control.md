---
id: r-cruse2012-nofollow-control
kind: record
question: q-mind-physicalism
statement: In Cruse et al. 2012, five of six healthy participants gave significant above-chance EEG classification when following movement commands and none of the six did when told to mind-wander through the same commands instead of following them.
evidence:
  - source: cruse2012
    locator: 'Results, paragraph beginning "Five of the six healthy participants"'
    quote: Conversely, when instructed to mind-wander and not to the follow the commands, no healthy controls returned significant classification in any comparison (median 57%, range 52–63%).
  - source: cruse2012
    locator: 'Methods, paragraph beginning "All healthy controls completed the same task"'
    quote: In a separate run, control participants also listened to the same task but were instructed simply to mind-wander rather than to follow the commands.
created: {session: 20261219-531e56, by: founder, date: 2026-12-19}
checks:
  - type: source-verified
    result: pass
    of: s12d2508bc
    session: 20261219-531e56
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Opened the PMC open-data text PMC3503880.1.txt. Methods: ''Six healthy participants'' served as controls, and the quote in the paragraph beginning ''All healthy controls completed the same task'' is word for word. Results: the quote in the paragraph beginning ''Five of the six healthy participants'' is word for word, typo ''not to the follow'' included, and the first sentence gives median 66.5%, range 60-80% as the body says. Statement (5 of 6 significant when following, 0 of 6 when mind-wandering) matches. Note for readers: in the following run the controls actually squeezed their hands (overt movement), which the statement''s ''movement commands'' covers. The 39% bound in the body equals 1-0.05^(1/6)=0.393.'
---

The quote keeps the source's typo “not to the follow”. The first sentence of the same paragraph reports “median 66.5%, range 60–80%” for the runs in which participants followed the commands.

**Why it matters.** It is the only measured not-following control found this session for an EEG command test of this kind: the same people, the same commands and the same analysis, with the intention to respond removed. It is the design that a negative control for covert command-following needs.

**What it does not bound.** Zero positives in six runs bounds the rate per person only weakly. The exact one-sided 95% upper limit is 39% ([size calculation](c-null-control-size.md)). The controls were healthy and alert. In the run in which they followed, they really squeezed their hands, so their positives measure attempted movement and not imagery. Patients move, sleep and carry artefacts that healthy people do not, which is what [Goldfine et al.](r-goldfine-reanalysis.md) found broke the earlier test. A mind-wandering person may also imagine movement on hearing the command, so a positive in this control would not prove a false positive either.
