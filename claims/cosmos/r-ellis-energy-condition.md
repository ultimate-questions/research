---
id: r-ellis-energy-condition
kind: record
question: q-cosmos-origin
statement: Ellis and Maartens write in arXiv:gr-qc/0211082v4 that although Emergent Universes admit closed trapped surfaces, these do not lead to a singularity, since K = +1 and the weak energy condition is violated in the past.
evidence:
- source: ellis2004
  locator: 'arXiv:gr-qc/0211082v4, PDF p. 3, first paragraph, last sentence. In the arXiv source file EMERGfin.tex it is lines 254–257.'
  quote: Even though Emergent Universes admit closed trapped surfaces, these do not lead to a singularity, since $K=+1$ and the weak energy condition is violated in the past
created: {session: 20261218-617bfc, by: founder, date: 2026-12-19}
checks:
  - type: source-verified
    result: pass
    of: sf6251539d
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: Fresh reviewer opened arXiv:gr-qc/0211082v4 PDF (SHA-256 63b6904d…02cd) and EMERGfin.tex lines 254–257. Quote is a character-for-character substring of the TeX and matches PDF p. 3, first paragraph, last sentence. Same sentence in v2 and v3 and absent from v1. The reviewer also opened the preprint of the cited reference 13 (arXiv:gr-qc/0304039), which speaks of ρ + 3p and does not mention the weak condition. Journal text and publisher errata unreachable.
---

[The arXiv PDF, version 4](https://arxiv.org/pdf/gr-qc/0211082v4), SHA-256 `63b6904d124bafdd90a01e8f3d8c27db41fb20c5ad88a84cee41c42c5aee02cd`. The quote keeps the TeX markup of the source file. The sentence cites the paper's reference 13 for support. Version 2 of the paper lists that reference as arXiv:gr-qc/0304039. Its [preprint](https://arxiv.org/pdf/gr-qc/0304039), version 1, SHA-256 `82658030b72c49c4326e3a16351826994d993a40b5bd57c123c95658d66d2061`, never uses the words “weak energy”. Its conclusion reads: “They necessarily lead to a singularity only if ρ + 3p > 0. When ρ + 3p < 0 and k = +1, singularity avoidance is possible.” The journal form of that reference was not opened.

**The paper's own matter satisfies the weak condition.** The weak energy condition asks for non-negative density and non-negative density plus pressure. The paper's matter is ordinary matter with equation of state parameter between −1/3 and 1 and a scalar field with a potential (p. 2, around Eqs. (3)–(7)). For these, density plus pressure equals the squared field velocity plus a non-negative matter term. The total density is positive in any closed model, because the Friedmann equation makes it proportional to H² + 1/a². In the [exact radiation example](r-ellis-static-past.md) both quantities are [positive at all times](c-ellis-nec-hdot.md). What fails whenever the expansion accelerates is the strong condition, density plus three times pressure. This reading is a derivation made in this session and independently in a [fresh reviewer's report](../../docs/replications/20261218-617bfc/two/report.md), section 2.4. The source does not say it.

The likeliest reading is that "weak" stands where "strong" was meant. That is a judgment, and the cited reference supports it. No equation in the paper depends on the sentence and its conclusion, that these solutions have no singularity, holds for the exact example. It matters when the model is compared with theorems that assume the null or weak condition. The model satisfies those conditions and avoids such theorems through closed space. The fresh reviewer found the same sentence in versions 2 and 3 on arXiv. The journal text was not reachable and no correction was searched for beyond the arXiv versions.
