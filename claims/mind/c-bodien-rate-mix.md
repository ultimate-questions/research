---
id: c-bodien-rate-mix
kind: computed
question: q-mind-physicalism
statement: Among participants of Bodien et al. without observable command-following, 24 of 162 assessed with one technique (14.8%) and 36 of 79 assessed with both (45.6%) were positive. The two sites listed with one EEG paradigm had 7 positives among 82 (8.5%) and the other four had 53 among 159 (33.3%). Those two sites held 34.0% of this group and 9.8% of the group with observable command-following. The pooled difference between the groups is 13.5 percentage points. Within the other four sites it lies between −1.7 and 9.2.
calc: {script: calc/bodien_concordance.py, key: rate_sites_other, value: 0.333333, rel_tol: 1.0e-05}
depends_on: [r-bodien-paired-techniques, r-bodien-single-technique-counts, r-bodien-site-rates, r-bodien-command-following]
created: {session: 20261218-617bfc, by: founder, date: 2026-12-19}
checks:
  - type: recomputed
    result: pass
    of: sb6b7e0279
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Second fresh checker recomputed every number in the statement in exact fractions from its own reading of Tables S7, S10, Figure S1 and main Tables 2 and 3: 24/162 and 36/79; 7/82 and 53/159; shares 82/241 and 11/112; pooled difference 13.50 points; bounds -1.65 and 9.24 points inside the other four sites; Fisher p 0.2127 and 0.0176 (specific to the convention that sums tables no more probable than the observed one). Body point, since corrected: the sentence that EEG ran higher in people given both techniques reverses once the two EEG-only sites are set aside (6 of 19 alone against 15 of 79 with both). The split by site rests on Columbia and Paris having run no fMRI, which Tables S2 and S3 support and no sentence states.'
---

Run `python3 calc/bodien_concordance.py`. Inputs: the [technique tables](r-bodien-paired-techniques.md), the [single-technique rows](r-bodien-single-technique-counts.md), the [site table](r-bodien-site-rates.md) and the [group totals](r-bodien-command-following.md).

| Participants without a bedside response | Positive | Rate |
|---|---:|---:|
| One technique | 24 of 162 | 14.8% |
| Both techniques | 36 of 79 | 45.6% |
| Columbia and Paris | 7 of 82 | 8.5% |
| The other four sites | 53 of 159 | 33.3% |
| All | 60 of 241 | 24.9% |

**The headline quarter is a blend.** Two unrelated results at the rates seen in the group with both techniques (32.9% on fMRI, 19.0% on EEG) predict 45.6% positive on at least one, which is what was observed. So the higher rate with two techniques is what two chances give. The one-technique row is itself a blend: 82 of its 162 participants were at Columbia and Paris. Inside the other four sites the contrast is 17 of 80 (21.3%) with one technique against 36 of 79 (45.6%) with both.

fMRI ran higher in people who had both techniques than in people who had fMRI alone (32.9% against 18.0%, exact p 0.055). Columbia and Paris ran no fMRI, so the site mix does not explain that and who was sent for both may. For EEG the printed gap runs the same way (19.0% with both against 12.9% alone) and is a site effect: 82 of the 101 with EEG alone and 7 of their 13 positives were at Columbia and Paris. At the other four sites EEG alone gave 6 of 19 (31.6%), which is above the rate with both. The first version of this paragraph read both gaps as selection. The second fresh check found the reversal. These splits are not in the script.

**The contrast between the two bedside groups is partly a contrast between sites.** The article compares one in four with one in three. Columbia and Paris contributed a third of the first group and a tenth of the second and had the lowest pooled rate. Taken singly, Paris is far below every other site. Columbia at 15% is the next lowest and its printed interval overlaps that of Liège at 23%. The appendix does not give positives by site for the second group. The 11 such participants at those two sites can hold between none and 11 of the 43 positives, which bounds the rate at the other four sites between 31.7% and 42.6%. Against 33.3% that is a difference between −1.7 and 9.2 points.

| Technique | No bedside response | Bedside response | Exact two-sided p |
|---|---:|---:|---:|
| fMRI | 37 of 140, 26.4% | 26 of 75, 34.7% | 0.21 |
| EEG | 28 of 180, 15.6% | 23 of 80, 28.8% | 0.018 |

On fMRI the two groups are not clearly apart. The EEG contrast is the one most exposed to the site mix: inside the other four sites it is 21 of 98 against between 12 and 23 of 69, a difference between −4.0 and 11.9 points. The p-values sum the tables no more probable than the observed one. Other common conventions give 0.21 to 0.27 for fMRI and 0.013 to 0.024 for EEG, by the second fresh checker's count.

**What it does not show.** It does not show that the low-rate sites are right and the others wrong, or the reverse. Sites differ at once in enrolment, technique, number of paradigms, time since injury and earlier publication. That Columbia and Paris ran EEG alone is read from Tables S2 and S3 of the appendix and is stated in no sentence. The splits by technique inside the four sites depend on it. The 9.8% share and the bound come from subtracting Table S7 from the site totals of Figure S1. The bound uses no assumption about those sites beyond their sample sizes. A fresh reviewer reached the same figures [before this item was written](../../docs/replications/20261218-617bfc/one/addendum.md) (section A5.7).
