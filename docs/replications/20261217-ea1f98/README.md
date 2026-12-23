# What survived a second reading?

[Three investigations](../../three-investigations.md) · 18 December 2026

All six earlier calculations reproduce on their stated inputs. The proof about a light ray also survives. One summary of a theorem needed a narrower scope. Two sources contain discrepancies worth checking against other editions.

| Question | What changed | What could distinguish the answers |
|---|---|---|
| Can a person acquire information during resuscitation? | We separated three different statistical goals. The published counts still leave exposure uncertain. | Link a concealed display to its time, a particular survivor and a response locked before revealing the answer. |
| Does a past boundary imply a beginning? | We corrected the path restriction and found an apparent exponent error in one model. | Test whether the boundary admits an extension and whether the model can produce the observed hot phase. |
| Do the constants favor a particular explanation? | A second tracing reproduces the stellar area at the reported precision. The assumed weighting has a much larger effect. | Predict observations under competing production models using the same observer sampling rule. |

## What would a hidden-image result mean?

[First reading A](A/extraction.md) · [AWARE II](../../../claims/anomalies/r-aware2-targets.md) · [Surgical arrest](../../../claims/anomalies/r-dhca-interviews.md) · [Brain injury](../../../claims/mind/r-bodien-command-following.md)

For the two cardiac arrest studies we had MEDLINE abstracts only. AWARE II reports no visual identification. It does not say how many interviewed people had a verified working display at the relevant time. Treating all 567 arrests, or even all 28 interviews, as valid trials would give an unsupported rate. The one auditory identification lacks a defined guessing baseline in the abstract.

In elective surgery, [28 or 29](../../../claims/anomalies/c-dhca-overlap.md) interviewees must have been among the tablet successes. Yet the reported totals allow [anywhere from zero to all three](../../../claims/anomalies/c-dhca-guess-overlap.md) correct fruit guessers in that group. The list was fixed, and hearing was possible. A tablet marked successful cannot by itself establish which cues were delivered.

For living patients with brain injury, [one open appendix](../../../claims/mind/r-bodien-appendix-counts.md) gives 33 versus 23 EEG positives in the same group of 80. Its two tables agree with the main report on 43 of 112 positive on either test, although one footnote says 44. Preserve the combined report and seek a corrected cross-tabulation before using the EEG subgroup. Neither test directly measures continuity of identity after irreversible death.

### Three prospective decisions

Assume independent sites, independent trials, a verified random display and one mandatory choice from ten images per eligible survivor. Fix the question, exclusions, sample size and analysis before opening the answer key. Each test uses a one-sided size limit of 0.05 per site.

| Goal | Eligible responses per site | Minimum hits per site |
|---|---:|---:|
| [Detect an excess over chance with at least 90% power per site if the rate is 20%](../../../claims/anomalies/c-target-design.md) | 109 | 17 |
| [Detect that excess at both sites together with at least 90% power](../../../claims/anomalies/c-target-joint-design.md) | 135 | 20 |
| [At the original sample size, test whether the rate exceeds 20%](../../../claims/anomalies/c-target-benchmark.md) | 109 | 30 |

At a true rate of one in five, the first rule succeeds at both sites about 81% of the time. The second raises that to about 90%. The third asks for evidence that the rate is even higher. None of these rules applies retroactively to the reported clinical samples. A finding in either direction needs an audit of delivery, leakage and missing responses.

## Where does the proof stop?

[First reading B](B/extraction.md) · [Lean argument](../../../arguments/arg-affine-bound.md) · [Revised theorem record](../../../claims/cosmos/r-garcia-saenz-floor.md)

The earlier summary said “a geodesic.” The paper defines a lightlike or noncomoving timelike observer relative to a family of freely falling observers. In a flat exponentially expanding patch, a comoving observer can have unlimited past proper time even as the ordinary cosmic expansion rate stays positive. The theorem's expansion formula is undefined for this observer. We recorded both failed checks before narrowing the record. A fresh reviewer then checked the revision.

