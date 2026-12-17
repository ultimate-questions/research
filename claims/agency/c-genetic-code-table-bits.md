---
id: c-genetic-code-table-bits
kind: computed
question: q-agency-message
statement: A table that assigns one of 21 meanings to each of 64 codons can carry at most about 281 bits.
calc:
  script: calc/genetic_code_bits.py
  key: bits
  value: 281.1
  rel_tol: 0.001
depends_on: []
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
checks: []
---

An upper bound on what could be written in the choice of code table. It ignores the constraint that the code must work.
