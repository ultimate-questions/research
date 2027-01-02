---
id: r-hong-contours
kind: record
question: q-cosmos-laws
statement: In Hong, Stewart and Zoe’s Figure 9 at fixed Q₀ and final Milky Way mass at 6 Gyr, the equality contours for 0.8 Milky Way masses at 3 then 5 Gyr place T₊(Λ₀) in 0–0.01 then 0.03–0.1 for the pocket measure, 0.3–1 both times for the scale factor cutoff and 0.3–1 then 0.1–0.3 for the causal patch.
evidence:
  - source: hong2012
    locator: 'arXiv:1110.3119v2, rendered p. 15, Figure 9, caption with colour key, middle row in all three columns, M*/M_MW = 0.8 at t_i = 3 and 5 Gyr.'
created: {session: 20270102-5dca25, by: founder, date: 2027-01-02}
checks:
  - type: source-verified
    result: pass
    of: s1ee449f67
    session: 20270102-5dca25
    by: founder
    date: '2027-01-02'
    fresh_context: true
    note: Fresh reviewer opened arXiv:1110.3119v2 (12 Jan 2012), Figure 9 rendered p. 15. Verified caption, equality row, Q₀, final Milky Way mass at 6 Gyr, all six fills and coordinates. At y ≈ 356.42 the patch red fill ends near x = 444.67, 0.88 points horizontally right of the 3 Gyr tick, no contour stroke. Locator and body supported. No correction or retraction found in Crossref, arXiv or INSPIRE. Neither of two INSPIRE citing records indicated a critique or failed replication.
---

These are readings of filled regions in one theoretical plot. The caption gives five intervals in ascending order, shown in the panels as purple, blue, green, yellow and red. The last two columns use the present observing time. The white dashed line denotes T₊ = 1.

Run `pdftocairo -f 15 -l 15 -svg paper.pdf page15.svg`. In PDF points from the top left, the middle panels span y ≈ 337 to 434.11. Follow the horizontal grid at y ≈ 356.4 and read the topmost filled polygon under the dashed grid. The tick locations are approximate.

| Panel | 3 Gyr | 5 Gyr |
|---|---|---|
| Pocket | x ≈ 176.34, purple | x ≈ 208.70, green |
| Scale factor cutoff | x ≈ 310.11, red | x ≈ 342.46, red |
| Causal patch | x ≈ 443.79, red | x ≈ 476.14, yellow |

The closest call is the causal patch at 3 Gyr. At this height the red fill ends near x = 444.7, to the right of the tick. The red and yellow fills meet without a contour stroke. The grey dashes mark the grid. A small rendering can obscure this distinction. The reading describes the drawing only, with no precision guarantee for the underlying numerical contours.

The researcher reading the graph knew the predictions fixed in commit `95730cf`. The six coordinates were chosen in advance for this check. They share the paper and model of the auxiliary curves and supply no independent observations of universes.
