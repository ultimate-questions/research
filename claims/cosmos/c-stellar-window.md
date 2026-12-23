---
id: c-stellar-window
kind: computed
question: q-cosmos-laws
statement: The area below the standard-burning curve in Adams (2008) Figure 5 occupies about 0.196 of the displayed square when measured uniformly in both logarithmic coordinates.
calc:
  script: calc/stellar_window.py
  key: log_full
  value: 0.195917
  rel_tol: 1.0e-05
depends_on:
- r-adams-stellar-window
created:
  session: 20261217-6fe917
  by: founder
  date: 2026-12-17
checks:
  - type: recomputed
    result: pass
    of: s4367e4877
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Packet C independently traced 174 points giving 0.19591569. Polygon shoelace area on the 165 ledger vertices divided by 400 gives 0.1959166341. Both integration codes agree on each input. The difference of 0.0000009443 is from the trace.
---

Run `python3 calc/stellar_window.py`. Let x = log₁₀(α/α₀) and y = log₁₀(G/G₀). Measure from the bottom of the square up to the solid curve. Close the curve along the bottom edge between its two endpoints. Count no area outside those endpoints. Straight segments in plotted coordinates follow the tracing. The two dashed styles represent different choices for nuclear burning and are excluded.

| Calculation on the same solid boundary | Area fraction |
|---|---:|
| Uniform in x and y, each −10 to 10 | ≈ 0.196 |
| [Uniform in x and y, each −5 to 5](c-stellar-inner-window.md) | ≈ 0.382 |
| [Uniform in the original ratios over the full displayed range](c-stellar-linear-window.md) | ≈ 2.38 × 10⁻¹⁴ |

The plotted square gives a different result from [the paper's rough quarter](r-adams-stellar-window.md). This calculation isolates a single curve and measures the graphic. Rebuilding the original stellar equations would test something else. The stored precision checks numerical reproducibility and says little about astrophysical precision.

## Reproduce the input

1. Download [arXiv:0807.3697v1](https://arxiv.org/pdf/0807.3697). The PDF used here has SHA-256 `add8e8778d05154e7ad3081cc1f0d02f646c940923e87648745d83332ca57346`.
2. In a scratch directory run `pdftocairo -svg -f 18 -l 18 stars.pdf stars.svg` (Poppler 25.03.0). Inspect the figure to distinguish the frame, solid line and dashed lines. The first two stroked paths in this export are the frame and solid boundary. Both use the same transform. Use their internal coordinates before the page transform.
3. The frame starts at (1408.046875, 3271.953125), goes right to x = 4526.601562 and up to y = 6390.46875. Map each coordinate with `20 * (value - low) / (high - low) - 10`. Round each of the 165 boundary vertices to four decimals. The path starts at (−7.0304, −10) and ends at (2.3197, −10). The [script](../../calc/stellar_window.py) stores this transcription for offline use.
4. A separate check can use the shoelace formula on the closed polygon divided by the area of the whole square. The source check covers the published figure and prose. The tracing still needs independent extraction.

[Barnes, §4.7.1, pp. 39–40](https://arxiv.org/pdf/1112.4647#page=39) questions both the range and logarithmic weighting. The variants here change one choice at a time. None measures how frequently the constants occur, how many observers form or what a designer would choose.
