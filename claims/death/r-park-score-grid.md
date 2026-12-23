---
id: r-park-score-grid
kind: record
question: q-death-identity
statement: The Park public tables report same-answer fractions against Wave 1 for 1,052 participants per item on the 150 scored GSS items for retest and the Opus 5.5 interview, demographic and combined runs.
evidence:
- source: park_osf_2026
  locator: 2026-11-15r archive. analysis/public_checks/recompute_accuracy.py opening description, EXCLUDED_QS, OPUS, run_items and main steps 1–2. ops/export_public_flags.py functions unify, flags and grid. Two CSVs in analysis/out/public_aggregates named below.
  quote: an unanswered cell counts as wrong
- source: park_simulations_v4
  locator: v4 PDF. SI §9.2 Table S5, GSS columns and caption. SI §5 The General Social Survey, pp. 17–18.
  quote: N = 1,052 per cell for the GSS
created:
  session: 20261223-1b1e75
  by: founder
  date: 2026-12-23
checks: []
---

The first count vector on each line of [the input table](../../calc/answer_pairing.py) records exact hits in this order. Two-week retest, interview, demographic, survey plus interview. Read `analysis/out/public_aggregates/gss_item_retest.csv` (share_same) and `gss_item_accuracy.csv` (accuracy). Keep repeat 0 for final_opus55_interview, final_opus55_demographic and final_opus55_composite. Remove EXCLUDED_QS in the cited check script. Recover integers by multiplying each share by its n_people and rounding to nearest. All residuals were below 0.0000001 of a count. Missing responses score zero and stay in the denominator. The export lowercases, trims and straightens curly quotes before matching.

I compared each rate with the corresponding Wave 1 column in the Opus Figure 2 `gss_filtered/analysis/construct_level.csv` within its two-decimal rounding. See [the source comparison](c-death-item-key.md) for the overall cross-check. The packet is another analysis product from the same researchers. The underlying participants' data were outside this check.

See [study design](r-park-retest.md), [item selection](r-park-items.md), [interview settings](r-park-interview.md) and [disclosures](r-park-combined.md). Sampling, the item filter, prompts and model settings matter. The combined condition was exploratory. Blinding of the original collectors was not established. No independent replication or prospective classification test is claimed.
