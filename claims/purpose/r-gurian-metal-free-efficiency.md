---
id: r-gurian-metal-free-efficiency
kind: record
question: q-purpose-optimal-blackholes-nonuclei
statement: 'Gurian and colleagues (2026) build an analytical model of star formation in gas with no heavy elements and report that, depending on the halo''s properties and the strength of the dissociating radiation field, their halo-scale star formation efficiency varies by more than two orders of magnitude, from about 0.001 to about 0.5. They define it as the mass in stars divided by the product of the halo''s mass and what they call the cosmic baryon fraction. They report that at the scale of star-forming clouds the efficiency, the mass in stars divided by the cloud''s mass, is about 0.2 or more.'
evidence:
- source: gurian2026
  locator: Abstract; Section 1, first sentence, for the gas being metal-free; Section 3, equations 3.1 and 3.2, p. 14, for the definitions; arXiv version 1
  quote: varies by more than two orders of magnitude
created:
  session: 20261223-116603
  by: founder
  date: '2026-12-23'
checks:
  - type: source-verified
    result: fail
    of: s1edcb498d
    session: 20261223-116603
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: 'Fresh-context subagent opened arXiv 2604.26006 v1 (listing and PDF). The four figures and the quote match the abstract. The statement fails on what the halo-scale number measures: it calls it the share of a halo''s ordinary matter that becomes stars, while the paper says its definition assumes the cosmic baryon fraction, prints a value of 1.5 for one halo in Table 5, and its tabulated values correspond to dividing by about 0.044 times the halo mass where Section 2.2 uses 0.15. The statement also turned an approximate bound into an exact one and used one word for two quantities with different denominators.'
  - type: source-verified
    result: pass
    of: sa01d914af
    session: 20261223-116603
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: Fresh-context subagent opened the arXiv listing of 2604.26006 (version 1 only) and the PDF. The abstract carries both ranges and the quote verbatim, Section 1 opens with the gas being metal-free, and equations 3.1 and 3.2 on p. 14 give the two definitions. Cite and url match the listing. No discrepancy in the statement or the extended locator. Body corrections were reported separately. No journal version exists to open.
---
A preprint. The abstract, the definitions in Section 3 and the tables of worked cases were read. The model is analytical. The cosmological sample of simulated clouds it is compared with has no dissociating radiation. Its authors write that no simulations exist which probe a comparable volume with enough resolution or with such radiation, and for that case they compare only the trend of their model with one simulated halo. At the scale of the disk they also compare with simulated clouds cooled by atomic hydrogen. Whether those other simulations include a dissociating field the paper does not say.

A first fresh-context check failed an earlier wording of this record, which called the halo-scale efficiency the share of a halo's ordinary matter that becomes stars. It is not that. The paper prints a value above one for one halo, and its tabulated values equal the stellar mass divided by about 0.044 times the halo mass, where the same paper prints the baryon fraction times the halo mass as about 1.5 million solar masses for its halo of 10 million, which implies a factor of 0.15. The factor itself is not printed. r-gurian-worked-examples holds the table. Which divisor the authors intend was not established.

Read as a share of a halo's ordinary matter at 0.15 times the halo mass, the range in the abstract becomes about 0.0003 to about 0.15. That conversion is this project's and is in c-black-hole-breakeven. It assumes the abstract's range was computed with the same divisor as the table, which the paper does not say. The 0.15 is implied once in the paper, by that one approximate product for one halo. The only 0.15 printed in the paper is a spin parameter in a table.

The paper is not consistent with itself on two of these numbers. The abstract gives the top of the halo-scale range as about 0.5 and the table prints 1.5 for one halo, whose radiation intensity is not one of the four the paper's maps use. For the cloud scale the abstract says about 0.2 or more and the text says roughly 0.3 to 1. The record reports the abstract. The text of Section 3 calls the variation across the full range of parameters close to three orders of magnitude, which fits the abstract's range, a factor of 500.

Why it is in the ledger: c-black-hole-breakeven gives the share of its matter that a world without nuclear bound states must form into objects to match our universe's count of black holes, about 2 percent on the main routes and about 7 on an upper bound. This model's range for single episodes in small early halos runs from far below those thresholds to above them. One model in one preprint does not decide the test in q-purpose-optimal-blackholes-nonuclei.

What it does not cover: halos the size of galaxies, repeated episodes over billions of years and a world in which the first stars cannot make heavy elements. The paper says the highest efficiency occurs in the low mass halos cooled by molecular hydrogen and in the halos cooled by atomic hydrogen, and the lowest in the most massive halos of either molecular kind. For the halos cooled by atomic hydrogen it says its dark matter profile is likely not appropriate.
