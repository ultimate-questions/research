---
id: r-barnes-multiverse-likelihood
kind: record
question: q-cosmos-laws
statement: 'Barnes sets out how to calculate the likelihood of our constants under a multiverse theory in two pieces: the probability that observers exist at all, which approaches unity as the number of universes increases so long as observer-permitting universes have non-zero chances and the universes are sufficiently varied, and the fraction of observers who observe our particular set of constants, so that the more observers there are who do not observe what we observe, the smaller the likelihood.'
evidence:
  - source: barnes2017
    locator: 'arXiv:1704.01680v1, section 5, p. 14, paragraph beginning “So, what is the likelihood that this universe has the observed constants”.'
    quote: 'So long as observer-permitting universes have non-zero chances and the universes in the multiverse are sufficiently varied, this probability will approach unity as the number of universes increases.'
  - source: barnes2017
    locator: 'p. 14, next paragraph, beginning “With an actual population of universes”.'
    quote: 'the fraction of observers (or observer moments) that observe our particular set of constants'
  - source: barnes2017
    locator: 'p. 15, paragraph beginning “In testing a multiverse”.'
    quote: 'the more observers there are that do not observe what we observe, the smaller the likelihood'
created: {session: 20261222-6550d1, by: founder, date: 2026-12-22}
revisions:
  - {session: 20261222-6550d1, by: founder, date: 2026-12-22, note: 'After the first check failed: the statement now says that Barnes sets out the calculation and does not carry it out, keeps his condition on the first piece and names the second piece in his words. A locator and quote were added for the paragraph that states the second piece.'}
checks:
  - type: source-verified
    result: fail
    of: s0b56562bc
    session: 20261222-6550d1
    by: founder
    date: '2026-12-22'
    fresh_context: true
    note: 'Subagent with a fresh context opened the arXiv PDF of 1704.01680v1. Both quotes are verbatim (pp. 14 and 15) but the locators are incomplete: the second piece, ''the fraction of observers (or observer moments) that observe our particular set of constants'', is in a paragraph on p. 14 beginning ''With an actual population of universes'' that neither locator names. ''Computes'' should be ''sets out how to calculate'' and the statement drops the condition ''So long as observer-permitting universes have non-zero chances''. The body''s sentence that the multiverse likelihood approaches one goes beyond Barnes, who says it of the first piece only.'
  - type: source-verified
    result: pass
    of: sae3b43a7c
    session: 20261222-6550d1
    by: founder
    date: '2026-12-22'
    fresh_context: true
    note: 'Second subagent with a fresh context opened the arXiv PDF of 1704.01680v1, the only version. All three quotes are verbatim: p. 14 in the paragraph beginning ''So, what is the likelihood'', p. 14 in the next paragraph beginning ''With an actual population of universes'' and p. 15 in the paragraph beginning ''In testing a multiverse''. The section is 5.2, which is more exact than the locator''s section 5. The statement leaves out ''(or observer moments)'' without changing the sense. In the body the two obstacles are Barnes''s (pp. 15 to 16) and the steps marked as inference are the ledger''s; the body omits that section 5.3 calls typicality neither necessary nor sufficient. The listing shows no withdrawal; no wider search for critiques.'
---

Barnes treats the evidence as about this universe and still lets a multiverse raise its likelihood, through the fraction of observers who see what we see. He lists two obstacles to carrying the calculation out: observers formed by thermal fluctuation, who would mostly see other things, and the measure problem when the number of observers is infinite.

**Why it matters here.** Barnes says “approach unity” of the first piece only: that observers exist somewhere. The second piece is below one for our particular constants. The [model](c-ft-model-sensitivity.md) asks a coarser question, whether the constants permit life at all, and for that evidence the second piece is one by definition, since every observer sees constants that permit observers. That step is this ledger's inference from his two pieces and not his statement. It gives the “some universe” end of the multiverse likelihood. The rival reading is in [r-landsman-this-universe](r-landsman-this-universe.md). The second piece is also the route to a test: our constants should be typical among those that observers see ([r-martel-lambda-likely](r-martel-lambda-likely.md)). Barnes limits this in section 5.3, p. 17: “typicality is neither a necessary nor a sufficient condition for a multiverse theory to be a good theory”.
