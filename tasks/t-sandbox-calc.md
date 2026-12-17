---
id: t-sandbox-calc
title: Run calc scripts in a sandbox
type: infra
targets: []
skill: null
status: open
priority: 2
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
---

`uq.py` runs each script under calc/ twice in Python's isolated mode and requires identical output. It does not stop a script from reading the network or the disk, or from writing files.

## Definition of done

- Calc scripts run with no network and a read-only view of the repository, locally and in CI.
- A test with a script that tries to write a file.
