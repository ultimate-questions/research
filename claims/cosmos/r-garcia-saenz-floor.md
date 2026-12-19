---
id: r-garcia-saenz-floor
kind: record
question: q-cosmos-origin
statement: Garcia-Saenz, Hua and Zhao state that a null or noncomoving timelike geodesic is past-incomplete if its expansion relative to the specified timelike geodesic congruence, averaged over affine parameter from every allowed earlier starting point to one fixed endpoint, has a common strictly positive lower bound.
evidence:
- source: garciasaenz2024
  locator: arXiv:2405.04062v2, §II pp. 1–2 definition of C, Eqs. (1)–(4) and the paragraph after (4), §III p. 3, Theorem 3 (amended BGV), Eq. (8) and the sentences just below it through the qualification about the reference parameter.
created:
  session: 20261217-6fe917
  by: founder
  date: 2026-12-17
revisions:
  - {session: 20261217-ea1f98, by: founder, date: 2026-12-18, note: Restricted the path and expansion to the definitions in §II and included their location.}
checks:
  - type: source-verified
    result: pass
    of: s2e5e47221
    session: 20261217-6fe917
    by: founder
    date: '2026-12-17'
    fresh_context: true
    note: Fresh reviewer opened arXiv:2405.04062v2 §III p. 3 Theorem 3 and Eq. (8), matching a common positive bound for all earlier starting points at a fixed endpoint and the past-incomplete conclusion. Recomputed the lightlike example in (11). Crossref, OpenAlex and INSPIRE searches found no correction, retraction or failed replication.
  - type: source-verified
    result: fail
    of: s2e5e47221
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Rechecked the 20261217-6fe917 pass against arXiv:2405.04062v2. §III p. 3 (8) matches the endpoint and quantifiers but refers to C. The unrestricted wording omits the domain defined in §II pp. 1–2 (1)–(4) and the paragraph after (4). Specify a null or nonparallel timelike observer and the reference congruence. Searched for corrections, none found.
  - type: red-team
    result: fail
    of: s2e5e47221
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    note: Tried a comoving path in the expanding flat de Sitter patch. Cosmic expansion is constant positive yet proper time runs back without bound. For this path γ = 1, the denominator in (1) vanishes and F in (4) diverges. The theorem excludes that substitution. The summary needs to say so.
  - type: source-verified
    result: pass
    of: s2b73da91b
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    fresh_context: true
    note: Fresh reviewer with prior checks removed opened arXiv:2405.04062v2 §II pp. 1–2 and §III p. 3. Verified the observer path, future-oriented nonparallel tangents after (4), affine average and single Δ for all earlier points at fixed endpoint in (8). Crossref, arXiv, OpenAlex and INSPIRE searches found no applicable correction. APS page inaccessible.
  - type: source-verified
    result: pass
    of: s2b73da91b
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    note: Lead opened the arXiv v2 source (SHA-256 d563a022...54d5). AmendedBGV_arxiv2.tex line 48 defines the timelike geodesic congruence and the geodesic with affine parameter, line 72 requires tangents future-oriented and not parallel, lines 106-110 give Theorem 3 with one positive bound for all starting points up to a fixed endpoint. A fresh reviewer quoted the same text without seeing this record. Journal version not reachable. arXiv has no later version.
  - type: red-team
    result: pass
    of: s2b73da91b
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    note: 'Attacked through a fresh reconstruction of the proof and 17 test spacetimes (docs/replications/20261218-617bfc/two/report.md sections 3.2-3.8). The statement stands as a report of the theorem. Limits it does not state: the congruence must exist along the whole past of the path, the condition is sufficient and not necessary, and where it holds the region may still be extendible (flat and open de Sitter, Milne). A sentence in the same paper''s Discussion goes further than the theorem and fails for closed space (r-garcia-saenz-nec-claim).'
---

[Garcia-Saenz, Hua and Zhao](https://arxiv.org/pdf/2405.04062) give the bound in Eqs. (9)–(10). A common lower bound can depend on the final endpoint. It cannot shrink as the starting point recedes. For their example in Eqs. (7) and (11) the mean is positive at every finite lookback but tends to zero. The expanding de Sitter example following Eq. (11) has constant positive mean.

The reference observers form a family of freely falling timelike paths. In §II, the observer tangent and reference velocity are future oriented and nonparallel. For a timelike observer traveling with the reference flow, γ would equal one. The denominator in Eq. (1) would vanish and Eq. (4) would give no finite bound. Substituting the ordinary cosmological expansion on that path would change the test.

This theoretical paper addresses the [averaging issue](r-lesnefsky-averages.md) in the [original argument](r-bgv-affine-bound.md). These papers belong to the same argument. The authors acknowledge NSFC support. No observation establishing the premise for our universe is supplied by this theorem. The [ledger proof](../../arguments/arg-affine-bound.md) uses an eventual bound on integer lengths in the normalized null case. The full differential geometry and the continuous theorem remain outside that proof.
