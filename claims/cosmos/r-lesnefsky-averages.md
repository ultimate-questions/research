---
id: r-lesnefsky-averages
kind: record
question: q-cosmos-origin
statement: Lesnefsky, Easson and Davies argue that the average expansion depends on the interval chosen and propose separate limits for the asymptotic past and for the entire worldline including both past and future.
evidence:
- source: lesnefsky2023
  locator: arXiv:2207.00955v2, §IV p. 7 right column, sentence beginning “A strict reading of Thm. 1”, Eqs. (16)–(17) and the sentence immediately below Eq. (17).
created:
  session: 20261217-6fe917
  by: founder
  date: 2026-12-17
revisions:
  - {session: 20261217-6fe917, by: founder, date: 2026-12-17, note: Corrected the location within the paragraph after the failed source check.}
checks:
  - type: source-verified
    result: fail
    of: s5246de32a
    session: 20261217-6fe917
    by: founder
    date: '2026-12-17'
    fresh_context: true
    note: Fresh reviewer checked arXiv:2207.00955v2 §IV p. 7. The statement matches but “A strict reading of Thm. 1” begins a sentence within the paragraph starting “Our first criticism of Eq. 15”. The locator incorrectly called it a paragraph opening.
  - type: source-verified
    result: pass
    of: sec5ab27c6
    session: 20261217-6fe917
    by: founder
    date: '2026-12-17'
    fresh_context: true
    note: A separate fresh reviewer opened arXiv:2207.00955v2 §IV p. 7 right column and matched the corrected sentence locator, fixed b in (16) and two varying endpoints in (17) with the sentence below it. No correction or retraction found on Crossref, OpenAlex or INSPIRE. The interpretation of examples remains disputed (2607.28412 §II).
  - type: source-verified
    result: pass
    of: sec5ab27c6
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Opened arXiv:2207.00955v2 §IV p. 7 right column. The corrected locator points to a sentence within a paragraph. Matched the fixed endpoint in (16), two varying endpoints in (17) and their interpretations immediately below. Searched, no correction found. See arXiv:2607.28412 §II for a competing interpretation.
  - type: red-team
    result: pass
    of: sec5ab27c6
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Tried a varying future endpoint in the Fig. 4 model. A two-sided cosmic-time mean can depend on the relative endpoint speeds while a fixed-endpoint past mean tends to zero. Neither this nor a different path parameter refutes the normalized null identity. The record only attributes the proposed distinctions.
---

[Lesnefsky, Easson and Davies](https://arxiv.org/pdf/2207.00955) criticize a reading of the expansion condition on compact intervals. In Eq. (16) one endpoint is held fixed while the other recedes. Equation (17) changes both endpoints. These operations answer different questions.

This is a theoretical challenge. It shares its subject with [the original argument](r-bgv-affine-bound.md). Its merits depend on mapping definitions between the papers. An example using a different limiting procedure would leave the fixed-endpoint inequality intact. The [Lean proof](../../arguments/arg-affine-bound.md) isolates a sufficient condition and makes no judgment about which reading the original authors intended. The acknowledgements mention US Department of Energy and Foundational Questions Institute support for Easson. The full set of claimed counterexamples has not been independently reproduced here.
