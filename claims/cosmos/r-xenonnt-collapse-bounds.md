---
id: r-xenonnt-collapse-bounds
kind: record
question: q-cosmos-quantum
statement: In 1.16 tonne-years of electronic recoil data between 1 and 140 keV from the first science run of XENONnT, the XENON Collaboration found local discovery significances of 0.3 σ for radiation predicted by the Markovian continuous spontaneous localization model and 0.2 σ for the Diósi-Penrose model, and set a lower limit on the Diósi-Penrose length R0 of 4.9 × 10^-10 m at 90 percent confidence (4.5 × 10^-10 m at 95 percent), about five times the previous best limit, and a limit on the first model that excludes parameter values in the range originally proposed by Ghirardi, Rimini and Weber.
evidence:
  - source: xenonnt2025
    locator: arXiv:2506.05507v2 (24 March 2026, 7 pages, journal reference Phys. Rev. Lett. 136, 120201). Abstract for the energy range and the two improvements. Page 3, paragraph on the data, for the exposure of 1.16 t×y collected from 6 July to 10 November 2021. Page 4 for the significance of 0.3 σ, the limit on λ/rC² and the exclusion of the values proposed by Ghirardi, Rimini and Weber. Page 5 for the significance of 0.2 σ, the limits on R0 and the factor of about five.
    quote: "With a local DP discovery significance of 0.2 σ, a lower limit of R0 > 4.9 × 10−10 m [4.5 × 10−10 m] at 90 % C.L. [95 % C.L.] is set. This constitutes an improvement by approximately a factor of five compared to the previous world-leading limit by the Majorana Demonstrator [13]."
created: {session: 20270102-6d16bd, by: founder, date: 2027-01-02}
checks:
  - type: source-verified
    result: pass
    of: s2b86952ce
    session: 20270102-6d16bd
    by: founder
    date: '2027-01-02'
    fresh_context: true
    note: 'Fresh-context fact-checker opened arXiv:2506.05507v2 and the MEDLINE record (PMID 41964993), whose abstract matches. Matched the abstract (1–140 keV, ''two orders of magnitude and a factor of five''), page 3 (''exposure of 1.16 t×y''), page 4 (''local discovery significance of 0.3 σ'', the limit on λ/rC² and the exclusion of the range ''originally proposed by GRW'') and page 5, of which the quote is an exact copy. Small points that do not change the verdict: the file has 8 PDF pages, seven numbered plus one of supplemental material; the author list is the XENON Collaboration followed by three separately listed authors; the printed title differs from the arXiv title. Finding: the ''factor of five'' is the paper''s wording and cannot be reproduced by dividing the printed limits (4.9 against the erratum-corrected Majorana value of 2.54, both in units of 10^-10 m), because the two use different conventions. Body corrections reported and made after the check. No erratum found in MEDLINE. APS page not opened (host refused).'
---

**What was tested.** The same prediction as in [r-donadi-diosi-penrose-bound](r-donadi-diosi-penrose-bound.md): models in which the wave function collapses by itself make charged particles radiate. Here the search is at X-ray energies in a liquid xenon detector built to look for dark matter. The [arXiv copy](https://arxiv.org/abs/2506.05507), version 2, was read. The journal page was not opened. The arXiv file is seven numbered pages and one page of supplemental material on the signal models, which was read.

**Design.** The data come from a detector built to search for dark matter, and the paper says the analysis follows that of an earlier search in the same electronic recoil data. The fit is an unbinned likelihood fit of signal plus background. The paper says the signal model accounts for the first time for cancellation between electron and proton charges at these energies. The caption of Figure 1 attributes a discontinuity in the model around 10 keV to the blinding of the dark matter search region. The limit on the first model is given as λ/rC² below 3.0 × 10^-3 s^-1 m^-2 at 90 percent confidence, a factor of about 135 below the previous best.

**Authors.** The XENON Collaboration followed by three separately listed authors, Curceanu, Manti and Piscicchia. Two of them are authors of the Gran Sasso germanium paper. The previous best limit it compares with is from a different collaboration, the Majorana Demonstrator, which was not opened.

**What the paper does not say.** The text read here does not mention consciousness, microtubules or Orch OR. It also notes that its Diósi-Penrose convention follows Diósi and differs from Penrose's by a factor of 8π (supplemental material, first paragraph). Upper bounds on R0 that the paper quotes from theory depend on the size of the object considered, so the paper does not claim that the model is excluded for every R0.

**The factor of five.** It is the paper's own figure and cannot be reproduced by dividing the limits as the two collaborations printed them, because they use conventions that differ by the cube root of 8π. The 2026 paper by Curceanu and colleagues gives the earlier limit in the convention used here, which restores a factor of about five ([r-curceanu-gran-sasso-scope](r-curceanu-gran-sasso-scope.md)). The fact-checker of session 20270102-6d16bd found this.

**Later work.** The fact-checker found no erratum. The title printed in the journal differs from the arXiv title, by the MEDLINE record (PMID 41964993), which the author of this record did not open.
