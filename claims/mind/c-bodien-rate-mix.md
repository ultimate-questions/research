---
id: c-bodien-rate-mix
kind: computed
question: q-mind-physicalism
statement: Among participants of Bodien et al. without observable command-following, 24 of 162 assessed with one technique (14.8%) and 36 of 79 assessed with both (45.6%) were positive. The two sites listed with one EEG paradigm had 7 positives among 82 (8.5%) and the other four had 53 among 159 (33.3%). Those two sites held 34.0% of this group and 9.8% of the group with observable command-following. The pooled difference between the groups is 13.5 percentage points. Within the other four sites it lies between −1.7 and 9.2.
calc: {script: calc/bodien_concordance.py, key: rate_sites_other, value: 0.333333, rel_tol: 1.0e-05}
depends_on: [r-bodien-paired-techniques, r-bodien-single-technique-counts, r-bodien-site-rates, r-bodien-command-following]
created: {session: 20261218-617bfc, by: founder, date: 2026-12-19}
checks: []
---

Run `python3 calc/bodien_concordance.py`. Inputs: the [technique tables](r-bodien-paired-techniques.md), the [single-technique rows](r-bodien-single-technique-counts.md), the [site table](r-bodien-site-rates.md) and the [group totals](r-bodien-command-following.md).

| Participants without a bedside response | Positive | Rate |
|---|---:|---:|
| One technique | 24 of 162 | 14.8% |
| Both techniques | 36 of 79 | 45.6% |
| Columbia and Paris | 7 of 82 | 8.5% |
| The other four sites | 53 of 159 | 33.3% |
| All | 60 of 241 | 24.9% |

**The headline quarter is a blend.** Two unrelated results at the rates seen in the group with both techniques (32.9% on fMRI, 19.0% on EEG) predict 45.6% positive on at least one, which is what was observed. So the higher rate with two techniques is what two chances give. Each technique also ran higher in people who had both (fMRI 32.9% against 18.0% alone, EEG 19.0% against 12.9%), which points to who was sent for both.

**The contrast between the two bedside groups is partly a contrast between sites.** The article compares one in four with one in three. Columbia and Paris contributed a third of the first group and a tenth of the second and had by far the lowest rates. The appendix does not give positives by site for the second group. The 11 such participants at those two sites can hold between none and 11 of the 43 positives, which bounds the rate at the other four sites between 31.7% and 42.6%. Against 33.3% that is a difference between −1.7 and 9.2 points.

| Technique | No bedside response | Bedside response | Exact two-sided p |
|---|---:|---:|---:|
| fMRI | 37 of 140, 26.4% | 26 of 75, 34.7% | 0.21 |
| EEG | 28 of 180, 15.6% | 23 of 80, 28.8% | 0.018 |

On fMRI the two groups are not clearly apart. The EEG contrast is the one most exposed to the site mix.

**What it does not show.** It does not show that the low-rate sites are right and the others wrong, or the reverse. Sites differ at once in enrolment, technique, number of paradigms, time since injury and earlier publication. That Columbia and Paris ran EEG alone is read from blank cells. The bound uses no assumption about those sites beyond their sample sizes. A fresh reviewer reached the same figures [before this item was written](../../docs/replications/20261218-617bfc/one/addendum.md) (section A5.7).
