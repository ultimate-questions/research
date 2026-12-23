---
id: r-ellis-static-past
kind: record
question: q-cosmos-origin
statement: Ellis and Maartens describe a closed model with radiation and a cosmological constant whose scale factor approaches an Einstein static value in the infinite past, with a finite number of e-folds at any finite time and no end to inflation in that example.
evidence:
- source: ellis2004
  locator: arXiv:gr-qc/0211082v4, §II p. 2 right column around Eqs. (10)–(11) and p. 3 opening paragraph on the exact model in Eq. (10).
created:
  session: 20261217-6fe917
  by: founder
  date: 2026-12-17
checks:
  - type: source-verified
    result: pass
    of: s8fa21b15e
    session: 20261217-6fe917
    by: founder
    date: '2026-12-17'
    fresh_context: true
    note: Fresh reviewer opened arXiv:gr-qc/0211082v4 pp. 2–3, checked radiation and cosmological constant, derived finite e-folds from Eq. (10) and matched the no-exit caveat. §IV discusses homogeneous instability. OpenAlex, INSPIRE and Crossref searches found no retraction or correction. Stability of related models remains disputed.
  - type: source-verified
    result: pass
    of: s8fa21b15e
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Checked arXiv:gr-qc/0211082v4 §II pp. 2–3, (10)–(11) and the first paragraph on p. 3. Radiation plus a cosmological constant, static past limit, finite log growth to finite time and no exit all match. Searched, no correction found. The separate exponent issue in (12) does not enter this statement.
  - type: red-team
    result: pass
    of: s8fa21b15e
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Took the past limit in (10), checked affine length with a positive limiting radius, and tested the later exit scenario and the instability discussion against the exact example. An exit requires changing the model. Homogeneous instability would challenge physical realization without removing the exact trajectory.
---

[Ellis and Maartens](https://arxiv.org/pdf/gr-qc/0211082) give an exact example in which the size of space approaches a positive constant toward the past. An e-fold is one unit of increase in the natural logarithm of the scale factor. The example illustrates how a long past and limited accumulated expansion can coexist.

Keep Eq. (10) separate from the later scenarios with an exit into a hot phase. Section III introduces an inflationary potential and §IV discusses fine-tuning of initial conditions. The authors discuss observational limits on very small positive curvature on pp. 5–6. Section IV also discusses instability under homogeneous perturbations. Realization in our universe remains an additional question. The [curvature measurement](r-planck-curvature.md) tests one prerequisite under additional model assumptions.

This is a theoretical construction. It requires a physical review of the assumptions. The acknowledgements list NRF and PPARC. No independent reconstruction of the solution or quantum stability analysis is recorded here.
