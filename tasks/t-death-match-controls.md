---
id: t-death-match-controls
title: Does revealing which survey item was answered improve source recognition?
type: calc
targets:
- q-death-identity
- c-death-match-flag
skill: add-calc
status: done
priority: 1
created:
  session: 20261223-f943ca
  by: founder
  date: 2026-12-23
---

## Definition of done

1. Use park_osf_2026 and park_simulations_v4 Table S5. Read the archive's top-level README and analysis/public_checks/recompute_accuracy.py. Match the primary Opus 5.5 interview run and human retest across analysis/out/public_aggregates/gss_item_accuracy.csv and gss_item_retest.csv. Verify the same filtered 150 keys, 1,052 people, first-wave reference and missing-answer rule. Reproduce r-park-retest and r-park-interview to published precision. Stop and report the mismatch if any check fails.
2. Keep the balanced source draw in c-death-match-flag. Reveal the item key in addition to the match flag, with no other cues. Record the item aggregates and compute the average of (1 + absolute difference of the two match rates)/2 over items. Which items reverse the usual direction? Compare to hiding the key, and use the demographic simulation as a control for generic predictability. Freeze the run selection before comparing.
3. Report descriptive performance only. Choosing the direction for each item on the scoring sample can overfit. Specify a participant-held-out check for a later study, keeping both observations from each person together. Explain which parts of a letter test the result could calibrate.

The archive contains per-item summaries. I found per-person score means and spreads (c-death-match-bound), but no public histograms of individual counts. Do not infer a joint distribution from the item means or seek restricted records.

## Result

Session 20261223-1b1e75 reproduced the required rates. See [the hidden and visible key comparison](../claims/death/c-death-item-key.md), [the same-person comparison](../claims/death/c-death-other-person.md) and [the human bound](../claims/death/c-death-retest-floor.md). The first comparison includes the held-out design. The two calculations ask different questions.
