---
id: t-test-the-validator
title: Plant errors and see whether the framework catches them
type: infra
targets:
- q-access-validation
skill: null
status: open
priority: 1
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
---

docs/validation.md claims the checks catch certain kinds of error. That claim should be tested.

## Definition of done

- On a scratch branch, plant ten errors of different kinds: a wrong number in a record, a misquoted source, an invalid proof step, an incoherent credence set, a self-approved check.
- Record which ones `python3 tools/uq.py validate`, `uq.py guard` and the review skills catch.
- Open tasks for every miss.

A first round was run in the seed session by an agent that had not seen the framework being written. It found about twenty ways past the tool. Most are closed and have unit tests. The ones still open are listed in docs/failure-modes.md and have tasks. This task stays open for a second round by someone else.

Session 20261217-30d7f4 tested fourteen cases under the owner's handle. See [results and remaining gaps](../docs/audit-20261217.md). An independent contributor should use new cases and a concealed key. The two citation misses feed into t-blind-source-trial.
