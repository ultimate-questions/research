# C · Stellar parameter space

Source revision supplied by caller `a1adfcc5127b20c13b78aefc91d5a8f5298ab004`. Fresh GPT-6 Codex reviewer within caller’s session. Access limited to packet C, its scratch files and public arXiv PDFs. No prior results, repository, ledger or earlier conversation inspected. Used curl, SHA-256, pdftotext, PyMuPDF 1.26.6, Python 3.12 and SciPy quadrature.

| arXiv PDF | SHA-256 |
|---|---|
| 0807.3697v1 | `add8e8778d05154e7ad3081cc1f0d02f646c940923e87648745d83332ca57346` |
| 1511.06958v2 | `6c0e8e42757d5c4cfd0f5bd2b9136c9af1571e4df7d4a7af98f656f24bb8ffd3` |
| 1112.4647v2 | `aa9ac8fb48acf895ee70ed4d16bb1d2228816d78e99dd548c56529e582b6a15e` |

## Adams 0807.3697v1

§3.5 pp. 16–19 fixes particle masses, one reacting mass and opacity proportional to α². Stable sustained fusion needs a burning solution and overlapping mass limits from degeneracy and radiation pressure. Other energy sources remain possible. Figure 5 p. 18 plots x = log₁₀(α/α₀), y = log₁₀(G/G₀), both −10 to 10. Below each curve stars are possible. Solid uses standard p–p C, dashed 100C, dotted 0.01C. Triangle marks our universe. Page 19 reports about one fourth, ten orders per axis, α cutoff near 200α₀ and standard G/G₀ ceiling near 2×10⁵. Ticks span twenty decades per axis.

## Fixed measurements

`figure5.csv` holds all 174 solid path vertices in top-left page points (u,v). Use (x,y) = (−10,−10) + 20(u−140.805,464.805−v)/311.854. Join linearly in logs. Clip strips at all four limits, retain verticals with zero width and assign zero beyond bottom intersections x ≈ −7.0304, 2.3196. Peak y ≈ 5.3011. Integrate ratio area with Jacobian (ln 10)²10^(x+y). Full ratios run 10⁻¹⁰ to 10¹⁰.

| Square and weighting | Fraction | Absolute fraction change rounding vertices to 0.01 dex | Relative change |
|---|---:|---:|---:|
| Full log | 0.19591569 | 9.06×10⁻⁶ | 0.00462% |
| [−5,5]² log | 0.38226080 | 6.96×10⁻⁶ | 0.00182% |
| Full ratios | 2.37777×10⁻¹⁴ | 1.069×10⁻¹⁷ | 0.04495% |

Full log falls 0.05408 below ¼. Offline `python3 measure.py` passed 36 shape checks. Separate quadrature agreed. Results saved before consulting Barnes.

## Comparisons

Barnes 1112.4647v2 §4.7.1 pp. 39–40, Fig. 5 and n. 31 repeats ten orders despite ±10 ticks. His ~10⁻³⁸ combines linear weighting and extending gravity to αG ≈ 1. Complete integration bounds unavailable. Including zero gives divergent log volume without a cutoff.

Adams 1511.06958v2 §4.2 pp. 17–19 repeats ¼ then roughly halves it. Figs. 1–2 (pp. 8, 14) retain ±10 logs with αG replacing G proportionally. Fig. 1 explicitly reuses [17]’s stellar boundary and §2.1 p. 3 adopts its polytropic model with C held constant. Fig. 3 (p. 16, inferred x from −7 to 5, y from −8 to 6) combines that boundary with additional conditions.

- Fig. 1 and p. 8 test photospheric heat against chemistry at maximum stellar mass and lifetime at minimum mass (10³²–10³⁴ atomic times, 10³³ in Fig. 3).
- Fig. 2 and pp. 14–15 require nondegenerate planets with biosphere capacity, planet < star < cooling galaxy masses, and show the combined gravity ceiling. Pages 16–17 discuss atmosphere retention and use a geometric mean between biosphere and Earth particle counts.
- §4.2 p. 18 separately suggests chemistry and proton stability bounds. Formation, enrichment, parameter correlations and the underlying distribution remain unresolved.

## Sampling

Need a joint production measure, comparison population, formation rates, observer abundance, reference class, sampling and measurement model. Suppose each A=(0,0), B=(0,−1) contributes one observer and F=(0,9) none. Sample uniformly among observers reporting exact coordinates. Generators emitting ABF and ABFFF yield identical A:B counts 1:1. ABF and AABF yield 1:1 versus 2:1. These illustrative counts give no physical likelihoods.
