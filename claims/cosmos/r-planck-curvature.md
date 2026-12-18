---
id: r-planck-curvature
kind: record
question: q-cosmos-origin
statement: The Planck Collaboration reports 68% constraints on the curvature parameter Ω_K of −0.044 (+0.018, −0.015) from TT,TE,EE+lowE, −0.0106 ± 0.0065 after adding lensing and 0.0007 ± 0.0019 after also adding BAO.
evidence:
- source: planck2018
  locator: arXiv:1807.06209v4, §7.3 Spatial curvature, pp. 41–42, Eqs. (46b), (47a) and (47b) respectively.
created:
  session: 20261217-6fe917
  by: founder
  date: 2026-12-17
checks:
  - type: source-verified
    result: pass
    of: s24134a586
    session: 20261217-6fe917
    by: founder
    date: '2026-12-17'
    fresh_context: true
    note: Fresh reviewer opened arXiv:1807.06209v4 pp. 41–42, verified all signs, digits, 68% labels and nested datasets in (46b), (47a) and (47b). OpenAlex, Crossref and INSPIRE checked. The corrigendum concerns (87a,b), see p. 59 n. 44. Handley (1908.09139) questions dataset compatibility. Efstathiou and Gratton (2002.06892) explore alternative likelihoods.
  - type: source-verified
    result: pass
    of: s24134a586
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Rechecked the earlier pass in arXiv:1807.06209v4 §7.3 pp. 41–42. Matched −0.044 (+0.018, −0.015), −0.0106 ± 0.0065 and +0.0007 ± 0.0019, all 68%, with the nested data in (46b), (47a), (47b). Searched for corrections. The p. 59 corrigendum covers (87a,b).
  - type: red-team
    result: pass
    of: s24134a586
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Compared 68% with 95% entries, alternative likelihoods and the sign convention. Handley (1908.09139) challenges data compatibility and Efstathiou and Gratton (2002.06892) revisit likelihood choices. None changes the quoted fit. The shared data give neither independent confirmations nor a fit of the emergent model.
---

[Planck 2018 VI](https://arxiv.org/pdf/1807.06209) varies curvature in an extension of the base cosmological model. The temperature and polarization spectra, added lensing reconstruction and added baryon acoustic oscillation (BAO) data form nested analyses. Figure 29 and §7.3 describe the geometric degeneracy and sensitivity to polarization modeling. All three estimates share sky data. Counting them as three replications would exaggerate precision. [The earlier baryon record](r-planck-baryon-density.md) uses this same paper.

In the convention Ω_K = −K/(a₀H₀)² ([Baumann, after Eq. 31](https://arxiv.org/pdf/0907.5424#page=21)), positive spatial curvature means a negative Ω_K. The joint range covers both signs. This leaves room for a small positive spatial curvature of the kind invoked in [the emergent model](r-ellis-static-past.md). Transferring a fitted interval to a different cosmology requires matching its predictions for the data or fitting that model anew. No direct inference to a first instant follows.

This is an observational parameter fit. Sky selection, calibration, priors, effective sample size, blinding and preregistration have not been audited. The paper describes ESA member-state funding and NASA contributions in its opening mission note. For opposing readings of the data combination, see the abstracts of [Handley](https://arxiv.org/pdf/1908.09139), who reports tension, and [Efstathiou and Gratton](https://arxiv.org/pdf/2002.06892), who revisit the likelihood and find consistency with flatness. These reanalyses of overlapping data are leads for a separate audit.
