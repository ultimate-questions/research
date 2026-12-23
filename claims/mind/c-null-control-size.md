---
id: c-null-control-size
kind: computed
question: q-mind-physicalism
statement: Zero positives among six not-following controls bounds the false-positive rate per person below 39% at one-sided 95% confidence; 49 such null runs with no positive would bound it below 6%, and telling a nominal 5% from the break-even 7.6% with 5% error and 90% power needs 746 independent null runs.
calc: {script: calc/null_control_size.py, key: upper_bound_zero_of_6, value: 0.393038, rel_tol: 1.0e-04}
depends_on: [r-cruse2012-nofollow-control]
created: {session: 20261219-531e56, by: founder, date: 2026-12-19}
checks:
  - type: recomputed
    result: pass
    of: sbd1f8b761
    session: 20261219-531e56
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Ran calc/null_control_size.py: upper_bound_zero_of_6 = 0.393038, as in the front matter. Inputs: 0 of 6 matches r-cruse2012-nofollow-control and the Cruse 2012 text I opened (six healthy controls, none significant when mind-wandering); 0.076013 matches c-covert-chance-budget. Wrote my own exact-binomial code (lgamma sums, bisection, search from n=1): 0.393038; n=49 for a 6% bound and 99 for 3%; first n separating 5% from 10% is 233 with cutoff 18 (level 0.046, power 0.901) and from 7.6% is 746 with cutoff 48 (level 0.047, power 0.901). All body table numbers match. I confirmed the saw-tooth claim: n=749 to 759 fail for 7.6%. The body''s model and limits (one-sided tests, non-independent runs, per-test vs per-person rate) are described correctly.'
---

Run `python3 calc/null_control_size.py`. The one input from a source is the [not-following control of Cruse et al. 2012](r-cruse2012-nofollow-control.md): 0 positives in 6 healthy people. The break-even rate 7.6% comes from the [chance calculation](c-covert-chance-budget.md).

| Question | Null runs needed | Result |
|---|---:|---|
| Upper bound after 0 of 6 | 6 | rate below 39% |
| 0 positives bound the rate below 6% | 49 | |
| 0 positives bound the rate below 3% | 99 | |
| Tell 5% from 10% (reject at 18 or more positives) | 233 | 5% error, 90% power |
| Tell 5% from 7.6% (reject at 48 or more positives) | 746 | 5% error, 90% power |

**The model.** Exact binomial with one-sided tests. The bound after zero positives is 1 − 0.05^(1/n). For the comparisons the script finds the smallest n with a cutoff whose error under 5% is at most 5% and whose power under the higher rate is at least 90%. Exact designs are saw-toothed, so a slightly larger n can fail where a smaller one passed; only the first n is reported.

**What it shows.** The one published not-following control is far too small to tell whether a test errs at 1%, 5% or 10%. A control that could separate nominal 5% from the rate at which chance explains the pooled positives needs hundreds of independent null recordings. Re-analysing existing recordings with scrambled command timing, as [Young et al.](r-young-untested-checks.md) suggest, could supply them without new patients.

**What it does not show.** Runs from one person are not independent, so 746 runs from a few dozen people count for less than the table says. The counts are for a rate per test. A rate per person after several tests needs the number of tests per person, which the pooled study did not publish.
