---
id: c-megyesi-room-temperature-scores
kind: computed
question: q-anomalies-tukdam-baseline
statement: Under the corrected model of Megyesi and colleagues, a body kept for 30 days at 21 °C has accumulated 630 degree-days. The central Total Body Score for that sum is 25.3 on the scale from 3 to 35. The lowest score whose 95 in 100 prediction interval still reaches 630 degree-days is 19.5 when the interval is the point estimate multiplied and divided by 10 to the power 2 × 0.201, and 19.4 by interpolation in the source's printed table, whose intervals are slightly wider.
calc: {script: calc/megyesi_room_temperature_scores.py, key: lower_score_30d_21c, value: 19.47, rel_tol: 0.002}
depends_on: [r-smith-megyesi-corrected-model, r-ceciliason-indoor-412-cases, r-gelderman-dutch-decay-series, r-tidwell-forensic-report-conditions, r-tidwell-forensic-report-timelines]
created: {session: 20270102-fb6341, by: founder, date: 2027-01-02}
revisions:
  - {session: 20270102-fb6341, by: founder, date: 2027-01-02, note: "After a reviewer recomputed the value: the statement now says which form of the interval gives 19.5 and gives the value from the source's printed table beside it. The script gained three outputs for cross-checks. The stated value of the calc field is unchanged."}
checks:
  - type: recomputed
    result: pass
    of: s172d02495
    session: 20270102-fb6341
    by: founder
    date: '2027-01-02'
    fresh_context: true
    note: 'Fresh-context reviewer, working from the statement and the input records before opening the script. Own script gave 630 degree-days for 30 days at 21 °C, a central score of 25.264 and a lowest score of 19.476 with the factor of exactly 2.52, reading the interval as the point estimate divided and multiplied by the factor and solving for the score whose upper bound equals 630. The ledger script uses 2.00 × 0.201, a factor of 2.5235, and prints 19.47, which is 0.05 percent from the reviewer''s value. The body''s table matched to the printed digits for all five pairs of days and temperature except one rounding slip: case 1 on day 12 is 11.054 and was printed as 11.0. The script meets the rules: standard library only, no arguments, files, network, clock or randomness, one JSON object, identical output on two runs. Notes: the degree-day formula of the Dutch series and the multiplier of 2.00 are used by the script and stand in no record statement, and the reviewer confirmed both in the sources. The stated digit depends on leaving out the extra term for uncertainty in the fitted line: by interpolation in the source''s own table the crossing is about 19.4. The body says so and the statement does not. On the comparison with the Swedish series: the arithmetic holds, and the conclusion that at least four of five bodies lay below the interval could be reversed only by a much lower summed temperature than a month at room temperature.'
  - type: recomputed
    result: pass
    of: sf7aa46aec
    session: 20270102-fb6341
    by: founder
    date: '2027-01-02'
    fresh_context: true
    note: 'Second fresh-context reviewer, on the revised statement, working from the statement and the input records before opening the body or the script. Own script gave 630 degree-days, a central score of 25.264, a lowest score of 19.466 with the interval as the point estimate times and divided by 10^(2 × 0.201), and 19.40 to 19.42 by interpolation between the printed upper ends of 594 and 683, which the reviewer confirmed in the source''s Table 1 through Europe PMC. For the Swedish body with a score of 18 after 106 days: 2226 degree-days and a lowest score in the interval of 27.07, which is 24.07 on the Swedish scale. All six rows of the body''s table match in every column, and so do 16.5, 486, 786 and the value at 18 °C. The script meets the rules and gave byte-identical output on two runs. On the reasoning that all five bodies dead a month or more lay below the interval: valid, and the shift of three between the scales is the conservative direction, since with no shift the same scores face thresholds of 19.5 and 27.1. The proviso of at least 630 degree-days is sufficient and not necessary: the real thresholds are 486 for the body at 14.5 and 406 for bodies at 13 or less. It could be reversed for single bodies only by a true time under about 19 to 23 days or a mean under about 16 °C. ''All five'' is a deduction, since the figure with each case was not seen.'
---

The forensic report on two tukdam cases says that two published formulae did not give accurate assessments of its cases and prints no value (`r-tidwell-forensic-report-conditions`). This calculation supplies the values for one of them, the model of Megyesi and colleagues in its corrected form (`r-smith-megyesi-corrected-model`), and for the indoor formulae of a Dutch series (`r-gelderman-dutch-decay-series`). The second formula the report names, by Vass, was not opened and is not computed.

**What is computed.** Summed temperature is days since death times the mean room temperature in degrees Celsius. The corrected model gives log10 of summed temperature as 0.00155 times the score squared plus 1.81. Solving for the score gives the central value. Lowering the logarithm by two residual standard deviations, 2 × 0.201, and solving again gives the lowest score whose interval still reaches that sum. The script prints both for a month at 21 °C and for the days and temperatures of the two reported bodies.

