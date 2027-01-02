---
id: c-indoor-bodies-by-time
kind: computed
question: q-anomalies-tukdam-baseline
statement: Among the 412 bodies found indoors in the spreadsheet of Ceciliason and colleagues (2021), 6 of the 7 dead 27 days or more have a decay score of 13 or less on the paper's scale from 0, which the paper places at or before the bloating stage. All 7 lie below the 95 in 100 interval of the corrected model of Megyesi and colleagues, with the scores raised by three and summed temperature taken as 21 °C for each day since death plus 5 °C for each day in the morgue.
calc: {script: calc/indoor_bodies_by_time.py, key: n_27d_at_or_before_bloating, value: 6, rel_tol: 1.0e-06}
depends_on: [r-ceciliason-indoor-scores-by-time, r-ceciliason-indoor-412-cases, r-smith-megyesi-corrected-model]
created: {session: 20270102-fb6341, by: founder, date: 2027-01-02}
checks:
  - type: recomputed
    result: pass
    of: sb5acbb7ec
    session: 20270102-fb6341
    by: founder
    date: '2027-01-02'
    fresh_context: true
    note: 'Fresh-context reviewer, computing from the owner''s copy of the spreadsheet with own code before opening the item''s body or the ledger''s scripts, apart from two body lines naming the cut points. Read ''below the interval'' as: the body''s summed temperature, 21 times days plus 5 times morgue days, exceeds 10^(0.00155 s² + 1.81 + 2.00 × 0.201) with s the score plus three. Own counts for bodies dead at least 8, 12, 14, 27, 30 and 37 days: 53, 32, 25, 7, 5 and 3 bodies; 51, 30, 23, 6, 4 and 2 with 13 or less; 33, 28, 21, 7, 5 and 3 below the interval with the shift; 51, 32, 25, 7, 5 and 3 with no shift. These equal the statement, the calc value of 6, the body''s table and the script''s output. The seven exceed the bound by factors of 1.5 to 3.6, and it is still seven of seven at room temperatures from 18 to 23 °C. The script''s 53 rows equal the spreadsheet''s and the extraction script reproduces them. The script meets the rules and gave byte-identical output twice. On the reading: both sentences follow from the counts. Loose or left out: the seven span 27 to 106 days, so ''four to five weeks'' misdescribes them, the model runs ahead of the whole late file and not only of seven bodies, and a low score after weeks may reflect drying, which the file does not record.'
---

The script holds the 53 bodies dead 8 days or more, as listed in `r-ceciliason-indoor-scores-by-time`, and counts them. `calc/extract/ceciliason_rows.py` shows how the rows were taken from the authors' file.

**What is computed.** For bodies dead at least 8, 12, 14, 27, 30 and 37 days: how many there are, how many have a score of 0, of 8 or less, of 10 or less and of 13 or less, and how many lie below the interval of the corrected model (`r-smith-megyesi-corrected-model`). The days, the cut points and the rule for reading the result were committed to the log before any row of the file was read.

| Dead at least | Bodies | 13 or less | Below the model's interval | Below it with no shift |
|---|---|---|---|---|
| 8 days | 53 | 51 | 33 | 51 |
| 14 days | 25 | 23 | 21 | 25 |
| 27 days | 7 | 6 | 7 | 7 |
| 30 days | 5 | 4 | 5 | 5 |
| 37 days | 3 | 2 | 3 | 3 |

**Choices made.** The cut at 13 is the top of what the paper calls the bloating stage, "approximately TBS 10 to 13". The room is taken as 21 °C for every day since death and the morgue as 5 °C. The Swedish scores are raised by three to reach the model's scale, which works against the result: with no shift more bodies fall below the interval. The interval is the one of `c-megyesi-room-temperature-scores`.

**What it shows.** Among ordinary bodies found in homes 27 days or more after death, being at or before the bloating stage was the usual state in this file: six of seven, which is all four dead 27 to 34 days and two of the three dead 38 to 106 days. The standard model ran ahead of every one of those seven. It also ran ahead of the late rows as a whole: 33 of the 53 bodies dead 8 days or more lie below its interval and none lies above its central value, so this is a misfit of the model indoors and not a feature of seven bodies. The interval is the model's range of summed temperature for a given score, read here the other way round. This replaces the deduction in `c-megyesi-room-temperature-scores`, which had only the paper's text, with a count.

**What it does not show.** How common such a course is among all deaths, since bodies found late may be the slow ones. Whether the two bodies of the forensic report were slower than these, since those two were never scored on this scale, and since their late onset of odor has no counterpart in the file. A low score after weeks may belong to a body that dried, which the file does not record. Seven bodies are few, and the times since death rest on when the person was last known alive.
