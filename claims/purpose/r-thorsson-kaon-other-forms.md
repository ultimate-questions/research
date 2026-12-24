---
id: r-thorsson-kaon-other-forms
kind: record
question: q-purpose-optimal-blackholes
statement: Thorsson, Prakash and Lattimer (1994) tabulate maximum neutron star masses with a kaon condensate at their weakest coupling for two further forms of the potential part of the symmetry energy. For F(u) = 2u^2/(1+u) they are 1.418 and 1.741 solar masses at compression moduli of 180 and 240 MeV. For F(u) = sqrt(u) they are 1.448 and 1.782. Over all three forms the central densities of these stars are 12.8 to 14.1 times nuclear density at 180 MeV and 5.2 to 6.7 at 240 MeV. At 120 MeV the table lists 1.152, 0.877 and 0.931 for the three forms.
evidence:
- source: thorsson1994
  locator: Table 7; Section 2.2 (the three forms of F(u)); Table 6 (central densities without a condensate); Table 8 (central densities at the stronger coupling); TeX source of arXiv version 1
  quote: Kaon condensed star properties for $a_3m_s = -134$ MeV.
created:
  session: 20261223-116603
  by: founder
  date: '2026-12-23'
checks:
  - type: source-verified
    result: pass
    of: s0855e1f13
    session: 20261223-116603
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: 'Fresh-context subagent opened the listing and the TeX source of arXiv nucl-th/9305006. Every mass and central density matches Table 7, with the ranges rounded from 12.813 to 14.063 and from 5.213 to 6.719. The caption matches with its markup, the three forms are in Section 2.2, and Tables 6 and 8 give the four further central densities in the body. Judgment call: ''weakest coupling'' stands for the paper''s ''smallest possible magnitude of a3ms permitted in our model (-134 MeV)''. The erratum was not opened.'
---

The rest of the table that r-thorsson-kaon-benchmark-masses takes its two weakest-coupling values from. c-kaon-strange-quark-mass-limit first used only the form F(u) = u. An in-session critic pointed out that this left out four published cases at the two stiffer forces and that the choice decided the tally of signs. This record brings them in.

The central densities matter for the comparison. Each entry of the table is one star, the heaviest. Where the pressure is held constant over a range of densities there are two families of stars, and the table does not say which one an entry belongs to. "Two families" is this project's term. The paper speaks of the flat portion of the curve of mass against central density. Its central density does: the six values, in the order form u, 2u^2/(1+u), sqrt(u) and 180 before 240 MeV, are 14.063, 5.882, 13.906, 5.213, 12.813 and 6.719 times nuclear density. Reading a value above 9 as a star with a large condensed core and a lower one as a star near the onset of the condensate is this project's reading and not a statement of the paper. For comparison, the same paper's stars without a condensate have central densities of 8.855 and 7.283 for F(u) = u at 180 and 240 MeV (Table 6), and its two stars at the stronger coupling have 16.25 and 13.13 (Table 8).

The three values at 120 MeV are in the statement because the calculation does not reproduce two of them. A scratch run gave about 1.16 for each of the two further forms against the published 0.877 and 0.931, while the form F(u) = u came out at 1.164 against 1.152. The published stars for the two further forms have central densities near 9.5, far lower than the 19.5 of the form F(u) = u, so they may be stars of the other family. That is a guess and was not tested. The 120 MeV force is not used in the ledger calculation.

The quote is the caption of Table 7 as it stands in the TeX source, with its markup.
