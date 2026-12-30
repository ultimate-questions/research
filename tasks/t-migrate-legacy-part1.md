---
id: t-migrate-legacy-part1
title: Migrate the legacy evidence review of anomalous experiences into records
type: map
targets:
- q-anomalies
- q-death
skill: add-claim
status: open
priority: 1
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
---

The legacy report (legacy/report-fa.html, Persian) reviews about 25 evidence dossiers: near-death and out-of-body studies, ganzfeld and precognition, mediumship, prayer trials, prophecy, sleep paralysis and spirit encounters, reincarnation cases, psychedelics and meditation. Only four of them are in the ledger.

## Definition of done

- One record per study or dataset the report relies on, each with a source key that already exists in sources/legacy.yaml and a locator.
- Each record linked from the hypothesis it bears on, with a direction.
- No credences added. That is for blind assessors.

Mediumship: records were entered in session `20261226-4c1cec` under `t-mediums-blinded-studies`, from the sources themselves and not from the legacy report.

Out-of-body target tests with volunteers: records were entered in session `20261230-7804db` under `q-anomalies-obe-volunteers`, from the sources themselves and not from the legacy report. The source keys `weiler2026` and `tart1998` in sources/legacy.yaml belong to this group. `tart1998` has not been opened.
