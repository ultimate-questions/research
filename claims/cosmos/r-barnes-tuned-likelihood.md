---
id: r-barnes-tuned-likelihood
kind: record
question: q-cosmos-laws
statement: 'Barnes writes that when a theory''s likelihood is sharply peaked over a width Δα of a free parameter whose prior spans a range Rα, the theory''s likelihood after integrating over the parameter is of order Δα/Rα, and that a deeper theory with no free parameters may still have a small prior probability if it is one of a large set of similar theories.'
evidence:
  - source: barnes2017
    locator: 'arXiv:1704.01680v1, section 3.2, p. 9, first paragraph, from “To illustrate in the one-dimensional case” to “will be very small”.'
  - source: barnes2017
    locator: 'Section 4, p. 11, paragraph beginning “Thus, we need to worry about the prior probability of our deeper theory”.'
    quote: 'It may have no free parameters, but if it is but one member of a large set of similar theories, the prior probability may still be small.'
created: {session: 20261222-6550d1, by: founder, date: 2026-12-22}
revisions:
  - {session: 20261222-6550d1, by: founder, date: 2026-12-22, note: 'Locator only: the section number was added to the second locator, as the first checker proposed.'}
checks:
  - type: source-verified
    result: pass
    of: s20ae09b31
    session: 20261222-6550d1
    by: founder
    date: '2026-12-22'
    fresh_context: true
    note: Subagent with a fresh context opened the arXiv PDF of 1704.01680v1. Section 3.2, p. 9 gives p(U|LB) of order delta-alpha over R-alpha. The p. 11 quote is verbatim; the checker would add the section number to that locator. Body supported. Retractions and critiques not searched.
  - type: source-verified
    result: pass
    of: sd2b82553f
    session: 20261222-6550d1
    by: founder
    date: '2026-12-22'
    fresh_context: true
    note: Second subagent with a fresh context opened the arXiv PDF of 1704.01680v1. Section 3.2, p. 9 gives p(U|LB) of order delta-alpha over R-alpha and the section 4, p. 11 quote is verbatim. The body's remark on normalisation and its continuation quote are verbatim. That necessity gains nothing over brute fact is the ledger's inference; Barnes says only 'may still be small'. The listing shows no withdrawal; no wider search.
---

The first passage is the Bayesian form of “fine-tuned”: the small number is window over range, and it depends on the range the prior is given. Barnes adds that the prior is normalised over the parameter and the likelihood is not. The second passage continues: “this may merely indicate that we must look for fine-tuning at the next level deeper”.

The text is a conference chapter by a physicist who has argued in print that the universe is fine-tuned for life. It sets out a method and reports no new measurement.

**Why it matters here.** The first passage gives the brute-fact likelihood its form. From the second the ledger takes the reading on which necessity gains nothing over brute fact, with the small factor moved from the likelihood into the prior. Barnes says only that the prior “may still be small”. Both are inputs of the [model](c-ft-model-sensitivity.md).
