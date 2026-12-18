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
---

Run `python3 calc/target_design.py`. The [proposed effect](h-hidden-target-rate.md) sets a benchmark. No observational counts enter. Assume independent trials with a common hit rate per site, no optional stopping and equal numbers of eligible responses per site. When the target is uniform, independent of guessing and concealed, even a favorite answer has a one-in-ten chance. The calculation searches every positive sample size in order. For each, take the smallest integer hit threshold whose binomial upper tail under chance is at most 0.05. Check whether the upper tail at a one-in-five hit rate is at least 0.90. Thresholds are deterministic.

**Decision rule for this example.** Fix 109 eligible responses at each of two independent sites. At either site, 17 or more hits has chance tail 0.0432. Require this at both sites for replicated excess. At most 14 hits has lower tail 0.0352 under the one-in-five benchmark. Consistently low counts at both sites challenge that benchmark. Report results per site, including disagreements, and provide exact intervals. Intermediate or discordant counts call for reporting uncertainty. A result can exceed chance while falling short of the proposed effect.

| Assumed hit rate at each site | Chance both sites reach 17 |
|---|---:|
| 0.15 | 0.222 |
| 0.20 | 0.812 |
| 0.25 | 0.987 |

These are design operating characteristics. The single-hit criterion in [the posted forecast](../../forecasts/fc-hidden-target-hit-2035.md) would be met almost surely by chance under this many ten-way guesses. Existing studies may have different protocols. Never apply these thresholds retrospectively to free recall, guesses of fruit names or counts of arrests. Shared leakage, selective exclusions or correlated trials invalidate the model. An actual prospective study would need independent ethical and clinical review and feasibility data.