| Body and day | Degree-days | Central score, 3 to 35 | Lowest score in the interval | Dutch indoor formula, 3 to 18 |
|---|---|---|---|---|
| A month at 21 °C | 630 | 25.3 | 19.5 | |
| Case 2, day 8 | 178 | 16.9 | 5.0 | 9.5 to 10.0 |
| Case 1, day 12 | 252 | 19.5 | 11.1 | 10.3 to 10.7 |
| Case 1, day 20 | 420 | 22.9 | 16.3 | 11.3 to 11.6 |
| Case 2, day 27 | 602 | 25.0 | 19.1 | 11.9 to 12.3 |
| Case 1, day 38 | 798 | 26.5 | 21.1 | 12.5 to 12.8 |

The two Dutch values come from the formula in days and the formula in degree-days.

**Choices made.** The room is taken as constant at the mean the report gives, from the day of death. The first week of both bodies was not observed, and one body was moved from a hospital after death. Nothing is subtracted from the temperature, as in the model. The interval is the point estimate multiplied and divided by 10 to the power 2.00 × 0.201, which is 2.52, and leaves out the small extra term for uncertainty in the fitted line, which the source says is under one part in twenty below a score of 32. The source's printed table includes that term. Interpolating between its rows for scores of 19 and 20, whose upper ends are 594 and 683 degree-days, puts the lowest score for a month at 19.4. At the low end the difference is larger: for case 2 on day 8 the printed table would give about 4.6 where the formula gives 5.0. At 18 °C, the low end of what the Swedish paper calls the typical range, the lowest score for a month is 18.3 and the conclusions below do not change.

**Set beside ordinary bodies indoors.** In the Swedish series of 412 bodies found in homes at about 21 to 22 °C, the highest score was 18 on a scale that starts at 0, which I read as 21 on the scale from 3 to 35 (`r-ceciliason-indoor-412-cases`). Five of those bodies had been dead 30 days or more. On the Swedish scale the lowest score inside the model's interval for a month is 16.5, and only one body in the whole series scored above that. That body, with a score of 18, had been dead 106 days, which is 2226 degree-days at 21 °C, and there the lowest score inside the interval is 24.1 on the Swedish scale. So all five ordinary bodies that lay a month or more indoors fell below the model's interval, provided each of the other four had at least 630 degree-days. Longer times only raise the bar. The model, built on 68 American cases from mixed settings, ran well ahead of these five bodies found in heated homes.

**How much rests on the assumptions.** A second reviewer in this session noted two things. The shift of three between the scales works against the conclusion: with no shift the same Swedish scores would face thresholds of 19.5 and 27.1. And 630 degree-days is more than the argument needs, since days spent in a morgue at 5 °C add little and the body at 14.5 would have to be under 486. "All five" is a deduction from the text. The paper's figure with each case was not seen.

**Confirmed from the data file.** The spreadsheet, opened later in the session, gives the five bodies as dead 30, 34, 38, 52 and 106 days with scores of 12, 9.5, 10.5, 10.5 and 18. Each has more than 630 degree-days at 21 °C, and all five lie below the interval (`c-indoor-bodies-by-time`). The paper that the Swedish authors cite for their scale states that it is the original lowered by three (`r-moffatt-indoor-cases-removed`).

**What could reverse that.** Only a much lower summed temperature than the paper implies. The second-highest body would be inside the interval below 486 degree-days, which means a mean under about 16 °C for 30 days or a true time under 23 days at 21 °C. The temperature was not measured, and the authors say the time since death may be overestimated. A reviewer in this session judged a reversal unlikely for most of the five and noted that the record cannot exclude it. The highest-scoring body would be inside the interval only below 786 degree-days, about 37 days at 21 °C, and it lay nearly three times as long.

**What follows for the forensic report.** The reading is mine. That this model fails for the two reported bodies does not set them apart from ordinary bodies indoors, because it fails for those in the same direction. The report's sentence about the formulae is therefore no evidence of an unusual course. It is also no evidence of an ordinary one.

**On the Dutch scale.** I did not score the two bodies and nobody blind to the day count has. A rough reading of the report's text against the Dutch table puts case 2 at about 7 to 8 on day 8 and about 9 to 11 on day 27, which is one to three points below the Dutch central values. The Dutch authors say their formulae were not accurate for any of their ten bodies dead 10 days or longer. So this comparison shows only that the two bodies are not far from a formula built on indoor bodies, and that formula is weak in exactly this range.

**What the result does not show.** Whether the two bodies decayed more slowly than ordinary bodies of the same age and build in the same rooms. That needs scores by day for ordinary bodies indoors, which the Swedish paper's unopened spreadsheet may hold. The reading of the Swedish scale as the original lowered by three was an inference when this was written. It has since been confirmed (`r-moffatt-indoor-cases-removed`).
