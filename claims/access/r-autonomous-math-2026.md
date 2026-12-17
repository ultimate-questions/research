---
id: r-autonomous-math-2026
kind: record
question: q-access-validation
statement: A 2026 preprint describes Aletheia, an AI system for research mathematics built from a generator, a verifier and a reviser that interact until the verifier approves a solution. It works in natural language from end to end, uses no formal proof assistant and had its results graded by human experts.
evidence:
- source: aletheia2026
  locator: Section 2, p. 3 (architecture, natural language); Fig. 2 (grading by human experts); p. 21 (formal verification)
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
checks:
  - type: source-verified
    result: fail
    of: s0034dfbf5
    session: 20261217-30d7f4
    by: founder
    date: '2026-12-17'
    note: Opened https://arxiv.org/pdf/2602.10177 (v3). Section 2 p. 3 explicitly adds “or until the attempts reach a preset (hyperparameter) limit.” Stopping need not mean verifier approval. State both exits. Figure 2 describes human grading for that evaluation. Page 21 discusses limits of formal verification. Avoid generalising those claims to all outputs. No withdrawal seen in arXiv history. External replications not searched.
---

The paper says of four solutions to Erdős problems that they were "verified semi-autonomously using both AI grading and human experts". It names formal verification as a limitation: such systems "are not yet capable of even formulating the questions of interest on most research frontiers". Each of the three parts calls the same base model, so the verifier is not a second model. Relevant because it shows where validation went when formal checking was not available: to a verifier inside the system and to human experts. It did not disappear.
