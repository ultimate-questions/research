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
checks: []             # never typed by hand: use 'uq.py check --write'
---

**What was tested.** The same prediction as in [r-donadi-diosi-penrose-bound](r-donadi-diosi-penrose-bound.md): models in which the wave function collapses by itself make charged particles radiate. Here the search is at X-ray energies in a liquid xenon detector built to look for dark matter. The [arXiv copy](https://arxiv.org/abs/2506.05507), version 2, was read. The journal page was not opened. The arXiv file ends with one page of supplemental material, which was read, and cites further supplemental material that was not.

**Design.** The data were taken for a dark matter search and analysed here for a second purpose. The fit is an unbinned likelihood fit of signal plus background. The paper says the signal model accounts for the first time for cancellation between electron and proton charges at these energies, which makes the predicted rate model-dependent. It reports that a region around 10 keV had been blinded for the dark matter search. The limit on the first model is given as λ/rC² below 3.0 × 10^-3 s^-1 m^-2 at 90 percent confidence, a factor of about 135 below the previous best.

**Authors.** A large collaboration. The author list read here includes two of the authors of the Gran Sasso germanium paper (Curceanu and Piscicchia). The previous best limit it compares with is from a different collaboration, the Majorana Demonstrator, which was not opened.

**What the paper does not say.** The text read here does not mention consciousness, microtubules or Orch OR. It also notes that its Diósi-Penrose convention follows Diósi and differs from Penrose's by a factor of 8π (supplemental material, first paragraph). Upper bounds on R0 that the paper quotes from theory depend on the size of the object considered, so the paper does not claim that the model is excluded for every R0.

**Later work.** Not searched.
