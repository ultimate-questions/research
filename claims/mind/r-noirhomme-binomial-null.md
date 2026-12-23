---
id: r-noirhomme-binomial-null
kind: record
question: q-mind-physicalism
statement: 'Noirhomme et al. report that when classifiers were run on random data, more than 8% of accuracies from leave-one-out cross-validation passed the binomial threshold for p < .05, while the permutation test stayed below 5% for every cross-validation scheme; in a reanalysis of 16 patients with disorders of consciousness, 3 were significant by the binomial test and 1 by the permutation test.'
evidence:
  - source: noirhomme2014
    locator: 'Section 3.1 (simulated data), first paragraph, beginning "Results of the first experiment"'
    quote: LOO CV produced the widest distribution. More than 8% of the accuracy values from random data were above the binomial accuracy lower bound at p < .05, and 3% at p < .01.
  - source: noirhomme2014
    locator: Abstract, eighth sentence
    quote: Three out of 16 patients with disorders of consciousness had significant accuracy on binomial testing, but only one showed significant accuracy using permutation testing.
created: {session: 20261219-531e56, by: founder, date: 2026-12-19}
revisions:
  - {session: 20261219-531e56, by: founder, date: 2026-12-19, note: Corrected the locator of the abstract quote from the fifth and sixth sentences to the eighth after a fresh checker's failed source check.}
checks:
  - type: source-verified
    result: fail
    of: s42ae5c676
    session: 20261219-531e56
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Opened the PMC open-data text PMC4053638.1.txt. First quote is word for word in Section 3.1, paragraph beginning ''Results of the first experiment'', as located. Second quote is word for word in the abstract but the locator is wrong: it is a single sentence and it is the eighth sentence of the abstract; the fifth and sixth sentences are ''The binomial test is therefore not adapted.'' and ''On the contrary, the permutation test was unaffected by the cross-validation scheme.'' Everything else checked out: the statement''s numbers (more than 8% LOO, permutation below 5% for all schemes per the text, 3 of 16 binomial vs 1 permutation), Table 1 values in the body (binomial p<.05: LOO 8-10%, 10x10-fold 7%, 10x2-fold 0-1%; permutation 4-5%), and the Section 3.2 quote ''(8% of the data above the limit)''. Failed only on the locator of the abstract quote; fix it to ''Abstract, eighth sentence''.'
  - type: source-verified
    result: pass
    of: s7ec52cab6
    session: 20261219-531e56
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Opened PMC4053638.1.txt (sources noirhomme2014 url) myself. Quote 1 is word for word in Section 3.1, paragraph beginning ''Results of the first experiment''. Quote 2 is word for word and is the eighth sentence of the abstract (counted: 1 Multivariate..., 5 The binomial test is therefore not adapted., 6 On the contrary..., 7 The influence..., 8 Three out of 16...). Statement: more than 8% for LOO at p < .05, permutation ''less than 5%'' for all CV schemes (text wording; Table 1 rounds these to 4-5%), 3 of 16 binomial vs 1 permutation, all as the source reports. Body: same-paragraph 10 x 10-fold wider and 10 x 2-fold narrower with 0-1%; Table 1 binomial p<.05 LOO 8/10/9%, 10x10-fold 7%, 10x2-fold 0/1/1%, permutation 4-5%; Section 3.2 quote ''(8% of the data above the limit)'' word for word. 7.6% and 7.4% match c-covert-chance-budget. All hold.'
---

**What was measured.** A false-positive rate of one statistical test, the binomial test applied to an accuracy from cross-validation, on simulated random data. The same paragraph reports that 10-fold cross-validation also gave a wider distribution than the binomial and that 2-fold gave a narrower one, with 0 to 1% of random accuracies above the threshold. Table 1 gives the share of random accuracies significant at p < .05 by the binomial test as 8 to 10% for leave-one-out, 7% for 10 × 10-fold and 0 to 1% for 10 × 2-fold, against 4 to 5% by permutation. For the patient data the paper says the binomial level “was too wide for the LOO CV (8% of the data above the limit)” (Section 3.2, brain–computer interface application).

**What it does not show.** It is not the rate of any pipeline in the [pooled study](r-bodien-site-rates.md). Which sites used a binomial test on cross-validated accuracy is not stated in the files read this session. Random data lack the slow drifts of arousal and artefact in real recordings, which [Goldfine et al.](r-goldfine-reanalysis.md) name as the reason the binomial model failed on patient data. A permutation test that ignores block structure can still be too lenient.

**Why it matters here.** It is the only measured rate found this session for a test of this family, and it sits above the 7.6% per test at which [chance alone gives all 53 positives](c-covert-chance-budget.md) if every entry of the pooled paradigm table is one test (7.4% if one Weill Cornell entry counts as two).
