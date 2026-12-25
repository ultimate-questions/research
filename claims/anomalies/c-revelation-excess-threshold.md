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

Run `python3 calc/revelation_thresholds.py`. It uses exact fractions and no input from any source.

**What is computed.** Two arms hold n scored statements each. In one, k pass all five gates of [the rule](../../questions/q-anomalies-revelation.md). In the comparison arm, c pass. If the k + c passing statements fell on the two arms by chance alone, the probability that the first arm holds k or more of them is the tail of the hypergeometric distribution. The script finds the smallest k for which that tail is at or below a level.

| Arm size | Passing in the comparison arm | Smallest count for 0.05 | Smallest count for 0.01 |
|---|---:|---:|---:|
| 30 | 0 | 5 | 7 |
| 30 | 1 | 7 | 9 |
| 30 | 2 | | 11 |

With 30 in each arm and none in the comparison arm the tail is 0.056 at 4, 0.026 at 5, 0.012 at 6 and 0.0053 at 7.

**Choices made.** Thirty per arm is five statements from each of six traditions. The level 0.01 is a convention this project sets before any case is scored. The test is one-sided because the question is whether texts held to be revealed do better.

**What it does not show.** The test treats statements as separate draws. Statements from one book, one author or one school of readers are not separate, so the true chance of a given excess is larger than the tail says, and the count is a lowest bar and not a proof. It says nothing about whether the gates were applied alike in the two arms, which is what the second scorer is for. It does not apply to a single survivor, which the rule judges by its counted frequency.
