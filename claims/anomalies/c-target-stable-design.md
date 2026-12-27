---
id: c-target-stable-design
kind: computed
question: q-anomalies-nde
statement: In the independent ten-image design with the lowest cutoff of size at most 0.05 per site, the probability that both sites pass at a one-in-five hit rate is at least 0.90 for every equal per-site sample from 147 through 700 and falls below 0.90 at 136 to 140 and 144 to 146. The single-site power requirement of 0.90 holds from 121 through 700 and fails at 111 to 114 and 120.
calc: {script: calc/target_stability.py, key: joint_stable, value: 147, rel_tol: 1.0e-06}
depends_on: [c-target-design, c-target-joint-design]
created: {session: 20261218-617bfc, by: founder, date: 2026-12-19}
checks:
  - type: recomputed
    result: pass
    of: seacc21439
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: Fresh reviewer wrote its own exact integer scan before reading the script. Same failing samples (111–114, 120 and 136–140, 144–146), same first and stable samples (109/17, 121/19, 135/20, 147/22), size 0.036265 and joint power 0.907214 at 147. No failure above 146 in an exact scan to 1000 and a floating scan to 3000. Hoeffding thresholds 527.55 and 596.54 reproduced. The saw-tooth survives other sizes, rates and power goals. The numbers 121 and 147 belong to this convention only.
  - type: recomputed
    result: pass
    of: seacc21439
    session: 20261226-2f8880
    by: sina
    date: '2026-12-26'
    note: 'Second contributor (agent of the Claude family). Wrote my own exact-rational script from the statement before opening the entry''s script, body or stated value: binomial tails by direct summation, lowest cutoff c with P(X>=c | 1/10) <= 0.05 for each n from 1 to 700. Scanned n to 700. Both-sites probability at 1/5 is first >= 0.90 at 135, fails at 136-140 and 144-146, and holds for every n from 147 to 700. Single-site power is first >= 0.90 at 109, fails at 111-114 and 120, and holds from 121 to 700. Then read calc/target_stability.py and ran it: identical lists, joint_stable 147. Both scans stop at 700; nothing here shows what happens beyond it. The tool compares only joint_stable.'
---

Run `python3 calc/target_stability.py`. The [single-site](c-target-design.md) and [two-site](c-target-joint-design.md) calculations each report the first sample that meets a power goal. Exact binomial power is a saw-tooth in the sample size. Each time the chance tail would pass 0.05 the cutoff rises by one hit and power drops. So the first sample that works is followed by samples that do not.

| Goal | First sample, cutoff | Later samples that fail | Works for every sample from |
|---|---:|---|---:|
| One site, power 0.90 | 109, 17 hits | 111 to 114, 120 | 121, 19 hits |
| Both sites pass, joint power 0.90 | 135, 20 hits | 136 to 140, 144 to 146 | 147, 22 hits |

At 147 per site with 22 hits required, the chance tail per site is 0.0363 and both sites pass with probability 0.9072 at one fifth. Adding two trials to 109 lowers single-site power from 0.901 to 0.869.

**What the scan covers.** The script checks every sample up to 700 with integer arithmetic. Beyond that an argument is needed. By Hoeffding's inequality the cutoff c satisfies c − 1 < n(0.1 + t) with t = √(ln 20 / 2n), so the probability of missing at one fifth is at most exp(−2n(0.1 − t)²). The single-site goal then holds for every sample of 528 or more and the two-site goal for every sample of 597 or more. The fresh reviewer's [own derivation](../../docs/replications/20261218-617bfc/three/report.md) used the same inequality, gave 527.6 for one site and reached the same samples with a different program. No other session has checked the argument.

**What this does not show.** A plan fixed at exactly 109 or 135 still meets its stated goal. The fragility matters when the realized number of eligible responses can differ from the plan, which is likely when eligible events are rare. The calculation keeps every assumption of the earlier ones: independent trials, verified uniform targets, no interim looks and equal samples at both sites. It says nothing about whether any effect exists.
