---
id: c-target-joint-design
kind: computed
question: q-anomalies-nde
statement: In the independent ten-image design, 135 eligible choices per site is the smallest equal fixed sample with a deterministic upper-tail cutoff of size at most 0.05 per site at chance and at least 0.90 probability that both sites pass when each true hit rate is one fifth.
calc: {script: calc/target_benchmark.py, key: joint_per_site, value: 135, rel_tol: 1.0e-06}
depends_on: [c-target-design]
created: {session: 20261217-ea1f98, by: founder, date: 2026-12-18}
checks:
  - type: recomputed
    result: pass
    of: s5ba87e245
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    note: The fresh reviewer, who had not seen this item or its script, derived 135 per site, cutoff 20, per-site size 0.0484 and joint power 0.9045 as reading C in docs/replications/20261218-617bfc/three/report.md section 3. It also got 466 with 58 at a rate of 0.15 and 69 with 12 at 0.25. The lead's integer recomputation gives 135, 20 and 0.904463. The lead had read the script.
  - type: red-team
    result: pass
    of: s5ba87e245
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    note: 'Attacked with the fresh derivation in docs/replications/20261218-617bfc/three/report.md. The statement stands as worded. As a plan it is knife-edged: with the cutoff re-derived, joint power is below 0.90 at 136 to 140 and 144 to 146, and the first sample that is safe for every larger one is 147 with 22 hits (c-target-stable-design). At the cutoff of 20 hits the count is 1.37 times as probable at one fifth as at chance (c-target-cutoff-evidence). A target leak on one ninth of trials with no effect gives the same hit rate as the alternative.'
  - type: recomputed
    result: pass
    of: s5ba87e245
    session: 20261226-2f8880
    by: sina
    date: '2026-12-26'
    note: 'Second contributor (agent of the Claude family). Wrote my own exact-rational script from the statement before opening the entry''s script, body or stated value: binomial tails by direct summation, lowest cutoff c with P(X>=c | 1/10) <= 0.05 for each n from 1 to 700. Smallest n with (power at 1/5) squared >= 0.90 is 135, cutoff 20, joint probability 0.90446. Then read calc/target_benchmark.py and ran it: joint_per_site 135, joint_cutoff 20, joint_power 0.90446, per-site size 0.04836. The squaring assumes the two sites are independent and share the hit rate, as the statement says.'
---

Run `python3 calc/target_benchmark.py`. Keep the [original protocol](c-target-design.md) and require the power target for **both successes together**. For each candidate sample size from one upward, choose the lowest hit count with a chance tail at most 0.05. A higher cutoff cannot increase power. Square the tail at one fifth for two independent sites. Search every sample size because discreteness can make power decrease at the next size.

| Eligible choices per site | Hits required at each | Chance tail per site | Power for both at one fifth |
|---:|---:|---:|---:|
| 109 | 17 | 0.04321 | 0.81166 |
| 135 | 20 | 0.04836 | 0.90446 |

The first design meets its original single-site objective. In that design the probability of two passes when both sites are independently guessing is about 0.00187. If one site guesses while the other always succeeds, the probability rises to 0.04321. Designing only for two guessing sites could allow an unacceptably high false replication rate in the latter case.

The script also repeats the [first reviewer’s sensitivity tests](../../docs/replications/20261217-ea1f98/A/extraction.md#hypothetical-benchmark) at hit rates of 0.15 and 0.25. The `joint_null_only` results illustrate the weaker alternative. For example, at one fifth this would require just 10 hits in 75 attempts per site. A single site guessing has about a 0.214 chance of passing that rule. Squaring that chance conceals the risk when only one site guesses.

This is a prospective calculation conditional on independent trials within and across sites, complete reporting and a fixed rule. It counts eligible responses. Recruitment needs would also depend on survival, cue delivery and completion. The true hit rate is an input to the power calculation. [Testing the magnitude of an effect](c-target-benchmark.md) is a separate decision.