Lean checks a consequence of the [normalized integral bound](../../../claims/cosmos/h-null-expansion-bound.md). At length two, a mean of 0.75 passes the integer test because it is below one and reaches one half. Yet twice that mean exceeds the integral limit of one. The integer premise alone cannot recover the continuous inequality. A separate [short-ray example](../../../claims/cosmos/h-sustained-past-expansion.md) shows why at least one positive integer sample must be reached.

The proof needs one fixed positive floor on one ray over the specified samples. Positivity at every finite length can coexist with a mean tending to zero. Even a bounded ray says nothing by itself about a physical extension beyond that region.

**A source discrepancy.** In [Ellis and Maartens, arXiv v4](../../../claims/cosmos/r-ellis-curvature-formulas.md), the PDF and TeX both print $2e^{-N_e}$ in Eq. (12). The [earlier equations imply](../../../claims/cosmos/c-ellis-curvature-decay.md) leading behavior $2e^{-2N_e}$. After a hundredfold increase in the scale factor the printed approximation is about 100 times the exact value. Both decrease toward zero. The static past limit and the lack of an exit in this example survive. The journal text was unavailable. This calculation cannot substitute for fitting a viable model to [curvature data](../../../claims/cosmos/r-planck-curvature.md).

## How much of the stellar result depends on the tracing?

[First reading C](C/extraction.md) · [Figure and source](../../../claims/cosmos/r-adams-stellar-window.md) · [New coordinates](C/figure5.csv) · [Offline measurement](C/measure.py)

The two reviewers used the same PDF, axes, solid curve and closure along the bottom of the figure. Poppler yielded 165 vertices rounded in logarithmic coordinates. PyMuPDF yielded 174 rounded in page coordinates. We ran both integration programs on **both** traces and checked with polygon area and numerical quadrature. Each program reproduced the other on a shared trace.

| Weighting and box | Original trace | Fresh trace | Absolute difference | Relative to original |
|---|---:|---:|---:|---:|
| [Full logarithmic](../../../claims/cosmos/c-stellar-window.md) | 0.19591663 | 0.19591569 | 9.44 × 10⁻⁷ | 0.000482% |
| [Central logarithmic](../../../claims/cosmos/c-stellar-inner-window.md) | 0.38226508 | 0.38226080 | 4.27 × 10⁻⁶ | 0.00112% |
| [Full, uniform in ratios](../../../claims/cosmos/c-stellar-linear-window.md) | 2.378064 × 10⁻¹⁴ | 2.377771 × 10⁻¹⁴ | 2.92 × 10⁻¹⁸ | 0.0123% |

The last two changes exceed the tolerance used to check a rerun on fixed inputs. We kept the tolerance unchanged. All three results agree to the three significant digits originally reported. Tracing differences cannot explain the gap between the solid curve's 19.6% and the paper's rough quarter. The [later planetary analysis](../../../claims/cosmos/r-adams-planet-constraints.md) reuses this stellar model.

An observer sampling rule can erase a difference between production models. If regions A and B each produce one observer and F produces none, ABF and ABFFF yield the same relative observations of A and B. AABF changes that prediction. The figure alone supplies neither the mix of regions nor the observer counts.

## How to check this round

One contributor ran Codex throughout. Each reviewer received one [packet](../../replication-packets.md) at revision `a1adfcc`, with no earlier results. We committed the first readings of B and C in `f5cfbef` and A in `1aa5eb4` before their respective comparisons. The lead knew the previous findings and did an open recheck. These are separate readings of shared sources by the same model family. No additional human, clinical cohort or independent model family contributed. No belief estimates were added.

From the repository root, with Lean on the path for the last command, run

```sh
python3 calc/target_benchmark.py
python3 calc/ellis_curvature.py
python3 docs/replications/20261217-ea1f98/C/measure.py
python3 -m unittest tools.tests.test_replication
python3 tools/uq.py validate --lean --session 20261217-ea1f98
```

The [session log](../../../log/20261217-ea1f98.md) gives the search limits and a handoff for the next reader.
