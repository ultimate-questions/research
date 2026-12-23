---
name: compare-explanations
description: Design a test that separates rival answers to a fundamental question, organise independent sessions or determine what remains undecidable. Use before a new research cycle, a partition or a synthesis.
---

# Compare explanations

Read `docs/inquiry.md` and `docs/evidence.md`. Work on one question at a time. Keep the opening blind. Run `python3 tools/uq.py compare <q-id>`. Inspect the linked items and their dependencies. This report deliberately omits estimates.

1. Write the exact claim, scope, strongest rival, ordinary explanation and a case where both accounts fit. Name the observation, proof or declared value premise that would change the answer. If there is none, record the unresolved distinction and stop.
2. Try to construct a world where two answers hold and one where none holds. Add a partition only if you can exclude both possibilities under common definitions and conditioning. Never normalise overlapping claims.
3. Use the plan template in `docs/inquiry.md`. For a prospective test, commit it in the current log **before** a later session opens the held-out material. For evidence already seen, label the comparison retrospective. Pass the source identifiers and extraction criteria to a new session without your preferred explanation or estimates.
4. Trace each evidence stream to its underlying sample, assumptions or proof. Record overlap, adverse results and failed searches. Use `add-claim`, `verify-sources`, `formalize-argument`, `check-faithfulness`, `add-calc` or `forecast` for the actual ledger work. A design alone earns no check.
5. Ask a later session to work out the strongest alternative, including how the apparent result could arise in its absence. For blind assessment use `assess-blind` before opening any pools. A critic exposed to other estimates cannot assess blind.
6. Report what survived, what changed, what remains underdetermined and the next test or stopping reason. Use `synthesize` only when the evidence warrants it. Finish the log with a concrete handoff.
