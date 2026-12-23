---
id: r-park-answer-counts
kind: record
question: q-death-identity
statement: Park's public answer distributions for USEWWW* report Yes for 1,039 of 1,052 Wave 1 participants and all 1,052 Opus interview simulations.
evidence:
- source: park_osf_2026
  locator: 2026-11-15r archive. analysis/out/public_aggregates/item_moments.csv, participants and interview rows keyed USEWWW*. Opus Figure 2 data/question_master/gss/main.csv, USEWWW* and POSSLQ/Y. ops/export_public_aggregates.py §1b, analysis/task_metrics.py code and gss_coded, analysis/item_types.py ESCAPE_LAST and option_code, analysis/new_model.py RUNS.
  quote: Other than for e-mail, do you ever use the Internet or World Wide Web?
created:
  session: 20261223-1b1e75
  by: founder
  date: 2026-12-23
checks: []
---

The four frequency vectors following the hit counts in [the table](../../calc/answer_pairing.py) correspond to participants at Wave 1, interview, demographic and combined simulations. Use the distribution field from `analysis/out/public_aggregates/item_moments.csv`, with sets participants, interview, demographic and composite. Use integer option indices in the order in `analysis/paper_pipeline_opus55/figure2/data/question_master/gss/main.csv`. An unobserved option has zero count. The listed options on each item remain distinct under the flag export's text normalisation.

The coding for dispersion omits a final response such as “Inapplicable” on eight scored items listed in ESCAPES. For those items the input table restores that single category by subtracting the published coded total from the answered count (share_answered times 1,052, or 1,052 at Wave 1). This reconstruction assumes all answered cells use a listed option. On the remaining items the reported counts sum to the answered total without that step. Missing model responses have no category and contribute zero matches. The [sensitivity check](c-death-interview-share.md) omits every restored item and every item with a missing prediction.

For example, on USEWWW* (“Other than for e-mail, do you ever use the Internet or World Wide Web?”), options Yes and No, the human vector is [1039, 13] and the interview vector [1052, 0]. The same survey also asks whether the participant lives with a partner (POSSLQ/Y), with four response options. See [study quality and scoring](r-park-score-grid.md). These are public aggregates from the same sample. No personal responses or independent observations were obtained.
