---
id: r-ellis-curvature-formulas
kind: record
question: q-cosmos-origin
statement: For their closed radiation and cosmological constant example, Ellis and Maartens give K = +1, H = ȧ/a, Ω(t) − 1 = K/(a²H²), a(t) = aᵢ[1 + exp(√2 t/aᵢ)]^(1/2), Nₑ = ln(aₑ/aᵢ) and the approximation Ωₑ − 1 ≈ 2 exp(−Nₑ).
evidence:
- source: ellis2004
  locator: 'arXiv:gr-qc/0211082v4, p. 1 Eq. (1) and right column conditions (b) and K = +1 below it, p. 2 §II right column closed model with radiation and cosmological constant and Eqs. (10)–(12).'
created: {session: 20261217-ea1f98, by: founder, date: 2026-12-18}
checks:
  - type: source-verified
    result: pass
    of: s7ebfd2066
    session: 20261217-ea1f98
    by: founder
    date: '2026-12-18'
    fresh_context: true
    note: Fresh reviewer checked arXiv:gr-qc/0211082v4 PDF p. 1 (1), (b) and K, p. 2 §II (10)–(12) and EMERGfin.tex lines 47, 110, 118, 221–227, 234–235 and 241. The exponent in (12) is printed as −Nₑ. Re-derivation disagrees with it. Searched arXiv, INSPIRE, Crossref and OpenAlex, no correction found. Journal text unavailable.
  - type: source-verified
    result: pass
    of: s7ebfd2066
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    note: Lead opened the arXiv v4 source (SHA-256 04dc0682...886e) and PDF. EMERGfin.tex lines 46-48 give Eq. (1), 225-228 Eq. (10), 233-236 Eq. (11) and 240-242 Eq. (12) printed as 2e^{-N_e}, on PDF pp. 1-2 as the locator says. A fresh reviewer transcribed the same forms without seeing this record and found Eq. (12) unchanged in the v2 and v3 sources. Journal text not reachable. No correction searched beyond arXiv versions.
---

[The arXiv PDF, version 4](https://arxiv.org/pdf/gr-qc/0211082v4) uses aᵢ for the limiting radius and aₑ for the scale factor at the chosen time tₑ. The radical in Eq. (10) covers the 2 alone in the numerator of the exponential. In [the arXiv source](https://arxiv.org/src/gr-qc/0211082v4), the file `EMERGfin.tex` gives the same expressions in lines 47, 110, 118 and 217–242. Equation (11) also gives a late-time approximation for Nₑ. The equality using the logarithm is the definition used here.

This record is a transcription. A [separate calculation](c-ellis-curvature-decay.md) compares Eq. (12) with the earlier equations. The journal page required a subscription for the full article, so the scope is limited to the arXiv version. Both files express one theoretical model. See [the model record](r-ellis-static-past.md) for assumptions, stability, funding and the distinction from later scenarios with an exit from inflation.
