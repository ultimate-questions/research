---
id: r-buballa-njl-hybrid-stars
kind: record
question: q-purpose-optimal-blackholes
statement: "Buballa's review (2005) joins NJL quark matter to hadronic equations of state by sharp transitions. Without quark pairing it finds a transition only at baryon chemical potentials of 1441 to 1478 MeV, where hadronic matter is at 4.5 to 5.4 times nuclear density, and no stable star with such a quark core. With the RKH set the highest mass falls from 2.07 to 1.97 solar masses for one hadronic model and stays at 1.88 for another. With paired quark matter it finds 1.53 to 1.77, and concludes that a neutron star well above two solar masses would seriously question this description of quark matter."
evidence:
  - source: buballa2005
    locator: "Section 7.1.1, p. 153; Section 7.1.2, pp. 154 to 157, Table 7.1; Section 7.2, pp. 160 to 165, Table 7.3; printed page numbers of the arXiv PDF, version 2"
    quote: "the observation of a neutron star with a mass well above two solar masses would seriously question our NJL-type description of the quark matter phase, using parameters which are fixed in vacuum"
created: {session: 20261224-e9c2cd, by: founder, date: 2026-12-24}
checks:
  - type: source-verified
    result: fail
    of: s6f4b5be39
    session: 20261224-e9c2cd
    by: founder
    date: '2026-12-24'
    fresh_context: true
    note: Fresh-context subagent fetched the arXiv listing of hep-ph/0402234 and the PDF of version 2 and read Tables 7.1 and 7.3 from the text and from page images. Every figure in the statement is in the source and the quote is word for word on p. 164. Fail on scope. The sentence on the highest masses (2.07 to 1.97, and 1.88 unchanged) gives the rows of the RKH set only and names no set, while the sentence before pools RKH and HK. For HK Table 7.3 prints 1.96 and 1.87, so the mass does not stay at 1.88 there. Second and smaller, the remark on stars well above two solar masses is drawn in the source from the result with paired quark matter (1.53 to 1.77), which the statement does not say. The locator is right and complete. Body slips were named as well. No retraction or erratum found on the listing or by one web search.
  - type: source-verified
    result: pass
    of: sf590bc387
    session: 20261224-e9c2cd
    by: founder
    date: '2026-12-24'
    fresh_context: true
    note: Second reading by the same fresh-context fact-checker after the statement was repaired for the recorded fail. Every number found in Tables 7.1 and 7.3 and on printed pp. 154 to 165 of arXiv hep-ph/0402234 version 2, quote word for word on p. 164. Two wording notes were not applied to the statement so that the check stands on the text that was read, and are answered in the body instead. They are that the range 1.53 to 1.77 is over both parameter sets and that the description in question is one with parameters fixed in vacuum.
---

Why it is here. [The sixth calculation on the strange quark mass](c-njl-strange-quark-mass-limit.md) builds stars from the same quark matter and other nucleon matter. This is what the source itself finds for stars. None of it is a benchmark of that calculation, since the hadronic equations of state differ.

The construction (p. 154). "we restrict ourselves to analyze sharp phase transitions from neutral hadronic matter to homogeneous neutral quark matter". The hadronic equations of state (Section 7.1.1, p. 153) are two from Brueckner theory, one with nucleons and leptons only, called BHF(N,l), and one with hyperons, a relativistic mean field one called RMF240, and one from a chiral model called χSU(3).

Transitions to quark matter without pairing, which the review marks (N) (Table 7.1, p. 157). From BHF(N,l) to RKH: at a baryon chemical potential of 1478 MeV, from 4.6 to 7.9 times nuclear density. To HK: at 1454 MeV, from 4.5 to 6.9. From χSU(3) to RKH: at 1477 MeV, from 5.4 to 7.9. To HK: at 1441 MeV, from 5.1 to 6.5. The other two hadronic equations of state give no transition without pairing (p. 156): the Brueckner one with hyperons "does not cross with the quark matter equation of state up to large density", and for RMF240 "a phase transition only takes place if diquark pairing is taken into account". P. 156: "a hadron-quark phase transition only takes place if strange quarks play a non-negligible role in the quark-matter phase", and at the transitions "we find about 25% strange quarks". The PDF text breaks the first of these at a line end as "hadron- quark" and "quark- matter".

Stars (p. 161). "It turns out, however, that for all transitions to normal or to CFL quark matter the effect is so strong that the star is rendered unstable." And: "There is no stable star with a CFL or a normal quark matter core." Table 7.3 (p. 165) gives the highest masses: for BHF(N,l) 2.07 solar masses with hadrons alone and 1.97 and 1.96 with a transition to RKH and HK quark matter without pairing. For χSU(3) 1.88 with hadrons alone and 1.88 and 1.87. For RMF240 1.55 with hadrons alone and no entry without pairing. With pairing of quarks the review says on p. 164 that the masses "scatter only between 1.53 and 1.77 solar masses". That range is over both parameter sets. For RKH alone the column of Table 7.3 gives 1.55 to 1.77. And "this description of quark matter" in the statement is, in the words of the sentence quoted in this record, one "using parameters which are fixed in vacuum".

A branch beyond (p. 163). "we cannot exclude the existence of so-called 3rd family solutions of compact stars [316] with pure quark matter cores", and: "the densities which are necessary to decide on this interesting point cannot be reached in our model, since we would have to choose quark number chemical potentials larger than the cut-off."

The caveat on heavy stars (p. 164). The remark follows from the result with paired quark matter: "the inclusion of color superconducting quark matter keeps the neutron star maximum mass well below two solar masses, independently of details of the hadronic equation of state. Hence, the observation of a neutron star with a mass well above two solar masses would seriously question our NJL-type description of the quark matter phase, using parameters which are fixed in vacuum." The paragraph before it, on the same page, is about the finding that quark cores are unstable. It says the results "rely on the assumption that the NJL model parameters which have been fitted in vacuum can be applied to dense matter. It is of course possible that this is not the case. Thus our arguments could also be turned around: If there were strong hints, e.g. for the existence of a pure CFL quark core in compact stars, this would indicate a considerable modification of the effective NJL-type quark interactions in dense matter."

Earlier work it cites (p. 152). Two earlier studies with the NJL model "found by both groups that quarks exist at most in a small mixed phase regime but not in a pure quark core", which the review traces "to the relatively large values for the effective bag constant and the effective strange quark mass". Those two studies were not opened.

Limits. The review does not vary the strange quark mass in its chapter on stars. Its remark on heavy stars is a judgement in a text last revised in January 2005. The review has one author. It says on p. 152 that the analysis of this chapter "has been done in Refs. [298, 299]", two papers with several authors, which were not opened. Later work on this model with a vector interaction between quarks was not looked for here.

Not opened: the journal version, on a host this session cannot reach.
