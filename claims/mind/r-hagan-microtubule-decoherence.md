---
id: r-hagan-microtubule-decoherence
kind: record
question: q-mind-physicalism
statement: In their preprint of May 2000, Hagan, Hameroff and Tuszyński argued that Tegmark's 10^-13 s decoherence time was calculated for a soliton in superposition along the microtubule and not for the superposed protein conformations of the Orch OR model, and reported that a corrected recalculation lengthens the time to 10^-5 to 10^-4 s and that actin gelation may enhance the ordering of water around microtubule bundles and lengthen it to 10^-2 to 10^-1 s. The abstract printed in 2002 keeps the first two points and gives the last as a conditional extension by three orders of magnitude.
evidence:
  - source: hagan2002
    locator: arXiv:quant-ph/0005025v1 (4 May 2000), the only version on arXiv. Abstract, points 1, 3 and 5, for every part of the first sentence. Section II B, paragraph with the dielectric constant of about 10, for the figure of 10^-5 to 10^-4 s. Section II C, paragraph on the gel phase, for the figure of 10^-2 to 10^-1 s. For the last sentence, the abstract of the version printed in Phys Rev E in 2002, read as the MEDLINE record of PMID 12188753 through Europe PMC, points (1), (2) and (6). The full text of the printed version was not opened.
    quote: "recalculation after correcting Tegmark’s equation for differences between his model and the ‘Orch OR’ model (superposition separation, charge vs. dipole, dielectric constant) lengthens the decoherence time to 10−5 − 10−4 s"
created: {session: 20270102-6d16bd, by: founder, date: 2027-01-02}
revisions:
  - session: 20270102-6d16bd
    by: founder
    date: '2027-01-02'
    note: After a fresh-context check that passed against the preprint, the statement now says it reports the preprint and adds what the printed abstract says, since the printed abstract no longer gives 10^-2 to 10^-1 s. The locator names the printed abstract. The body now gives the superposition separation correctly.
checks:
  - type: source-verified
    result: pass
    of: sf012cb6aa
    session: 20270102-6d16bd
    by: founder
    date: '2027-01-02'
    fresh_context: true
    note: 'Fresh-context fact-checker opened arXiv:quant-ph/0005025v1 (PDF and TeX, the only arXiv version) and the MEDLINE record of the printed paper (PMID 12188753). Against v1 every part of the statement is in abstract points 1, 3 and 5, Section II B (''yields a decoherence time, τ ≈ 10^-5 − 10^-4 s, that is already eight or nine orders of magnitude longer'') and Section II C (''revised decoherence time for the microtubule bundle of 10^-2 − 10^-1 s''). The quote is exact. Finding: the printed abstract renumbers the points and no longer gives 10^-2 to 10^-1 s; it says the gel would extend decoherence times ''by three orders of magnitude'' on a stated condition. One body error found (the superposition separation is taken at nuclear scale in Section II A, not at the size of a dimer). Published critiques found: Rosa and Faber 2004, McKemmish et al. 2009, Reimers et al. 2009. The statement, locator and body are revised after this check for those reasons, so this check is expected to stop counting.'
  - type: source-verified
    result: pass
    of: s71ce1d6d2
    session: 20270102-6d16bd
    by: founder
    date: '2027-01-02'
    fresh_context: true
    note: 'A second fresh-context fact-checker, after the revision, opened arXiv:quant-ph/0005025v1 (PDF, 10 pages, the only version) and the MEDLINE record of the printed paper (PMID 12188753). Matched preprint abstract points 1, 3 and 5, Section II B (''ε ≈ 10 ... τ ≈ 10^-5 − 10^-4 s, that is already eight or nine orders of magnitude longer'') and Section II C (''revised decoherence time for the microtubule bundle of 10^-2 − 10^-1 s''), and for the last sentence MEDLINE points (1), (2) and (6) (''extending decoherence times by three orders of magnitude'' on the stated condition). No discrepancy in any number, name or date, and the quote matches character for character. Recomputed Eq. (4): the dipole and distance changes give about 10^2, the dielectric constant 10 and the separation the rest. Body corrections reported and made after the check: the paper derives a modified formula and does not only change inputs. No erratum, retraction or comment linked in MEDLINE. Printed full text not opened (link.aps.org refused).'
---

**What kind of work this is.** A theoretical reply to [r-tegmark-brain-decoherence](r-tegmark-brain-decoherence.md). It contains no measurement. The [arXiv preprint](https://arxiv.org/abs/quant-ph/0005025) of May 2000 was read in full text. The paper appeared in Physical Review E in 2002. Of that version only the abstract was read. It differs from the preprint's: it has eight points and not five, and where the preprint gives a time of 10^-2 to 10^-1 s for microtubule bundles in actin gel, the printed abstract says the gel would extend decoherence times "by three orders of magnitude" on the condition that "the dependence on the distance between environmental ion and superposed state is accurately reflected in Tegmark's calculation". Whether the body of the printed paper still gives the figure was not checked.

**Who wrote it.** Hameroff is one of the two authors of the Orch OR model that the paper defends, as the paper's own introduction says ("Penrose and Hameroff have put forth a specific model"). This is a reason to want an independent recalculation and not a reason to dismiss it.

**How the longer times arise.** The paper keeps the assumptions of Tegmark's derivation, replaces the Coulomb potential by a dipole potential, which gives a modified formula (Eq. 4), and changes the inputs. It takes the separation of the superposed states at the scale of atomic nuclei, "on the order of femtometers, some seven orders of magnitude smaller than Tegmark's estimate" of the width of a microtubule (Section II A). It replaces the charge of a kink by the electric dipole moment of tubulin and takes into account a dielectric constant that it sets at about 10 and calls a conservative estimate (Section II B). Two fact-checkers of session 20270102-6d16bd recomputed Eq. (4) independently and both found that the small separation is the largest single factor. The paper does not state the value it used. These recomputations are not in the ledger as calculations. The further factor comes from assuming that water is ordered over the radius of a microtubule bundle encased in actin gel (Section II C). None of these assumptions is tested in the paper.

**Other points it makes.** The abstract also says that Tegmark's formula predicts shorter decoherence times at lower temperature, which it calls a contradiction of the observed behaviour of quantum states, and that metabolic energy could counter decoherence "in the same way that lasers avoid decoherence at room temperature". Section II agrees with Tegmark that superpositions of whole neurons firing are unlikely.

**Published criticism.** Rosa and Faber disagree with parts of this reply and, in particular, with its objection about temperature ([r-rosa-faber-decoherence](r-rosa-faber-decoherence.md)). Two papers by one Australian group argue that the Orch OR proposal is not feasible on other grounds ([r-mckemmish-orch-or-feasibility](r-mckemmish-orch-or-feasibility.md), [r-reimers-frohlich-condensation](r-reimers-frohlich-condensation.md)). Replies by the authors of this paper to those criticisms were not searched.

**What is still open.** The two calculations differ by eight or nine orders of magnitude, by this paper's own count. Most of the gap comes from modelling different things, and a factor of ten from a dielectric constant that the paper says the original calculation neglected. No measurement of coherence times in microtubules inside living neurons is recorded in this ledger. A later study in the same ledger quotes this paper's figure as having "corrected" Tegmark ([r-khan-epothilone-rats](r-khan-epothilone-rats.md), Discussion). That is the view of those authors.
