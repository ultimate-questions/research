---
id: r-trotta-prior-width
kind: record
question: q-cosmos-laws
statement: 'Trotta''s review of Bayesian model comparison in cosmology states that for nested models the relative probability of the more complex model can be made arbitrarily small by broadening the prior of its extra parameters, and that a bare alternative such as “Newton theory is false” is not useful in model comparison until a more specific model is put on the table.'
evidence:
  - source: trotta2008
    locator: 'arXiv:0803.4089v1, section 4.5, p. 17, first sentence.'
    quote: 'the relative probability of the more complex model can be made arbitrarily small by increasing the broadness of the prior for the extra parameters'
  - source: trotta2008
    locator: 'Section 4.1, p. 12, last sentence of the paragraph beginning “An important feature is that an alternative model must be specified”.'
    quote: 'The alternative “Newton theory is false” is not useful in Bayesian model comparison, and we are forced to put on the table a more specific model than that before we can assess how much the new observation changes our relative degree of belief between an alternative theory and Newtonian gravity.'
created: {session: 20261222-6550d1, by: founder, date: 2026-12-22}
revisions:
  - {session: 20261222-6550d1, by: founder, date: 2026-12-22, note: 'Locator only: the first checker found that the paragraph of the second quote was described loosely. It is now named by its opening words.'}
checks:
  - type: source-verified
    result: pass
    of: s59f78987e
    session: 20261222-6550d1
    by: founder
    date: '2026-12-22'
    fresh_context: true
    note: 'Subagent with a fresh context opened the arXiv PDF of 0803.4089v1. Section 4.5, p. 17 and section 4.1, p. 12: both quotes verbatim. The second quote is the last sentence of the paragraph beginning ''An important feature is that an alternative model must be specified'', which the locator describes loosely. The text never mentions fine-tuning, as the body says. Retractions and critiques not searched.'
  - type: source-verified
    result: pass
    of: s0d0fb58af
    session: 20261222-6550d1
    by: founder
    date: '2026-12-22'
    fresh_context: true
    note: Second subagent with a fresh context opened the arXiv PDF of 0803.4089v1, the only version. Section 4.5, p. 17, first sentence and section 4.1, p. 12, last sentence of the paragraph beginning 'An important feature is that an alternative model must be specified' are both verbatim. The paper does not mention fine-tuning. The transfer paragraph in the body is all the ledger's inference, and its closing split of 0.3 and 12.9 orders depends on the order of the two changes. The listing shows no withdrawal; no wider search.
---

Section 4.5 goes on: “Often, this is not problematical as prior ranges for the new parameters can (and should) be motivated from the underlying theory”, and it recommends checking whether the outcome is the same “for a broad choice of plausible priors”. The review is about testing cosmological models against data and does not discuss the fine-tuning argument.

**Does it transfer?** In part, and the limits matter. The formal point transfers exactly: a hypothesis that spreads its prior over a range R and fits only inside a window Δ gets a likelihood of order Δ/R ([r-barnes-tuned-likelihood](r-barnes-tuned-likelihood.md)), so its standing falls without limit as R is widened. Trotta's remedy does not transfer to brute fact, which names no underlying theory to set the range. It does transfer to a multiverse theory that derives a distribution of constants. The second quote transfers as a caution to both sides: “not brute fact” and “a mind chose them” predict nothing until a distribution over outcomes is put on the table. [c-ft-brute-measure-span](c-ft-brute-measure-span.md) measures a related effect for one case, where both the width of the range and the choice of coordinates change the result and the two cannot be cleanly separated.
