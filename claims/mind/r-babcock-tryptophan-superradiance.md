---
id: r-babcock-tryptophan-superradiance
kind: record
question: q-mind-physicalism
statement: Babcock and colleagues report steady-state fluorescence measurements in aqueous buffer in which the quantum yield from tryptophan at 280 nm excitation was 12.4 ± 1.1% for free tryptophan, 10.6 ± 0.6% for tubulin dimers and 17.6 ± 2.1% for microtubules, the last an average of an upper and a lower limit after correction for scattering. They call the increase from tubulin to microtubules consistent with what one would expect in the presence of superradiance, which their model predicts, and say the measurements could only be performed on tubulin and microtubules, not on the larger assemblies.
evidence:
  - source: babcock2024
    locator: "Published article, full-text XML of PMC11075083 from the Europe PMC service. Table 1 and its footnote for the three quantum yields at 280 nm, the average of limits and the wording on superradiance. Results, Simulations and QY Measurements, paragraph beginning 'In order to verify the above theoretical predictions', for the restriction to tubulin and microtubules. Abstract for the model's prediction."
    quote: "The QY measurements could only be performed on tubulin and MTs because of issues with scattered light and sample purity for the larger assemblies"
created: {session: 20270102-6d16bd, by: founder, date: 2027-01-02}
checks:
  - type: source-verified
    result: pass
    of: s6ae400976
    session: 20270102-6d16bd
    by: founder
    date: '2027-01-02'
    fresh_context: true
    note: 'Fresh-context fact-checker opened the published article as full-text XML of PMC11075083 (Europe PMC) and the MEDLINE record (PMID 38641327). Matched Table 1 at 280 nm (MT 17.6* ± 2.1, TuD 10.6 ± 0.6, Trp 12.4 ± 1.1), its footnote (''consistent with what one would expect in the presence of superradiance'', ''an average of upper and lower limit values for MTs, which have been corrected for the scattering background'') and the Results paragraph with the quote, which is exact. Recomputed (19.5 + 15.7)/2 = 17.6. One wording point: the statement follows the footnote, while Materials and Methods says the lower limit is ''determined from the raw data without correction'', so the source is inconsistent with itself on whether both limits are corrected. Body errors reported and corrected after the check: the main text does give the number of repeats (five freshly prepared solutions per sample) and the paper itself claims that its predictions are confirmed by larger yields with increasing network size. No erratum or retraction linked. Supporting information not opened.'
---

**What kind of work this is.** Mostly a theoretical and numerical study of how networks of tryptophan, an amino acid that absorbs ultraviolet light, could emit collectively. Superradiance means that many emitters radiate together faster than each would alone. The experimental part is one set of fluorescence measurements. The [open article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11075083/) was read. Its supporting information was not.

**The samples.** Tubulin and preformed, taxol-stabilized microtubules extracted from porcine brain and bought from a supplier, in buffer (Materials). The article notes that the supplied powders also contain sucrose and Ficoll, so that solutions of exact concentration could not be prepared. They are not in cells and not in neurons. The temperature of the measurement is not stated in the passages read. The model uses a bath at 298 K.

**How strong the measured effect is.** The text puts the increase from tubulin to microtubules at "up to almost 70%" and calls it statistically significant. The microtubule value depends on a correction for scattered light, which is why the paper gives an upper limit of 19.5 ± 2.8% and a lower limit of 15.7 ± 1.3%. The footnote of Table 1 says both limits are corrected for scattering. Materials and Methods says the lower limit comes "from the raw data without correction". The statement follows the footnote. The values in the table are also not raw yields: the measured 6.8 ± 0.4% for tubulin and 12.0 and 10.3 percent for microtubules were rescaled by the share of absorption due to tryptophan, which the paper puts at 49% at 280 nm. Each value averages five freshly prepared solutions. At 295 nm, where only tryptophan absorbs, Table 1 gives 11.4, 10.9 and 14.7 percent. The agreement with the model is called "qualitative" in the footnote of Table 1.

**Prediction and measurement.** That superradiance grows with the size of the network, up to centrioles and bundles in axons, is a result of the model. Only the step from tubulin to single microtubules was measured. The paper itself words this more broadly, writing that its predictions "are confirmed by our experimental observations of larger quantum yields (QYs) with an increasing Trp network size". A reader should know that the observations span two sizes. The legacy report's summary, that the effect strengthens as the network grows, follows the paper's wording and not its data.

**The authors' own caution.** The Conclusions say "caution must be exerted" because quantum yields need to be complemented by lifetime measurements to establish the radiative rate, which was not done in this study.

**What the paper does not say.** It does not mention consciousness or anaesthesia in the text read here. Its Discussion raises, as a "tantalizing possibility", that axons might act as waveguides between superradiant emitters in the brain. That is a speculation and is labelled as one.

**Design, briefly.** Not preregistered as far as the article says. Blinding is not applicable in the usual sense and is not mentioned. Funded by The Guy Foundation Family Trust, with computing resources from a national laboratory acknowledged and no competing financial interest declared. No replication by another group is recorded here. One citing study read in this session describes it as verification of quantum coherence in microtubules at room temperature ([r-khan-epothilone-rats](r-khan-epothilone-rats.md), Discussion), which is their reading.
