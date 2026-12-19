---
id: r-garcia-saenz-nec-claim
kind: record
question: q-cosmos-origin
statement: In the Discussion of arXiv:2405.04062v2, Garcia-Saenz, Hua and Zhao write that their theorem leads to the conclusion that any model of the early universe that respects the null energy condition must, within general relativity, be either singular or geodesically incomplete.
evidence:
- source: garciasaenz2024
  locator: 'arXiv:2405.04062v2, PDF p. 4, Section VI (Discussion), second paragraph, fourth sentence. In the arXiv source file AmendedBGV_arxiv2.tex it is line 183.'
  quote: Thus our theorem leads to the conclusion that any model of the early universe that respects the NEC must, within general relativity, be either singular or geodesically incomplete.
created: {session: 20261218-617bfc, by: founder, date: 2026-12-19}
revisions:
  - {session: 20261218-617bfc, by: founder, date: 2026-12-19, note: Corrected the locator from the third to the fourth sentence of the paragraph after a fresh reviewer's failed source check.}
checks:
  - type: source-verified
    result: fail
    of: sf7a3a18cb
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Fresh reviewer opened arXiv:2405.04062v2 PDF (SHA-256 e44cbfbe…92a5) and TeX (AmendedBGV_arxiv2.tex line 183). Statement and quote match character for character in both. Fail on the locator only: the quoted sentence is the fourth of the second Discussion paragraph and the locator says third. Version 1 lacks the sentence. No erratum found in one search. Journal text unreachable.'
  - type: source-verified
    result: pass
    of: s7004fcc9c
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Recheck after the locator repair, by a second fresh checker. Quote identical in the version 2 PDF (p. 4, right column, Section VI, second paragraph, fourth sentence) and at line 183 of the version 2 TeX. Version 1 TeX has no such sentence. The arXiv comment reads ''5 pages; v2: references added''. The checker rederived the flat-or-open argument and the closed counterexample and agrees. That the paper''s class of models includes closed space is a reading and not something the paper says. The body now marks it. Printed Phys. Rev. D text, INSPIRE and Crossref not reachable.'
---

[The arXiv PDF, version 2](https://arxiv.org/pdf/2405.04062v2), SHA-256 `e44cbfbee159bff9fdbdd96329c8cc8e7c733afbf87d515a8a1b3c2378a992a5`. The sentence before it reads that in general relativity a rising Hubble rate "typically translates into a violation of the null energy condition (NEC)". The source says only “our theorem”. The paragraph opens with Theorem 4, so that is taken to be the one meant. It is stated for a scale factor multiplying a spatial geometry that the paper describes as "a singularity-free Euclidean manifold, not necessarily maximally symmetric" (p. 2). That class includes closed space. This is a reading: the word “closed” does not occur in the paper, and “Euclidean” is taken to mean a positive-definite spatial metric, since the phrase allows geometries that are not maximally symmetric.

**The sentence is new in version 2.** Version 1 says only that a rising Hubble rate "translates into a violation" and draws no conclusion about every model. The arXiv comment for version 2 reads "references added". Both TeX files were compared in this session.

**It does not hold as written.** In general relativity the rate of change of the Hubble rate is the curvature term K/a² minus a multiple of the sum of density and pressure. With closed space the first term can make it positive while the null energy condition holds. The [closed example of Ellis and Maartens](r-ellis-static-past.md) is such a case: its density plus pressure and its Hubble rate derivative are [both positive](c-ellis-nec-hdot.md), its curvature stays bounded and its light rays have unlimited past length. Version 2 cites the Ellis and Maartens paper in its Section IV as an example of an emergent cosmology. Version 1 does not. For a flat or open homogeneous and isotropic model whose scale factor changes, the conclusion does follow: the Hubble rate cannot rise, so an expanding phase has a past of finite length and a contracting one a future of finite length. Static flat empty space is a trivial exception. A fresh checker pointed out that the first wording here, “for flat or open space the sentence is correct”, was too broad. Spatial geometries that are not maximally symmetric are not covered by this argument. This paragraph is a derivation made in this session and in a [fresh reviewer's report](../../docs/replications/20261218-617bfc/two/report.md), section 3.9. It is not something the source reports.

The paper's [Theorem 3](r-garcia-saenz-floor.md) and Theorem 4 are statements about geometry alone and are unaffected. The journal version was not reachable, so whether the sentence appears in print is unknown. The arXiv record shows versions 1 and 2 only and gives the journal reference Phys. Rev. D 110 (2024), L061304. The second fresh checker ran one web search and found no erratum or comment. INSPIRE and Crossref were not reachable.
