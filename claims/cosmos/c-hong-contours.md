---
id: c-hong-contours
kind: computed
question: q-cosmos-laws
statement: On the six selected Figure 9 coordinates the Eq. (41) minus Eq. (42) hit margin ranges from −1 to +2 across the three fixed variance calibrations, so neither exponent wins under all three.
calc: {script: calc/hong_contours.py, key: min_margin, value: -1, rel_tol: 1.0e-9}
depends_on: [r-hong-history-law, r-hong-history-curves, r-hong-contours]
created: {session: 20270102-5dca25, by: founder, date: 2027-01-02}
checks:
  - type: recomputed
    result: pass
    of: s65c40fcb4
    session: 20270102-375a42
    by: founder
    date: '2027-01-02'
    note: Before reading the claim, script, task or contour record, I used the two history records, incomplete beta functions for growth and conformal time, Brent roots for the three variance differences and adaptive integration in log x. Froze 36 scores before scoring against r-hong-contours. Eq. (41) versus (42) hits were 2–0, 1–2 and 2–0 on 3, 4 and 3 differing cells (odds, red, blue). Then inspected the script including Gyr units, weights, inputs and final-time prefactor. Scores agreed within 5e-13 in absolute value. No score equals a cut. This checks arithmetic conditional on the plotted inputs.
---

Run `python3 calc/hong_contours.py`. Commit `95730cf` fixes the [predictions and scoring rule](../../tasks/t-hong-contours.md) before the Figure 9 reading. The Figure 5 and Table 10 comparisons were already known. Only count a hit where predictions fall in different bands and one matches the [observed fill](r-hong-contours.md) exactly.

| Calibration | Differing cells | Eq. (41) hits | Eq. (42) hits | Neither |
|---|---:|---:|---:|---:|
| Red/blue odds | 3 | 2 | 0 | 1 |
| Red / Figure 2 | 4 | 1 | 2 | 1 |
| Blue / Figure 2 | 3 | 2 | 0 | 1 |

The causal patch at 5 Gyr favours the final time (41) in every fit. The scale factor cutoff at 3 Gyr gives it another hit under odds and blue. Under red both predict that cell correctly, so it drops out. Red instead gives the present time (42) hits for the pocket and causal patch at 3 Gyr. If the close causal patch reading there is excluded, red ties 1–1 and the other two comparisons stay unchanged. Either way the test leaves the implementation open.

For the pocket measure at 5 Gyr both miss in every fit. The drawing places T₊ between 0.03 and 0.1. Eq. (41) gives 0.1015–0.1072, just above the edge. Eq. (42) gives 0.0031–0.0146. Equal penalties for unequal misses are a limitation of this band test. No claim about exact residuals follows from the drawing.

## Reproduction

Use the [growth and measure equations](r-hong-history-law.md) at fixed Q₀. Let d(t) be 1.68 divided by growth at x = Λ/Λ₀. Fit final variance V and excess variance S at 4 and 6 Gyr as in [the equality comparison](c-hong-equality-curve.md), using only x = 10 and 100 in the [auxiliary curves](r-hong-history-curves.md). Hold V ≈ 3.760 and S ≈ 0.2311, 0.3874 or 0.2527 respectively fixed as the initial time i moves to 3 and 5 Gyr. The masses stay at 0.8 and 1 in Milky Way units. Use a density in x proportional to

    W(x) d(6) [d(i) − d(6)] exp{−d(6)²/(2V) − [d(i) − d(t)]²/(2S)}.

Only the last t changes, from 6 to 14 Gyr. With r = √x, use weights 1, exp(−2.55r), or the cube of the shorter conformal interval in the scaled time u divided by r. Integrate with dx = 2r dr and double the smaller normalized tail at x = 1. The script splits at the causal switch and at 1. Doubling panel counts and extending x from 1000 to 6400 changes the 36 scores by less than 3 × 10⁻¹¹ and no bands. The extension tests numerical truncation beyond the cited growth range.

The [Figure 5 shape test](c-hong-equality-curve.md) favoured the final time across calibrations. That preference does not generalize under this rule for integrated typicalities. These tests share modelling assumptions, plot inputs and a paper. The three calibrations test sensitivity and cannot be counted as independent replications. The result neither identifies author intent nor distinguishes a population of universes from a single universe with unexplained constants.
