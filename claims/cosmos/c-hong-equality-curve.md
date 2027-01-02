---
id: c-hong-equality-curve
kind: computed
question: q-cosmos-laws
statement: The final-time exponent of Eq. (41) predicts both held-out Figure 5 height ratios more closely than the present-time exponent of Eq. (42) under all three curve calibrations, with a minimum absolute-error advantage of about 0.06355.
calc: {script: calc/hong_equality_curve.py, key: min_margin, value: 0.06354619, rel_tol: 1.0e-6}
depends_on: [r-hong-history-law, r-hong-history-curves, r-hong-equality-curve]
created: {session: 20270102-023eb8, by: founder, date: 2027-01-02}
checks:
  - type: recomputed
    result: pass
    of: s8ec43dea0
    session: 20270102-5dca25
    by: founder
    date: '2027-01-02'
    note: Before reading the claim or script, used G(y)=y^(1/3) 2F1(1/3,1,11/6,-y), SciPy and Brent roots in excess variance from the three input records. V=3.759964. In odds, red, blue order S=0.231052,0.387400,0.252687. Ratios at 1,100 vs 10 for 6 Gyr (.09090,.22582),(.11415,.16112),(.09540,.21021), for 14 Gyr (.00134,1.35526),(.00922,.46916),(.00201,1.08214) against (.09346,.19405). Minimum error gain .06354619 at red x=1. Reviewed script for inputs, units and x factor. Check covers shape, not ancillary integrated scores.
---

Run `python3 calc/hong_equality_curve.py`. Commit `e1a582a` fixes the predictions, comparison and stopping rule before extracting the green heights. The table discrepancy was already known. The test uses different data from the same theoretical paper, so shared modelling errors can survive it.

## A check before applying the observer measures

Figure 5 plots x L(x), where x = Λ/Λ₀. Its green equality curve tests the history likelihood without any observer weight or integration over Λ. Divide its heights at 1 and 100 by its height at 10. The [measured ratios](r-hong-equality-curve.md) are **0.09346 and 0.19405**. The common vertical scale cancels. In the table each pair is in this same order.

| Calibration | Excess variance S | Final time (41) | Present time (42) |
|---|---:|---:|---:|
| Red/blue odds | 0.23105 | 0.09090, 0.22582 | 0.00134, 1.35526 |
| Blue relative to Figure 2 | 0.25269 | 0.09540, 0.21021 | 0.00201, 1.08214 |
| Red relative to Figure 2 | 0.38740 | 0.11415, 0.16112 | 0.00922, 0.46916 |

For each cell pair subtract the absolute error for the final time from that for the present time. All six differences are positive. The smallest, for red at x = 1, is about 0.06355. The endpoint ratios favour the final-time shape even though it misses the precise heights. Neither this preference nor the figure identifies the code behind Table 10.

## Why three calibrations?

Use the [law](r-hong-history-law.md) and [auxiliary heights](r-hong-history-curves.md) at x = 10 and 100 only. Write d(t) for the collapse threshold divided by growth and Δ = d(4) − d(6). Figure 2 blue is proportional to x times F = d(6) exp[−d(6)²/(2V)]. Taking the log ratio after dividing by x d(6) gives V ≈ 3.75996. Eqs. (43)–(44) multiply F by erfc or erf of Δ/√(2S).

Take each curve's height at 100 divided by its height at 10. Dividing this ratio for red or blue by the ratio for Figure 2 cancels x F and leaves an erf or erfc ratio respectively. Dividing red's ratio by blue's also cancels x F, without Figure 2. Solve each equation separately, holding V fixed. The odds method reproduces [the original reconstruction](c-hong-history.md). If the curves and printed inputs were exact and shared, all three inversions would agree. They do not. The red ratio is particularly sensitive because erf becomes nearly linear at small argument and the ratio then barely depends on S. The spread is a diagnostic, with no statistical uncertainty model.

For each S predict x F Δ exp[−(d(4) − d(t))²/(2S)] up to a constant, with t = 6 or 14 Gyr. No equality height or reported typicality enters any fit.

## Consequence for the observer comparison

The script also integrates both tails for each measure. The odds scores agree with c-hong-history to six decimals. The table below orders T₊ as pocket, scale factor cutoff, causal patch.

| Calibration | Final time | Present time |
|---|---:|---:|
| Odds | 0.04603, 0.57757, 0.19766 | 0.00014, 0.34853, 0.97080 |
| Blue | 0.04967, 0.57169, 0.19542 | 0.00026, 0.44749, 0.83839 |
| Red | 0.06518, 0.55053, 0.18738 | 0.00241, 0.87309, 0.47253 |

With red alone, both readings put only the scale factor cutoff in the central half (T₊ ≥ 0.5). Thus the classification change in the odds reconstruction depends on how the variances are recovered. The preference in the plot survives this variation.

For an independent numerical method, substitute w = sinh²(v³) in Eq. (25). In Eq. (20) use u = v³ for elapsed time and v = exp(−2u/3) for remaining time. Split at their equality near x = 0.07218, then integrate in r = √x with dx = 2r dr and split again at 1. The causal weight includes 1/r from cubing the common conformal factor. Doubling the number of eight-point Gauss–Legendre panels while extending x from 1000 to 6400 changes all scores by less than 2 × 10⁻¹¹. This extension tests truncation beyond the cited growth approximation's range. Numerical convergence leaves the modelling uncertainty intact.
