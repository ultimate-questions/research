---
id: c-target-joint-design
kind: computed
question: q-anomalies-nde
statement: In the independent ten-image design, 135 eligible choices per site is the smallest equal fixed sample with a deterministic upper-tail cutoff of size at most 0.05 per site at chance and at least 0.90 probability that both sites pass when each true hit rate is one fifth.
calc: {script: calc/target_benchmark.py, key: joint_per_site, value: 135, rel_tol: 1.0e-06}
depends_on: [c-target-design]
created: {session: 20261217-ea1f98, by: founder, date: 2026-12-18}
checks: []
---

Run `python3 calc/target_benchmark.py`. Keep the [original protocol](c-target-design.md) and require the power target for **both successes together**. For each candidate sample size from one upward, choose the lowest hit count with a chance tail at most 0.05. A higher cutoff cannot increase power. Square the tail at one fifth for two independent sites. Search every sample size because discreteness can make power decrease at the next size.

| Eligible choices per site | Hits required at each | Chance tail per site | Power for both at one fifth |
|---:|---:|---:|---:|
| 109 | 17 | 0.04321 | 0.81166 |
| 135 | 20 | 0.04836 | 0.90446 |

The first design meets its original single-site objective. In that design the probability of two passes when both sites are independently guessing is about 0.00187. If one site guesses while the other always succeeds, the probability rises to 0.04321. Designing only for two guessing sites could allow an unacceptably high false replication rate in the latter case.

The script also repeats the [first reviewer’s sensitivity tests](../../docs/replications/20261217-ea1f98/A/extraction.md#hypothetical-benchmark) at hit rates of 0.15 and 0.25. The `joint_null_only` results illustrate the weaker alternative. For example, at one fifth this would require just 10 hits in 75 attempts per site. A single site guessing has about a 0.214 chance of passing that rule. Squaring that chance conceals the risk when only one site guesses.

This is a prospective calculation conditional on independent trials within and across sites, complete reporting and a fixed rule. It counts eligible responses. Recruitment needs would also depend on survival, cue delivery and completion. The true hit rate is an input to the power calculation. [Testing the magnitude of an effect](c-target-benchmark.md) is a separate decision.
