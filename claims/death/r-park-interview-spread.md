---
id: r-park-interview-spread
kind: record
question: q-death-identity
statement: The public Park et al. filtered GSS summary reports 69.44% mean first-wave agreement with a standard deviation of 6.81 percentage points across people for the Opus 5.5 interview simulation.
evidence:
- source: park_osf_2026
  locator: 2026-11-15r archive, analysis/paper_pipeline_opus55/figure2/data/new_analysis_summaries/gss_filtered/summary/individual_level.csv, line 7, raw accuracy. Under that figure's code/source see new_analysis/analyze_gss_filtered.py lines 196–255, new_analysis/analysis_global.py lines 286–302 and 662–686, global_methods.py lines 204–215 and utils.py line 7.
  quote: p_wave1__opus55_interview__accuracy,69.44 (std=6.81)
created:
  session: 20261223-f943ca
  by: founder
  date: 2026-12-23
checks: []
---

This is the aggregate behind [the same study](r-park-interview.md), with 1,052 participants per GSS condition in v4 Table S5. See [study quality](r-park-retest.md), [screening](r-park-items.md) and [interests](r-park-combined.md). The archive is another output of the authors' analysis, with no independent sample.

I read the raw accuracy row and the corresponding code. The pipeline pairs items by question ID, treats an unrecorded answer as a mismatch and calculates exact agreement per person. It multiplies both the mean and NumPy population standard deviation by 100 and rounds to two decimals. Avoid the rows prefixed with `rep_rate`, which use a different denominator. The top-level archive README describes restricted per-person scores. I did not run the archived code or reconstruct those scores.
