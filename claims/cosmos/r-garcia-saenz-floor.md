---
id: r-garcia-saenz-floor
kind: record
question: q-cosmos-origin
statement: Garcia-Saenz, Hua and Zhao state that a geodesic is past-incomplete if, for a fixed reference endpoint, the average expansion from every allowed earlier starting point to that endpoint has a common strictly positive lower bound.
evidence:
- source: garciasaenz2024
  locator: arXiv:2405.04062v2, §III p. 3, Theorem 3 (amended BGV), Eq. (8) and the sentences just below it through the qualification about the reference parameter.
created:
  session: 20261217-6fe917
  by: founder
  date: 2026-12-17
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
---

[Garcia-Saenz, Hua and Zhao](https://arxiv.org/pdf/2405.04062) give the bound in Eqs. (9)–(10). A common lower bound can depend on the final endpoint. It cannot shrink as the starting point recedes. For their example in Eqs. (7) and (11) the mean is positive at every finite lookback but tends to zero. The expanding de Sitter example following Eq. (11) has constant positive mean.

This theoretical paper addresses the [averaging issue](r-lesnefsky-averages.md) in the [original argument](r-bgv-affine-bound.md). These papers belong to the same argument. The authors acknowledge NSFC support. No observation establishing the premise for our universe is supplied by this theorem. The [ledger proof](../../arguments/arg-affine-bound.md) uses an eventual bound on integer lengths in the normalized null case. The full differential geometry and the continuous theorem remain outside that proof.
