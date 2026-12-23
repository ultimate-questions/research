---
id: r-park-ideology-input
kind: record
question: q-death-identity
statement: The released demographic prompt builder reads the first-wave POLVIEWS answer, and the public demographic run reports perfect agreement on that scored item.
evidence:
- source: park_osf_2026
  locator: 2026-11-15r archive. experiments/configs/final_opus55_demographic.yaml context, gabm/prompts.py build_demographic_context lines 118–132, analysis/out/public_aggregates/gss_item_accuracy.csv final_opus55_demographic repeat 0 POLVIEWS and analysis/h1_preregistered.py opening comment.
  quote: 'if (v := gss("POLVIEWS")): parts.append(f"Ideologically, I describe myself as {v.lower()}.")'
- source: park_simulations_v4
  locator: v4 PDF. SI pp. 20–21, first-person descriptor and paragraph following the example. Compare main p. 6 before demographic accuracy.
  quote: We reconstruct these descriptors for our participants using their responses to the GSS.
created:
  session: 20261223-1b1e75
  by: founder
  date: 2026-12-23
checks: []
---

The run configuration enables demographic context. The builder queries wave=1, formats the ideology response in words and also draws on other fields. POLVIEWS remains in the scored set. The reported accuracy for this item is 1.0 over 1,052 demographic simulations. The archive's h1_preregistered.py also mentions the disclosure. The paper describes the descriptor in the supplement. This limits the scope of the main text's general withholding statement on page 6.

An intended input for simulation can be a poor control for independent retrieval. Treat demographic comparisons including this item as potentially advantaged. See [the omission check](c-death-interview-share.md) and [common study limitations](r-park-score-grid.md). I inspected the published code and aggregates, without access to rendered individual prompts. The descriptive agreement does not establish the cause of any one answer.
