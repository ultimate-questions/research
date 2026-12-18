---
id: r-bgv-affine-bound
kind: record
question: q-cosmos-origin
statement: Borde, Guth and Vilenkin derive a bound of 1 on the integral of H for their normalized null case and conclude that a null or noncomoving timelike geodesic satisfying their positive averaged expansion condition is past-incomplete.
evidence:
- source: bgv2003
  locator: arXiv:gr-qc/0110012v2, §II p. 2 normalization and Eqs. (4)–(5), §III p. 3 Eq. (11) and the two paragraphs immediately following it.
created:
  session: 20261217-6fe917
  by: founder
  date: 2026-12-17
checks:
  - type: source-verified
    result: pass
    of: safda9cab3
    session: 20261217-6fe917
    by: founder
    date: '2026-12-17'
    fresh_context: true
    note: Fresh reviewer opened arXiv:gr-qc/0110012v2 PDF and TeX. Eq. (4) gives 1 − a(t_i)/a(t_f) ≤ 1. Eq. (11) and the next two paragraphs confirm the normalization and null or noncomoving timelike scope. Crossref, OpenAlex and INSPIRE revealed no withdrawal or correction. Garcia-Saenz et al. (2405.04062) address the averaging condition.
  - type: source-verified
    result: pass
    of: safda9cab3
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Reopened arXiv:gr-qc/0110012v2 pp. 2–3. Eq. (4) gives 1 − aᵢ/a_f ≤ 1 with the stated normalization. Eq. (11) gives F at the endpoint as the general upper bound. Both following paragraphs match the normalized null and noncomoving timelike scope. Searched, no correction found. See 2207.00955 and 2405.04062 on averaging.
  - type: red-team
    result: pass
    of: safda9cab3
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Rescaling the null affine parameter changes the bound of one. Positive means on arbitrarily long finite intervals can also tend to zero, as in arXiv:2405.04062v2 (11). The record specifies normalization and reports the authors’ conclusion. No positive floor or absolute beginning is inferred.
---

[Borde, Guth and Vilenkin](https://arxiv.org/pdf/gr-qc/0110012) use an affine parameter along a light ray, a parameter with a scale fixed by normalization at the endpoint. In §II the integral of the expansion rate H over the parameter interval is bounded above by one. Equation (11) generalizes the argument using the relative motion of a family of test particles. The timelike case has a different bound and excludes the comoving case.

Section IV, pp. 3–4, distinguishes reaching the boundary of the inflating region from describing what lies beyond it. Quantum nucleation is one possibility the authors mention. A model matching their assumptions for our whole past has yet to be established here. See [the dispute over averaging](r-lesnefsky-averages.md) and [the conditional proof](../../arguments/arg-affine-bound.md). A finite interval with positive mean is an especially important control case.

This is a kinematic argument. No observed sample enters the bound. The acknowledgements name the Research Awards Committee of Southampton College, the US Department of Energy and the National Science Foundation. The arXiv title differs from the journal title in the registry. The DOI on arXiv links the two.
