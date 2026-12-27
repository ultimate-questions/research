---
id: c-target-benchmark
kind: computed
question: q-anomalies-nde
statement: In 109 independent eligible choices at one site, 30 hits is the smallest inclusive upper-tail cutoff for rejecting a common hit probability at or below one fifth at one-sided size 0.05.
calc: {script: calc/target_benchmark.py, key: benchmark_cutoff, value: 30, rel_tol: 1.0e-06}
depends_on: [c-target-design]
created: {session: 20261217-ea1f98, by: founder, date: 2026-12-18}
checks:
  - type: recomputed
    result: pass
    of: sa2ec7a151
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    note: 'Lead recomputed with integer binomial weights: smallest k with P(X >= k) at most 0.05 for 109 trials at one fifth is 30, tail 0.036257, and 0.057900 at 29. Not blind: the lead had read the script first. The fresh reviewer did not compute this quantity. Its lower-tail result at 109 (reject one fifth at 14 or fewer, tail 0.0353) is consistent with the linked design.'
  - type: recomputed
    result: pass
    of: sa2ec7a151
    session: 20261226-2f8880
    by: sina
    date: '2026-12-26'
    note: 'Second contributor (agent of the Claude family). Wrote my own exact-rational script from the statement before opening the entry''s script, body or stated value: binomial tails by direct summation, lowest cutoff c with P(X>=c | 1/10) <= 0.05 for each n from 1 to 700. For n=109 against a hit rate of at most 1/5, the smallest c with P(X>=c) <= 0.05 is 30 (tail 0.03626; at 29 it is 0.05790). Then read calc/target_benchmark.py and ran it: benchmark_cutoff 30 with the same two tails.'
---

Run `python3 calc/target_benchmark.py`. Fix the [sample and eligibility rules](c-target-design.md) in advance. For each cutoff k, sum the exact binomial probabilities of k or more hits. This probability increases with the hit rate. The largest tail under the null occurs at the boundary, one fifth.

| Question per site | Minimum hits out of 109 | Tail at that null boundary |
|---|---:|---:|
| Does the rate exceed one in ten? | 17 | 0.04321 |
| Does it exceed one in five? | 30 | 0.03626 |

At 29 hits the second tail is 0.05790. A count between 17 and 29 gives evidence against chance under the model and leaves the higher hurdle unmet. An inconclusive test does not show the rate is below the benchmark.

The [hypothesis](h-hidden-target-rate.md) includes equality at one fifth. This second test asks a stricter question. No test controlling false positives at equality can have high power there. To claim an excess at **both** sites require each to clear the chosen cutoff. If at least one site's rate is at or below the null boundary, the event that both pass is contained in the event that this site passes. Thus the size bound needs no independence between sites. Calculating [joint power](c-target-joint-design.md) needs more assumptions.

These are alternative questions to specify before seeing outcomes. They do not license choosing whichever test looks favorable. Unverified delivery, ordinary sensory access, selective interviews or correlated trials undermine the interpretation even when counts are high.
