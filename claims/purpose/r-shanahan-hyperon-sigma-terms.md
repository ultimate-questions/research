---
id: r-shanahan-hyperon-sigma-terms
kind: record
question: q-purpose-optimal-blackholes
statement: Shanahan, Thomas and Young (2013) fit a chiral expansion to lattice results for the masses of the baryon octet and obtain strange sigma terms, as fractions of each baryon mass, of 0.022 for the nucleon, 0.141 for the Lambda, 0.172 for the Sigma and 0.239 for the Xi, with statistical uncertainties of 0.006 for the nucleon and 0.008 for the others. For the nucleon they give a strange sigma term of 21 ± 6 MeV.
evidence:
  - source: shanahan2013
    locator: "Abstract, p. 1; equations 1 and 3, p. 1; Table I, p. 2; pages of the PDF of arXiv version 1"
    quote: Using the Feynman-Hellmann relation, we evaluate sigma commutators for all octet baryons.
created: {session: 20261223-116603, by: founder, date: 2026-12-23}
checks:
  - type: source-verified
    result: pass
    of: seb0df20e6
    session: 20261223-116603
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: Fresh-context subagent opened arXiv 1205.5365 version 1, 4 pages, the only version. Quote is word for word in the abstract. Table I on p. 2 was read on the rendered page and its strange column gives 0.022(6)(0), 0.141(8)(1), 0.172(8)(1), 0.239(8)(1) with the first uncertainty statistical. 21 plus or minus 6 MeV is in the abstract and on pp. 1 and 4. The checker recomputed the products with the baryon masses and the slope ratios. Two slips in the body were reported and corrected. Journal version not opened, so the printed table was not compared with the preprint.
---

Why it is here. [The fourth calculation](c-hyperon-strange-quark-mass-limit.md) asks what a lighter strange quark does to the highest mass of a neutron star with hyperons. Its first rule moves each hyperon's mass above the nucleon's in proportion to the strange quark mass. A critic inside the session pointed out that lattice results give the response of each baryon directly and that the response is smaller than the first rule supposes. This record holds those results, and the calculation now runs a second rule built on them.

What a strange sigma term is. Equation 1 on p. 1 defines the sigma term of a baryon for a quark flavour as the quark mass times the matrix element of that flavour's scalar density in the baryon, and a barred version as that divided by the baryon mass. By the Feynman-Hellmann relation, equation 5 on p. 3, the sigma term is the quark mass times the derivative of the baryon mass with respect to it. So it says by how many MeV the baryon mass moves, to first order, when the strange quark mass is changed by a given fraction.

The numbers. Table I on p. 2, column for the strange quark, gives the barred terms with a statistical and a model uncertainty: nucleon 0.022(6)(0), Lambda 0.141(8)(1), Sigma 0.172(8)(1), Xi 0.239(8)(1). The same table gives the fitted masses, 0.959, 1.129, 1.188 and 1.325 GeV, beside the experimental ones. The abstract and the text give the nucleon's strange sigma term as 21 ± 6 MeV, and p. 4 says the quoted errors include all systematic and model-dependent uncertainties combined in quadrature.

How the calculation uses them. It multiplies each fraction by the baryon mass it uses elsewhere and gets about 21, 157, 205 and 315 MeV. Whether to multiply by the fitted or the experimental mass makes a difference of between about half a part and two parts in a hundred, largest for the nucleon, and the choice of the experimental one is this project's. The differences between each hyperon and the nucleon are then 0.73 to 0.78 of what the first rule gives.

Beside the other value in the ledger. [A direct lattice calculation](r-alexandrou-strange-sigma-term.md) gives 45.6 MeV for the nucleon where this paper gives 21 ± 6. The two do not agree within this paper's stated uncertainty. The fourth calculation uses each with its own rule and reports both.

What this paper is and is not. It is an extrapolation of one collaboration's lattice results with a chiral expansion, by three authors, four pages long. The text names the PACS-CS Collaboration as the source of the lattice results throughout, while the caption of Figure 2 on p. 3 names another collaboration. The arXiv version was not updated after 2012 and the paper appeared in 2013, so whether the printed table equals the one read here is not known. No later determination of the hyperon sigma terms was looked for. Not opened: the journal version, Phys Rev D 87:074503, whose host is not reachable from this environment.
