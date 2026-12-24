---
id: t-continuation-session-tier
title: Stop a continued session from counting as a different session for its own earlier work
type: infra
targets: []
skill: null
status: open
priority: 2
created: {session: 20261223-116603, by: founder, date: 2026-12-23}
---

## What happened

Session `20261223-ccb977` was still working when its branch was merged into the default branch at an early commit, with its log still the empty template. From then on the guard rejects anything new filed under that session, which is right. The work went on in one unbroken conversation, so the rest was re-filed under a continuation session, `20261223-116603`.

That exposed a gap in how independence is computed. `Ledger._tier` in `tools/uq.py` compares a check's session with the sessions of the item's authors. A check recorded by the continuation on an item that the first part wrote, and that the continuation did not revise, has a session that is not among the authors' sessions. The tool counts it at tier 2, "in a different session". In fact it was made by a subagent dispatched from the same conversation that wrote the item, which is tier 1 by `docs/validation.md`.

Five source checks were in that position: on `r-bousso-entropy-production`, `r-romani-maximum-mass-bound`, `r-smolin-mass-limit-2012`, `r-smolin-master-prediction` and `r-vilenkin-lambda-black-holes`. They were carried out and passed. They were withdrawn before the change was committed so that the tool would not report them at a tier they did not have. The log of `20261223-116603` says so. Those five records still need a source check.

The same gap would let a contributor raise their own items on purpose: write, merge, then check under a new session id from the same context. Tier 2 is meant to rest on a context that did not write the item. A new id does not give that.

## Definition of done

One of these, with a unit test in `tools/tests`:

- A session can declare in the front matter of its log that it continues another, for instance `continues: 20261223-ccb977`. `_tier` then treats the two as one session for every item either of them wrote or revised. `uq.py session start` gets a `--continues` option that writes the field. The guard rejects a `continues` that names a session of another contributor.
- Or the guard lets a session that is still open add to its own log once after an early merge, so that a continuation id is not needed. This is the weaker fix because it loosens a rule that protects history.

Then decide whether the five withdrawn checks may be recorded as tier 1 under the continuation, and say so in the log of the session that does it.

Changes to `tools/` are flagged for human review.
