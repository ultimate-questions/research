---
id: r-thorsson-kaon-benchmark-masses
kind: record
question: q-purpose-optimal-blackholes
statement: Thorsson, Prakash and Lattimer (1994) tabulate, with the potential part of the symmetry energy linear in density (F(u) = u), maximum neutron star masses of 1.723 and 1.937 solar masses without a kaon condensate at compression moduli of 180 and 240 MeV, 1.428 and 1.752 with a condensate at their weakest coupling and 1.441 and 1.576 at a stronger one. For the stronger one at 240 MeV they hold the pressure constant between 2.26 and 5.47 times nuclear density. They call solutions where it starts below nuclear density unrealistic and say their low-density choices have almost no bearing on results.
evidence:
- source: thorsson1994
  locator: Section 2.2 (the definition of F(u)); Section 3.1 (the equation of state, the low-density choices and the Maxwell construction); Section 3.2; Table 2 (force parameters); Tables 6, 7 and 8; TeX source of arXiv version 1
  quote: These choices have almost no bearing on our results.
created:
  session: 20261223-116603
  by: founder
  date: '2026-12-23'
checks:
  - type: source-verified
    result: pass
    of: sbb2ae507b
    session: 20261223-116603
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: 'Fresh-context subagent downloaded the TeX source of arXiv nucl-th/9305006 (version 1 only; the PDF returns 404). Section 2.2 defines F(u) as the potential contribution to the symmetry energy with the three forms. Tables 6, 7 and 8 carry the six masses and Section 3.2 says Table 8 is for F(u) = u. Section 3.1 carries 2.26 and 5.47, the rule on solutions that start below nuclear density and the quote verbatim. Judgment calls: ''coupling'' is the record''s word for the paper''s a3ms, ''low-density choices'' reads the paper''s ''These choices'', and 1994 is the journal year of a 1993 preprint. The erratum and the journal page could not be opened.'
---

The numbers c-kaon-strange-quark-mass-limit is benchmarked against. r-thorsson-kaon-condensate-masses gives the range of the same tables. This record gives the six individual values for the one form the calculation uses, F(u) = u. The paper calls F(u) the potential contribution to the symmetry energy. Its full symmetry energy keeps a kinetic term as well. By this project's arithmetic on the paper's formula that term is still about a quarter to a third of the whole at the central densities tabulated, so "linear in density" describes the potential part only. The values are given with the radii and central densities beside them in the tables: 9.922 km and 8.855 times nuclear density, 10.565 and 7.283, 7.975 and 14.063, 11.622 and 5.882, 6.62 and 16.25, 7.55 and 13.13, in the order of the statement.

The construction. Where the pressure would fall with rising density the paper follows Migdal and holds it constant between two densities. It notes that this construction is normally applied to transitions that are first order, whereas the transition here is of second order. A 1998 preprint by Glendenning and Schaffner-Bielich, arXiv astro-ph/9810290, says in its abstract: "We demonstrate explicitly why the Maxwell construction fails to assure equilibrium in multicomponent substances." It names this paper among earlier work that used the construction. r-glendenning-first-order-kaon holds what was read of it.

The low-density choices. Below 0.08 per cubic femtometre the paper uses two published equations of state, one down to 0.001 and one below that. It does not use the word crust. The calculation replaces them with a simple power law. Its masses come out higher than the tabulated ones by 0.012 to 0.016 solar masses. An earlier version of this note conjectured that the power law was the reason. The paper's own sentence, quoted above, says these choices hardly matter, and a critic inside the session changed the exponent of the power law and saw the masses move by 0.0003 or less. So the power law is not the cause and the offset is unexplained.

The force parameters of Table 2 for compression moduli of 180 and 240 MeV are the ones the calculation uses. The table also has a set for 120 MeV, which is left out of the ledger calculation. A scratch run reproduced its values for the form F(u) = u to within the same offset and did not reproduce the two for the other forms (r-thorsson-kaon-other-forms). For it the paper tabulates 1.458 solar masses without a condensate and 1.152 with the weakest one. The second is below the 1.44 that the paper says any model must exceed, as is one of the six values in the statement, 1.428, and the paper concludes that with a condensate the compression modulus must be greater than about 180 MeV.

The erratum listed on arXiv was not opened.
