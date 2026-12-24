---
id: r-buballa-njl-model-parameters
kind: record
question: q-purpose-optimal-blackholes
statement: "Buballa's review (2005) writes the three-flavour model of Nambu and Jona-Lasinio with a four-point coupling G, a six-point coupling K that mixes the flavours, a cutoff and the quark masses of the Lagrangian, and solves it in mean field with a sharp cutoff on the three-momentum. Its Table 3.1 gives the parameter set RKH as a cutoff of 602.3 MeV, G times the cutoff squared 1.835, K times its fifth power 12.36 and masses of 5.5 and 140.7 MeV, and the set HK as 631.4 MeV, 1.835, 9.29, 5.5 and 135.7 MeV. The bag constant of the model is not an input. It follows from the interaction."
evidence:
  - source: buballa2005
    locator: "Section 2.3, p. 33; Section 2.2.1, p. 26; Section 3.1, equations 3.1 to 3.5 and Table 3.1, pp. 54 to 58; Section 3.2.1, equations 3.6 to 3.8, p. 58; Section 3.3.2, equations 3.13 to 3.16, p. 65; printed page numbers of the arXiv PDF, version 2"
    quote: "it is not an input parameter of the model, but a dynamical consequence of the interaction"
created: {session: 20261224-e9c2cd, by: founder, date: 2026-12-24}
checks:
  - type: source-verified
    result: pass
    of: sc4bba0917
    session: 20261224-e9c2cd
    by: founder
    date: '2026-12-24'
    fresh_context: true
    note: Fresh-context subagent fetched the arXiv listing of hep-ph/0402234 and the PDF of version 2 (194 pages, stamped 27 Jan 2005), converted it with pdftotext and rendered the page of Table 3.1 to an image. It matched the Lagrangian and its two couplings on printed pp. 54 to 55, the five parameters on p. 56, the mean-field potential of equation 3.6 on p. 58, the sharp three-momentum cutoff on p. 26, all ten figures of the RKH and HK columns of Table 3.1 on p. 57 and the bag constant of equation 3.8 on p. 58. The quote is word for word on p. 33, where it is said of the two-flavour definition, which the body says. Every part of the locator is right. It named slips in the body (a quotation placed on p. 57 that is on p. 56, a sentence that straddles pp. 56 to 57, a vector term that the source calls vector and axial-vector, two judgements without a page), which the author corrected afterwards. Listing shows two versions and no withdrawal. One web search for an erratum found none. INSPIRE and the journal page not opened.
---

Why it is here. [The fifth calculation on the strange quark mass](c-strange-quark-matter-mass-limit.md) used the bag model, and its answer turned on whether the bag constant or the transition density was held fixed while the strange quark mass was changed. This is a model in which the term that stands where the bag constant stood is computed. [The sixth calculation](c-njl-strange-quark-mass-limit.md) takes its equations and its two parameter sets from here.

The equations. The Lagrangian is equation 3.1 (p. 54), with a term symmetric under the chiral group with coupling G (3.2) and a determinant in flavour space with coupling K (3.3), which the review calls the 't Hooft interaction. The gap equation is 3.5 (p. 55): the constituent mass of a flavour is its Lagrangian mass less 4 G times its own condensate plus 2 K times the product of the other two condensates. The thermodynamic potential in mean field is 3.6 (p. 58): a gas of quasiparticles for each flavour, plus 2 G times the sum of the squared condensates, less 4 K times the product of the three, plus a constant "conveniently chosen such that the minimal solution of Ω in vacuum is zero". The bag constant is 3.8 (p. 58): the potential at zero temperature and zero chemical potentials with the condensates set to zero. For two flavours the review says of the same definition (p. 33): "Like in the bag model, B describes the pressure difference between the trivial and the non-trivial vacuum, but it is not an input parameter of the model, but a dynamical consequence of the interaction". P. 26 says the review regularises the model with "a sharp 3-momentum cut-off Λ, unless stated otherwise".

The parameters. P. 56: "The model specified in Sec. 3.1.1 contains five parameters", the two masses, the two couplings and the cutoff. P. 56 says Table 3.1, which is on p. 57, lists "three different parameter sets taken from the literature": RKH (Rehberg, Klevansky and Hüfner), HK (Hatsuda and Kunihiro) and LKW (Lutz, Klimt and Weise), the last with a vector and axial-vector interaction as well. Both RKH and HK set the light mass to 5.5 MeV and fit the pion decay constant and the masses of the pion, the kaon and the eta prime. The eta is then too light by 6 parts in a hundred in RKH and 11 in HK. P. 56 says that K times the fifth power of the cutoff is more than 30 parts in a hundred larger in RKH than in HK, and, in a sentence that runs from p. 56 onto p. 57, that the reason "lies in the different treatment of the η′-meson". P. 58: "In the numerical calculations presented in this work, we will mostly employ the parameters of RKH." The original papers of the two sets were not opened. The arXiv version of Hatsuda and Kunihiro's report (hep-ph/9401310) holds only its first chapter, as its listing says.

Neutral matter. For matter in beta equilibrium the review adds "a non-interacting gas of massless fermions" for the electrons (p. 65, equation 3.13), sets the chemical potentials of the down and the strange quark equal and that of the up quark lower by the electron's (3.15) and demands charge neutrality (3.16). It counts densities in units of 0.17 per cubic fm (p. 29).

How the review itself changes the strange quark mass. P. 67: "The easiest way to reduce Ms is to choose a lower value of the current mass ms. If we leave all other parameters unchanged", and then numbers for 85 MeV. So changing the strange quark mass of the Lagrangian with the couplings and the cutoff held as fitted is a step the source takes itself. It does not say that this is how the couplings would behave if the strange quark mass of nature were different.

Limits. The review says on p. 6 that such models have "no gluons" and "do not have the confinement property of QCD". This session's own reading, not the review's: the cutoffs of 602 and 631 MeV are not far above the quark chemical potentials of 480 to 493 MeV at which the review finds its transitions without pairing, a third of the baryon chemical potentials of 1441 to 1478 MeV on its p. 157. The review says on p. 164 that its results "rely on the assumption that the NJL model parameters which have been fitted in vacuum can be applied to dense matter. It is of course possible that this is not the case." The sixth calculation leaves out the pairing of quarks, which the review treats at length and which changes where the transition lies.

Not opened: the journal version, on a host this session cannot reach.
