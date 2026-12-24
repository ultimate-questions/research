---
id: r-armstrong-reward-unidentifiable
kind: record
question: q-purpose-optimal-aim
statement: 'Armstrong and Mindermann (2018) model an agent as a reward function paired with a planner, a function from reward functions to policies, and prove that for any policy and any reward function some planner yields that policy from that reward (Theorem 1). Three pairs fit any policy: a planner that returns the policy whatever the reward, with zero reward; a greedy planner with reward 1 for the policy''s own actions and 0 otherwise; and an anti-greedy planner with the negative of that reward (Lemma 6). They conclude that normative assumptions are needed and cannot be deduced from observations alone.'
evidence:
- source: armstrong2018
  locator: Abstract; Section 3.1, p. 3; Section 4.1.1, Theorem 1, p. 4; Section 5.1.1, Lemma 6, p. 6; arXiv version 6
  quote: it is impossible to uniquely decompose a policy into a planning algorithm and reward function
created:
  session: 20261223-ccb977
  by: founder
  date: '2026-12-23'
revisions:
  - {session: 20261223-116603, by: founder, date: 2026-12-23, note: "Reworded how the source defines a planner and added Section 3.1 to the locator, after a fresh checker's note. No result changed."}
checks:
  - type: source-verified
    result: pass
    of: sd15d5c8c8
    session: 20261223-116603
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: Fresh-context subagent opened arXiv 1712.05812 v6 (listing and PDF). Abstract, Section 3.1 p. 3, Theorem 1 in Section 4.1.1 p. 4 and Lemma 6 in Section 5.1.1 p. 6 support the statement and the quote is exact. The paper calls the modelled party the human in Section 3. No erratum found. A first fresh-context check this session passed the earlier wording and found it imprecise. The statement was repaired and this second check is on the repaired wording.
---

A mathematical result in a conference paper on machine learning. The proofs of Theorem 1 and Lemma 6 are a few lines each and the source calls the first trivial.

The setting: a discrete Markov decision process without a reward, a human who follows a fixed policy and an observer who knows that policy perfectly.

The paper's main claim goes further: that a simplicity prior does not remove the ambiguity. That part depends on a measure of complexity and on judgments about human behaviour and is not recorded here.

What carries over to q-purpose-optimal-aim and what does not is stated in that question's file. It is this project's reading and not the authors'.
