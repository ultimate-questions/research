---
id: r-gurian-worked-examples
kind: record
question: q-purpose-optimal-blackholes-nonuclei
statement: Gurian and colleagues (2026) tabulate six worked cases of their model. Total stellar masses are 59, 480, 370, 1200, 490 and 6.5 x 10^5 solar masses and halo-scale efficiencies 0.013, 0.022, 0.017, 0.055, 0.0022 and 1.5, for halos of 10^5 solar masses (first case), 5 x 10^5 (next three), 5 x 10^6 and 10^7. They give the baryon fraction times the halo mass for the last halo as about 1.5 x 10^6. They write that its efficiency above one arises because that halo is gas dominated under the dark matter profile adopted, while the definition assumes the cosmic baryon fraction.
evidence:
- source: gurian2026
  locator: Section 2.1 and Figure 2, p. 4; Section 2.2, p. 7; Table 4, p. 12; Section 3 and Table 5, pp. 14-16; arXiv version 1
  quote: this halo is in fact gas dominated due to the specific dark matter density profile we have adopted
created:
  session: 20261223-116603
  by: founder
  date: '2026-12-23'
checks:
  - type: source-verified
    result: pass
    of: s26e61f343
    session: 20261223-116603
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: Fresh-context subagent downloaded arXiv 2604.26006 v1 and matched Tables 4 and 5 (also on the rendered page), the halo masses in Section 2.1, the two variants and the baryon product in Section 2.2 and the quote in Section 3. No number in the statement differs and the locator is right. It reported one error in the body, which named the deuterium-cooled case as the lowest when the lowest efficiency is the molecular hydrogen case under weak radiation. The body was corrected afterwards. Listing shows version 1 only and no journal reference. One web search found no critique.
---

The numbers behind r-gurian-metal-free-efficiency, recorded after a fresh-context check found that the efficiency in that record cannot be read as a share of a halo's ordinary matter.

What this project computes from the table, in c-black-hole-breakeven. The tabulated efficiencies equal the stellar mass divided by about 0.044 times the halo mass. The same paper gives the baryon mass of its largest halo as 0.15 times the halo mass. Read as a share of 0.15 times the halo mass, the six cases form between 0.07 and 1.6 percent of the halo's ordinary matter into stars in the five cases cooled by molecules, and 43 percent in the case cooled by atomic hydrogen. Which divisor the authors intend was not established. The paper is a preprint.

Limits. Each figure is for one halo and one episode of star formation. The paper says its dark matter profile is likely not appropriate for the atomic cooling case, which is the one that gives 43 percent. The case with the lowest stellar mass, 59 solar masses and 0.4 percent on this reading, is cooled by a molecule that contains deuterium, which a world without nuclear bound states does not have. The case with the lowest share, 0.07 percent, is cooled by molecular hydrogen under weak radiation, which such a world does have. So the low end of the range does not depend on deuterium.
