---
id: c-megyesi-room-temperature-scores
kind: computed
question: q-anomalies-tukdam-baseline
statement: Under the corrected model of Megyesi and colleagues, a body kept for 30 days at 21 °C has accumulated 630 degree-days. The central Total Body Score for that sum is 25.3 on the scale from 3 to 35, and the lowest score whose 95 in 100 prediction interval still reaches 630 degree-days is 19.5.
calc: {script: calc/megyesi_room_temperature_scores.py, key: lower_score_30d_21c, value: 19.47, rel_tol: 0.002}
depends_on: [r-smith-megyesi-corrected-model, r-ceciliason-indoor-412-cases, r-gelderman-dutch-decay-series, r-tidwell-forensic-report-conditions, r-tidwell-forensic-report-timelines]
created: {session: 20270102-fb6341, by: founder, date: 2027-01-02}
checks: []
---

The forensic report on two tukdam cases says that two published formulae did not give accurate assessments of its cases and prints no value (`r-tidwell-forensic-report-conditions`). This calculation supplies the values for one of them, the model of Megyesi and colleagues in its corrected form (`r-smith-megyesi-corrected-model`), and for the indoor formulae of a Dutch series (`r-gelderman-dutch-decay-series`). The second formula the report names, by Vass, was not opened and is not computed.

**What is computed.** Summed temperature is days since death times the mean room temperature in degrees Celsius. The corrected model gives log10 of summed temperature as 0.00155 times the score squared plus 1.81. Solving for the score gives the central value. Lowering the logarithm by two residual standard deviations, 2 × 0.201, and solving again gives the lowest score whose interval still reaches that sum. The script prints both for a month at 21 °C and for the days and temperatures of the two reported bodies.

| Body and day | Degree-days | Central score, 3 to 35 | Lowest score in the interval | Dutch indoor formula, 3 to 18 |
|---|---|---|---|---|
| A month at 21 °C | 630 | 25.3 | 19.5 | |
| Case 2, day 8 | 178 | 16.9 | 5.0 | 9.5 to 10.0 |
| Case 1, day 12 | 252 | 19.5 | 11.0 | 10.3 to 10.7 |
| Case 1, day 20 | 420 | 22.9 | 16.3 | 11.3 to 11.6 |
| Case 2, day 27 | 602 | 25.0 | 19.1 | 11.9 to 12.3 |
| Case 1, day 38 | 798 | 26.5 | 21.1 | 12.5 to 12.8 |

The two Dutch values come from the formula in days and the formula in degree-days.

**Choices made.** The room is taken as constant at the mean the report gives, from the day of death. The first week of both bodies was not observed, and one body was moved from a hospital after death. Nothing is subtracted from the temperature, as in the model. The interval uses the factor of 2.52 and leaves out the small extra term for uncertainty in the fitted line, which the source says is under one part in twenty below a score of 32. At 18 °C, the low end of what the Swedish paper calls the typical range, the lowest score for a month is 18.3 and the conclusions below do not change.

**Set beside ordinary bodies indoors.** In the Swedish series of 412 bodies found in homes at about 21 to 22 °C, the highest score was 18 on a scale that starts at 0, which I read as 21 on the scale from 3 to 35 (`r-ceciliason-indoor-412-cases`). Five of those bodies had been dead 30 days or more. On the Swedish scale the lowest score inside the model's interval for a month is 16.5, and only one body in the whole series scored above that. So at least four of the five ordinary bodies that lay a month or more indoors fell below the model's interval. The model, built on 68 American cases from mixed settings, runs well ahead of ordinary bodies in heated homes.

**What follows for the forensic report.** The reading is mine. That this model fails for the two reported bodies does not set them apart from ordinary bodies indoors, because it fails for those in the same direction. The report's sentence about the formulae is therefore no evidence of an unusual course. It is also no evidence of an ordinary one.

**On the Dutch scale.** I did not score the two bodies and nobody blind to the day count has. A rough reading of the report's text against the Dutch table puts case 2 at about 7 to 8 on day 8 and about 9 to 11 on day 27, which is one to three points below the Dutch central values. The Dutch authors say their formulae were not accurate for any of their ten bodies dead 10 days or longer. So this comparison shows only that the two bodies are not far from a formula built on indoor bodies, and that formula is weak in exactly this range.

**What the result does not show.** Whether the two bodies decayed more slowly than ordinary bodies of the same age and build in the same rooms. That needs scores by day for ordinary bodies indoors, which the Swedish paper's unopened spreadsheet may hold. The reading of the Swedish scale as the original lowered by three is an inference from the two ranges and has not been confirmed from the paper that introduced it.
