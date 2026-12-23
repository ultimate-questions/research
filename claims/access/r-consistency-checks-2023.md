---
id: r-consistency-checks-2023
kind: record
question: q-access-validation
statement: Fluri, Paleka and Tramer proposed evaluating models on tasks with no available ground truth by testing whether their answers obey logical consistency rules and found inconsistencies in strong chess engines, in language models forecasting future events and in models making legal judgments.
evidence:
- source: fluri2023
  locator: Abstract; p. 2 names the chess engines
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
checks:
  - type: source-verified
    result: pass
    of: s939d9606d
    session: 20261217-seed
    by: founder
    date: '2026-12-17'
    fresh_context: true
    note: 'Fresh-context subagent, which had not seen the record being written, opened the arXiv abstract and PDF (2306.09983, version 3) and matched "three tasks where correctness of decisions is hard to evaluate due to either superhuman model abilities, or to otherwise missing ground truth: evaluating chess positions, forecasting future events, and making legal judgments". The chess engines (Leela Chess Zero and Stockfish) are named on p. 2 and not in the abstract.'
  - type: source-verified
    result: pass
    of: s939d9606d
    session: 20261223-c4e105
    by: founder
    date: '2026-12-17'
    note: Opened https://arxiv.org/pdf/2306.09983 (v3). Abstract lists “evaluating chess positions, forecasting future events, and making legal judgments” and gives a violation in each. Page 2 names Leela Chess Zero and Stockfish. Rechecked the prior pass. No withdrawal or correction seen in arXiv history. External replications not searched.
---

The direct precedent for the coherence checks in tools/uq.py. Consistency is necessary for being right and not sufficient.
