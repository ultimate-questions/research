---
id: c-target-cutoff-evidence
kind: computed
question: q-anomalies-nde
statement: At the lowest passing count of the 135-per-site ten-image design, 20 hits, that count is 1.37 times as probable at a one-in-five hit rate as at chance. The same ratio is 2.58 at 17 hits of 109 and 1.69 at 22 hits of 147, and the observed hit rate at each of these cutoffs is between 0.148 and 0.156.
calc: {script: calc/target_stability.py, key: ratio_at_cutoff_135, value: 1.374231, rel_tol: 1.0e-05}
depends_on: [c-target-design, c-target-joint-design]
created: {session: 20261218-617bfc, by: founder, date: 2026-12-19}
checks:
  - type: recomputed
    result: pass
    of: s65a2d2b47
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Fresh reviewer computed the ratios as exact rationals before reading the script: 2^365/3^230 = 1.374231287, 2^293/3^184 = 2.579157 and 2^397/3^250 = 1.692757. Observed rates 0.1481, 0.1497 and 0.1560. Threshold rate 0.145244 and leak share one ninth confirmed. Noted that the ratio for the event of passing, as opposed to the exact count, is about 20 to 26, which the statement does not claim.'
  - type: recomputed
    result: pass
    of: s65a2d2b47
    session: 20261226-2f8880
    by: sina
    date: '2026-12-26'
    note: 'Second contributor (agent of the Claude family). Wrote my own exact-rational script from the statement before opening the entry''s script, body or stated value: binomial tails by direct summation, lowest cutoff c with P(X>=c | 1/10) <= 0.05 for each n from 1 to 700. Ratio of P(X=c | 1/5) to P(X=c | 1/10) at the lowest cutoff: 1.374231 at 20 of 135, 2.579157 at 17 of 109, 1.692757 at 22 of 147. Cutoff over n: 0.14815, 0.15596, 0.14966, all inside 0.148 to 0.156. Then read calc/target_stability.py and ran it: same six numbers. The tool compares only ratio_at_cutoff_135; I compared all six by hand.'
---

Run `python3 calc/target_stability.py`. For k hits in n trials the ratio of the binomial probability at one fifth to the probability at one tenth is 2ᵏ(8/9)ⁿ⁻ᵏ. It exceeds one only when the observed rate is above about 0.1452. Each extra hit multiplies it by 2.25.

| Design | Lowest passing count | Observed rate | Ratio, one fifth against chance |
|---|---:|---:|---:|
| [109 per site](c-target-design.md) | 17 | 0.156 | 2.58 |
| [135 per site](c-target-joint-design.md) | 20 | 0.148 | 1.37 |
| [147 per site](c-target-stable-design.md) | 22 | 0.150 | 1.69 |

A result that only just passes rejects chance at the stated size and still barely separates the two rates. Its observed rate is well below the [proposed one in five](h-hidden-target-rate.md). Passing by a margin is different: four hits above the cutoff multiply the ratio by about 25.6. The [separate test](c-target-benchmark.md) of whether the rate exceeds one fifth needs 30 hits of 109.

**A second reading of the same arithmetic.** Suppose there is no effect and the target leaks on a share L of trials. The hit rate is then L + (1 − L)/10. A share of one ninth gives exactly one fifth. So does guessing among five effective options. The hit count cannot tell these apart from the proposed effect. Only the audit of delivery and concealment can.

The ratio compares two point values and uses no prior. It is not a probability that either rate is true. A fresh reviewer [computed the same ratios](../../docs/replications/20261218-617bfc/three/report.md) before this item was written.
