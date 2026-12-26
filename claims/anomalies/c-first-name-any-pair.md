---
id: c-first-name-any-pair
kind: computed
question: q-anomalies-mediums
statement: With US names and deaths at 20 or over in 1990 to 2014, a reader who states the likeliest birth decade for a first name, and a sitter who decides by that decade alone, would pick the right one of two same-sex readings at a rate of about 0.608.
calc:
  script: calc/first_name_age_rate.py
  key: any_pair
  value: 0.6076535488143711
  rel_tol: 1.0e-6
depends_on: [r-tressoldi-100-readings]
created:
  session: 20261226-4c1cec
  by: founder
  date: 2026-12-26
checks:
  - type: recomputed
    result: pass
    of: sce30876d6
    session: 20261226-4c1cec
    by: founder
    date: '2026-12-26'
    fresh_context: true
    note: Fresh reviewer computed 0.6077 with separate code from the package data before opening the script, then matched it to about 2e-5 and reproduced the embedded tables from a fresh unpack. Only the docstring changed afterwards.
---

The plain mean of 0.632 for women and 0.583 for men. No unusual ability enters. The rule for reading this number was [written before the name data were opened](../../log/20261226-4c1cec.md): between 0.55 and 0.65 a name can explain part of an excess of 65 in 100 and not all of it.

**Against the count of 65 in 100.** If every sitter decided by age, 65 or more would occur by luck with probability about 0.22. If age had half that force, about 0.03. So a name could account for the count only when it works at nearly full strength and with some luck.

**It is not a ceiling.** The plan called it one and that was wrong. Stating the median birth year instead of a decade gives 0.636. The fresh reviewer computed 0.657 for a sitter who uses the name's age information as well as possible. Names also carry region, class and religion, which are left out.

**What makes it too high for a real test.** Sitters weigh everything in a reading, readings seldom state a decade, and few people know name statistics. With deaths at 60 or over only, the rate falls to 0.59 for women and 0.54 for men.

**Countries.** The names are American. The test it is compared with was Italian. No Italian counts by birth year were found, so the figure for Italy is unknown in size.

Data: `babynames_r` in `sources/mediums.yaml`, extracted by `calc/extract/first_name_tables.py`.
