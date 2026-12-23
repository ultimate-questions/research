---
id: c-death-retest-floor
kind: computed
question: q-death-identity
statement: Given the first-wave option frequencies and exact retest hit counts on the 150 items, human retest agreement with the intended person exceeds agreement with other people by at least 24.36 percentage points.
calc:
  script: calc/answer_pairing.py
  key: retest_advantage_floor
  value: 0.2436221282404711
  rel_tol: 1.0e-10
depends_on:
- r-park-score-grid
- r-park-answer-counts
created:
  session: 20261223-1b1e75
  by: founder
  date: 2026-12-23
checks: []
---

## A bound without the private retest data

For one item let fᵢ be the number who first chose option i and H the number who repeat their own answer. We need an upper bound on the number of matching pairs across all first and second answers. The own-person count H is fixed, so maximising the total also maximises matches with other people.

1. Start with everyone repeating their answer. This gives Σ fᵢ² matching ordered pairs.
2. Exactly N−H people must change. Moving one response from i to a different j changes the all-pairs count by fⱼ−fᵢ. The first-wave frequencies stay fixed.
3. A person starting at i can gain at most max over j ≠ i of fⱼ−fᵢ. List that gain fᵢ times. Take the N−H largest gains, including negative ones when required.
4. Add those gains to the starting total. Subtract H and divide by N(N−1) to bound the other-person rate. Average across items.

Each changed answer can choose its destination independently in this optimisation because the second-wave margins are unspecified. The sum of the largest gains is attainable with only the stated constraints. Extra restrictions on which answers people may give could only reduce the maximum. No assumption of statistical independence between questions enters the bound.

For USEWWW*, 1,039 initial Yes and 13 No responses must produce 20 changes. At most 13 changes can be from No to Yes. Even the most favourable allocation must change seven Yes responses to No. Apply the same rule to every item with `python3 calc/answer_pairing.py`.

The maximum other-person agreement is 55.1632% against 79.5253% own agreement. The floor concerns these reported counts. It is neither a population confidence interval nor the actual unobserved retest margin. See [the comparison](c-death-interview-share.md).
