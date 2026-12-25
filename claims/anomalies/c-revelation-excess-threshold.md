---
id: c-revelation-excess-threshold
kind: computed
question: q-anomalies-revelation
statement: With 30 scored statements in each of two arms and no statement passing in the comparison arm, the one-sided exact test of Fisher falls to 0.01 or below only from 7 passing statements in the other arm, and to 0.05 or below from 5. With one passing in the comparison arm the counts are 9 and 7. With none passing in the comparison arm the count for 0.01 is 6 for arms of 10 to 19 statements and 7 for arms of 20 to 300.
calc: {script: calc/revelation_thresholds.py, key: n30_c0_p01, value: 7, rel_tol: 1.0e-06}
depends_on: []
created: {session: 20261225-4cf972, by: founder, date: 2026-12-25}
checks: []
---

Run `python3 calc/revelation_thresholds.py`. The counts use exact fractions. No input comes from a source.

**What is computed.** Two arms hold scored statements with a definite verdict under [the rule](../../questions/q-anomalies-revelation.md). In one arm k survive all five gates. In the comparison arm c survive. If the k + c survivors fell on the two arms by chance alone, the probability that the first arm holds k or more of them is the tail of the hypergeometric distribution. The script finds the smallest k for which that tail is at or below a level.

| Statements in the first arm | In the comparison arm | Survivors in the comparison arm | Smallest count for 0.05 | Smallest count for 0.01 |
|---:|---:|---:|---:|---:|
| 30 | 30 | 0 | 5 | 7 |
| 30 | 30 | 1 | 7 | 9 |
| 30 | 30 | 2 | | 11 |
| 30 | 10 | 0 | | 13 |
| 10 | 30 | 0 | | 4 |

With 30 in each arm and none in the comparison arm the tail is 0.056 at 4, 0.026 at 5, 0.012 at 6 and 0.0053 at 7.

**How often the test would find a real excess.** If each of 30 statements survived with a fixed true probability and none survived in the comparison arm, 7 or more would survive with this probability:

| True probability that a statement survives | Probability of 7 or more of 30 |
|---:|---:|
| 0.05 | 0.0006 |
| 0.10 | 0.026 |
| 0.20 | 0.39 |
| 0.30 | 0.84 |

So the test sees an excess only if about a fifth or more of the most cited statements are survivors. A smaller true share would most often go undetected, and a count below 7 is not evidence that there is no excess.

**A single survivor.** The rule asks that the upper bound on its frequency, times its number of chances, be at most 0.01. With no member of a reference class of m having come true, the one-sided upper bound at the 0.05 level is 1 − 0.05^(1/m). The smallest class that meets the rule is 299 members for one chance, 2,995 for ten and 29,956 for a hundred.

**Choices made.** Thirty per arm is five statements from each of six traditions. The levels 0.01 and 0.05 are conventions this project sets before any case is scored. The test is one-sided because the question is whether texts held to be revealed do better.

**What it does not show.** The test treats statements as separate draws. Statements from one book, one author or one school of readers are not separate, so the true chance of a given excess is larger than the tail says, and the count is a lowest bar and not a proof. It says nothing about whether the gates were applied alike in the two arms, which is what the second scorer is for.
