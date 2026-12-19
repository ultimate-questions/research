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
    locator: Abstract, fifth and sixth sentences
    quote: Three out of 16 patients with disorders of consciousness had significant accuracy on binomial testing, but only one showed significant accuracy using permutation testing.
created: {session: 20261219-531e56, by: founder, date: 2026-12-19}
checks: []             # never typed by hand: use 'uq.py check --write'
---

**What was measured.** A false-positive rate of one statistical test, the binomial test applied to an accuracy from cross-validation, on simulated random data. The same paragraph reports that 10-fold cross-validation also gave a wider distribution than the binomial and that 2-fold gave a narrower one, with 0 to 1% of random accuracies above the threshold. Table 1 gives the share of random accuracies significant at p < .05 by the binomial test as 8 to 10% for leave-one-out, 7% for 10 × 10-fold and 0 to 1% for 10 × 2-fold, against 4 to 5% by permutation. For the patient data the paper says the binomial level “was too wide for the LOO CV (8% of the data above the limit)” (Section 3.2, brain–computer interface application).

**What it does not show.** It is not the rate of any pipeline in the [pooled study](r-bodien-site-rates.md). Which sites used a binomial test on cross-validated accuracy is not stated in the files read this session. Random data lack the slow drifts of arousal and artefact in real recordings, which [Goldfine et al.](r-goldfine-reanalysis.md) name as the reason the binomial model failed on patient data. A permutation test that ignores block structure can still be too lenient.

**Why it matters here.** It is the only measured rate found this session for a test of this family, and it sits above the 7.6% per test at which [chance alone gives all 53 positives](c-covert-chance-budget.md) under the widest exposure the pooled tables allow.
