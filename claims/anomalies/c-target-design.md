---
id: c-target-design
kind: computed
question: q-anomalies-nde
statement: For one blinded choice among ten equiprobable images per independent trial, 109 eligible trials per site is the smallest fixed sample admitting a deterministic upper-tail hit-count cutoff with size at most 0.05 at chance and power at least 0.90 at a one-in-five hit rate.
calc:
  script: calc/target_design.py
  key: per_site
  value: 109
  rel_tol: 1.0e-06
depends_on: []
created:
  session: 20261217-6fe917
  by: founder
  date: 2026-12-17
checks:
  - type: recomputed
    result: pass
    of: s3f7d53208
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Before script comparison, packet A used integer binomial sums and the lead used SciPy quantiles and survival functions. First feasible n = 109 at ≥17 hits, size 0.043208 and power 0.900923. Lower cutoff 14. Checked the recurrence and the two-site power of 0.811662 at the benchmark.
  - type: recomputed
    result: pass
    of: s3f7d53208
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    note: A fresh reviewer given only the protocol (ten images, chance 1/10, alternative 1/5, size 0.05, power 0.90) and no earlier result found 109 trials, cutoff 17, size 0.04321, power 0.90092 with two exact methods (docs/replications/20261218-617bfc/three/report.md section 2). The lead then recomputed with integer binomial weights and got the same, with lower cutoff 14. The lead had seen the earlier value.
  - type: red-team
    result: pass
    of: s3f7d53208
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    note: 'Attacked through a fresh blind derivation and ten formal readings of a two-site rule. The statement stands: 109 is the smallest sample. Three weaknesses of using it as a plan: the requirement fails again at 111 to 114 and 120 (c-target-stable-design), a bare pass at 17 of 109 is only 2.58 times as probable at one fifth as at chance (c-target-cutoff-evidence), and counts of 15 or 16 reject neither rate. A normal approximation gives 102, which does not meet the requirement.'
  - type: recomputed
    result: pass
    of: s3f7d53208
    session: 20261226-2f8880
    by: sina
    date: '2026-12-26'
    note: 'Second contributor (agent of the Claude family). Wrote my own exact-rational script from the statement before opening the entry''s script, body or stated value: binomial tails by direct summation, lowest cutoff c with P(X>=c | 1/10) <= 0.05 for each n from 1 to 700. Smallest n whose lowest cutoff has power >= 0.90 at 1/5 is 109, cutoff 17, size 0.04321, power 0.90092. Then read calc/target_design.py and ran it: same n, cutoff and size. Its comment that the lowest admissible cutoff maximises power is right, and it tests every n, which matters because power is not monotone in n.'
---

Run `python3 calc/target_design.py`. The [proposed effect](h-hidden-target-rate.md) sets a benchmark. No observational counts enter. Assume independent trials with a common hit rate per site, no optional stopping and equal numbers of eligible responses per site. When the target is uniform, independent of guessing and concealed, even a favorite answer has a one-in-ten chance. The calculation searches every positive sample size in order. For each, take the smallest integer hit threshold whose binomial upper tail under chance is at most 0.05. Check whether the upper tail at a one-in-five hit rate is at least 0.90. Thresholds are deterministic.

**Decision rule for this example.** Fix 109 eligible responses at each of two independent sites. At either site, 17 or more hits has chance tail 0.0432. Require this at both sites for replicated excess. At most 14 hits has lower tail 0.0352 under the one-in-five benchmark. Consistently low counts at both sites challenge that benchmark. Report results per site, including disagreements, and provide exact intervals. Intermediate or discordant counts call for reporting uncertainty. A result can exceed chance while falling short of the proposed effect.

| Assumed hit rate at each site | Chance both sites reach 17 |
|---|---:|
| 0.15 | 0.222 |
| 0.20 | 0.812 |
| 0.25 | 0.987 |

These are design operating characteristics. The single-hit criterion in [the posted forecast](../../forecasts/fc-hidden-target-hit-2035.md) would be met almost surely by chance under this many ten-way guesses. Existing studies may have different protocols. Never apply these thresholds retrospectively to free recall, guesses of fruit names or counts of arrests. Shared leakage, selective exclusions or correlated trials invalidate the model. An actual prospective study would need independent ethical and clinical review and feasibility data.
