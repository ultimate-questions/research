---
id: r-donadi-diosi-penrose-bound
kind: record
question: q-cosmos-quantum
statement: In about 62 days of data from a germanium detector at the Gran Sasso underground laboratory, Donadi and colleagues measured 576 photon counts between 1000 and 3800 keV against 506 simulated background counts and set a lower bound of 0.54 × 10^-10 m, with probability 0.95, on the cut-off R0 of the Diósi-Penrose model of gravity-related wave function collapse, which they describe as one order of magnitude larger than the 0.05 × 10^-10 m that Penrose's argument gives for the crystal, and they conclude that this parameter-free version of the model is excluded.
evidence:
  - source: donadi2021
    locator: arXiv:2111.13490v1 (26 November 2021, 66 pages with the supplementary information, journal reference Nature Physics 17, 74). Abstract for the conclusion. Main text, paragraph beginning "The measured emission spectrum", for the 62 days. The two following paragraphs for the energy range and the counts zb = 506 and zc = 576. Eq. (6) and the sentence after it for the bound and its probability. Caption of Figure 5 and the paragraph after it for the comparison with 0.05 × 10^-10 m.
    quote: "Our experiment sets a lower bound on R0 at 0.54 × 10−10 m (green bar and arrow), which is one order of magnitude larger than what predicted following Penrose’s argument. Therefore, this parameter-free version of the DP model is excluded."
created: {session: 20270102-6d16bd, by: founder, date: 2027-01-02}
checks:
  - type: source-verified
    result: pass
    of: sc83eb04d9
    session: 20270102-6d16bd
    by: founder
    date: '2027-01-02'
    fresh_context: true
    note: 'Fresh-context fact-checker opened arXiv:2111.13490v1 (66 pages, the only version) and its abstract page. Matched the abstract''s conclusion, ''about 62 days (August 2014 and August 2015)'', ''zb = 506 events ... zc = 576 events'' in the range (1000 ÷ 3800) keV, ''R0 > 0.54 × 10−10 m (6) with probability 0.95'' and the caption of Figure 5, of which the quote is an exact copy. Recomputed 0.54/0.05 = 10.8 and the crystal value 0.0503 Å from B = 0.20 Å². Small points that do not change the verdict: the named paragraph says ''events'' where the statement says ''photon counts'' (that phrase is in the supplementary information, section 1); the range and both counts are in the second paragraph after ''The measured emission spectrum''; ''with probability 0.95'' continues the sentence of Eq. (6). Body corrections reported and made after the check. No retraction or correction found by search. Later work found: the Majorana limit (arXiv:2202.01343), Derakhshani et al. 2022 and Curceanu et al. 2026 (arXiv:2610.35608). Nature Physics page not opened (host refused).'
---

**What was tested.** In the Diósi-Penrose model a superposition collapses at a rate set by gravity and by a length R0. The collapse makes charged particles jitter, so matter should emit a faint radiation whose rate grows as R0 shrinks. The experiment looked for that radiation from a germanium crystal and "the surrounding materials in the experimental apparatus". The statement's "photon counts" are called "events" in the main text and "photon counts" in the supplementary information. No superposition had to be prepared. The [arXiv copy](https://arxiv.org/abs/2111.13490) was read. The Nature Physics page was not opened.

**Design.** One dedicated low-background measurement, taken in August 2014 and August 2015. The background was computed with a Monte Carlo model of the apparatus and the bound comes from a Bayesian analysis described in the supplementary information. The paper says simulation and measurement agree to 88 percent in the chosen energy range and deviate more at low energy. One of the six authors, Diósi, is the author after whom the abstract says the model is named. Preregistration is not mentioned and was not looked for. The fact-checker reports that the acknowledgments name INFN, the Fetzer Franklin Fund, the John Templeton Foundation, FQXi and European programmes as funders. The author of this record did not read that section.

**What the authors say it leaves open.** The last paragraph of the main text says alternatives are possible: R0 can be left as a free parameter, at the price of being unjustified, or the collapse can be modelled differently with extra terms. They write that the idea of gravity-related collapse "will probably require a radically new approach".

**What the paper does not say.** The text read here does not contain the words consciousness, microtubule or Orch OR. The step from this result to a theory of consciousness is made in a later paper by four of the same authors ([r-derakhshani-orch-or-radiation](../mind/r-derakhshani-orch-or-radiation.md)). Whether the proponents of such a theory accept that the excluded version is the one their theory needs has not been recorded here.

**Later work.** A tighter limit on the same parameter is in [r-xenonnt-collapse-bounds](r-xenonnt-collapse-bounds.md). Between the two came a limit from the Majorana Demonstrator (arXiv:2202.01343, with an erratum), which the fact-checker opened and the author of this record did not. In 2026 three of this paper's authors wrote that what was excluded is one precise version of the model and not the model as such ([r-curceanu-gran-sasso-scope](r-curceanu-gran-sasso-scope.md)).
