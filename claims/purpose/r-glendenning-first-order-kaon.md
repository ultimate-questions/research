---
id: r-glendenning-first-order-kaon
kind: record
question: q-purpose-optimal-blackholes
statement: Glendenning and Schaffner-Bielich (1999) treat kaon condensation in neutron stars as a first-order transition and write that they demonstrate why the Maxwell construction fails to assure equilibrium in multicomponent substances. They write that earlier work on such condensation, among it Thorsson, Prakash and Lattimer (1994), used that construction. Under Gibbs conditions the region of constant pressure vanishes and the mixed phase covers a much wider range of density. In their model the limiting mass decreases as the kaon's optical potential deepens, for which the threshold density is lower.
evidence:
- source: glendenning1999
  locator: Abstract; Section 1, p. 3, with reference 18 on p. 26; Section 3, pp. 12-13; Section 4, p. 20; pages of the PDF of arXiv version 1
  quote: We demonstrate explicitly why the Maxwell construction fails to assure equilibrium in multicomponent substances.
created:
  session: 20261223-116603
  by: founder
  date: 2026-12-23
checks:
  - type: source-verified
    result: pass
    of: s7d0ce64bf
    session: 20261223-116603
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: 'Fresh-context subagent opened the listing and the 27-page PDF of arXiv astro-ph/9810290 version 1. The quote matches the abstract. Page 3 says the Maxwell construction was used in previous work on first order kaon condensation and cites references 17 to 20; reference 18 on p. 26 is Thorsson, Prakash and Lattimer (1994). Page 12 has ''the region of constant pressure vanishes'' and ''the density range of the mixed phase is much wider''. Page 20 has the sentence on the limiting mass. Judgment calls: ''deepens'' stands for the paper''s increasing potential, backed by Table 1 on p. 13; the third sentence is said in the paper of one case, an optical potential of -140 MeV, and the paper finds no mixed phase at -80 and -90 MeV. The journal page was not opened.'
---

A published critique of the construction that c-kaon-strange-quark-mass-limit takes over from r-thorsson-kaon-benchmark-masses. Two fresh-context checkers reported it. It was then opened here as the PDF of the arXiv version. Read: the abstract, the introduction, the passage in Section 3 that compares the two constructions and the passage in Section 4 on the limiting mass. The rest was not read.

What it says about the earlier work. The introduction lists four earlier studies of first-order kaon condensation that used the Maxwell construction, the 1994 paper among them, and continues: "Unlike the previously cited work, we assure compliance with Gibbs criteria for equilibrium." Later in Section 3, on p. 17, it adds that in the 1994 paper the nucleons in the two phases were treated only implicitly through a phenomenological equation of state.

What changes. Section 3: applying the Gibbs condition, "the region of constant pressure vanishes and there is a continuous increase of the pressure", and the mixed phase "starts at a lower density and ends at a much higher density". Section 4 says that with the Maxwell construction there is a mechanical instability at the central densities for which the pressure stays constant, and that such an unstable region is absent under Gibbs conditions.

Why it matters for the ledger calculation. The calculation holds the pressure constant where the 1994 paper does. In most of its cases there is such a region, and the sign of its result turns on which of two families of stars, one on each side of that region, is heavier. This paper does not speak of two families. What it says is that the unstable region the Maxwell construction leaves "is absent when the phase transition is treated using Gibbs' conditions". That the two families would then not arise was at first only this project's inference. [The calculation was then redone with Gibbs conditions in bulk](c-kaon-gibbs-strange-quark-mass-limit.md), and there is one family of stars. The two phases used there, each with a charge of its own, are this project's construction inside the 1994 model. The 1994 paper does not provide them and this paper uses a different model.

On the direction of the effect. The sentence in Section 4 reads: "Naturally the limiting mass decreases with increasing potential (for which the condensate density threshold is lower)." The knob there is the depth of the kaon's optical potential in a relativistic mean field model. A deeper potential lowers the threshold and strengthens the condensate together. In the lowest-order chiral model of the 1994 paper a lighter strange quark lowers the threshold and weakens the attraction, because both scale with the strange quark mass. That contrast is this project's reading of the two models and not a statement of either paper.

The paper's own model is different from the 1994 one, so its numbers cannot be set beside those of the two ledger calculations in the 1994 model. [A third ledger calculation](c-kaon-meson-exchange-strange-quark-mass-limit.md) rebuilds the paper's own model from [its inputs](r-glendenning-kaon-model-inputs.md) and is tested against [the numbers the paper prints](r-glendenning-kaon-benchmarks.md). The sentence quoted above, that the limiting mass decreases as the potential deepens, is reproduced there. [A later analysis](r-kubis-gibbs-not-possible-chiral.md) reports that the Gibbs construction cannot be made in the 1994 model at all, which bears on the second ledger calculation.
