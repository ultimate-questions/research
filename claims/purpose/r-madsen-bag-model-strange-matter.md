---
id: r-madsen-bag-model-strange-matter
kind: record
question: q-purpose-optimal-blackholes
statement: "Madsen's review (1999) treats quark matter in the bag model: free quarks and electrons in weak equilibrium under a bag constant B. For B^(1/4) = 145 MeV it gives an energy per baryon of 934 MeV for two flavours, 829 for three massless flavours and, for equal chemical potentials without Coulomb energy, bulk terms of 835, 874, 896, 911, 917 and 917 MeV at a strange quark mass of 50, 150, 200, 250, 300 and 350 MeV. For a massless strange quark it gives upper limits on B^(1/4): 162.8 MeV for strange matter to be absolutely stable relative to iron, 164.4 MeV for metastable relative to neutrons."
evidence:
  - source: madsen1999
    locator: "Sections 2.2 and 2.3, pp. 5 to 7, equations 1, 2 and 6; Section 3.2.2, pp. 15 to 17, equations 48 to 57; Section 3.3, p. 17; pages of the arXiv PDF"
    quote: Bulk strange quark matter is absolutely stable relative to a gas of iron for
created: {session: 20261223-116603, by: founder, date: 2026-12-23}
checks:
  - type: source-verified
    result: fail
    of: se8e110975
    session: 20261223-116603
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: Fresh-context subagent opened arXiv astro-ph/9809032 v1 (listing and 45-page PDF). Every number, the locator and the quote are as printed. Fails on one clause of a statement rewritten after its first report, where the limits of 162.8 and 164.4 MeV had lost the qualifier that they hold for a massless strange quark and are upper limits (p. 6 and the opening of Section 2.3).
  - type: source-verified
    result: pass
    of: s02af7c731
    session: 20261223-116603
    by: founder
    date: '2026-12-24'
    fresh_context: true
    note: Fresh-context subagent opened arXiv astro-ph/9809032 v1 (listing and 45-page PDF) and read the repaired statement. Equations 1 and 2 on p. 5, the six bulk terms of equations 52 to 57 with their condition on p. 15, and the limits of 162.8 and 164.4 MeV on p. 6 with the massless condition and the words upper limits are as stated, and the quote is on p. 6. It also solved equation 48 itself and got the printed bulk terms. Journal page not opened.
---

Why it is here. [The fifth calculation on the strange quark mass](c-strange-quark-matter-mass-limit.md) uses the bag model of quark matter, in which the strange quark mass is a parameter of the model itself. This review writes the model out and prints numbers that a rebuilt version can be set beside.

The model. Section 2 treats quark matter as a gas of free quarks held by a constant energy density B, the bag constant. P. 7 gives the equilibrium under the weak interaction, "µd = µs = µu + µe" (equation 6), and the thermodynamic potentials of the quarks and electrons that follow, with charge neutrality. Up and down quarks are taken as massless. A footnote on p. 5 calls this "a very good approximation".

The printed numbers. P. 5, equations 1 and 2: with the fourth root of "B145" defined as B^(1/4) over 145 MeV, so that B145 is B over the fourth power of 145 MeV, the energy per baryon is "6.441" times B^(1/4), about 934 MeV times the fourth root of B145, for two flavours, and "5.714" times B^(1/4), about 829 MeV times the same root, for three massless flavours. Both are computed without electrons. The same page says electrons change the two-flavour factor only to 6.445. P. 6: bulk strange quark matter is "absolutely stable relative to a gas of iron for" B^(1/4) below 162.8 MeV and "metastable relative to a neutron gas for" B^(1/4) below 164.4 MeV, and "These numbers are upper limits". The section that follows opens by saying these estimates took the strange quark mass and the strong coupling as zero. The same page takes 145 MeV as "an experimental lower limit" on B^(1/4) when the strong coupling is set to zero, since below it two-flavour matter would be more stable than nuclei.

The numbers for a massive strange quark. Pp. 15 to 16, equations 51 to 57, give the energy per baryon of small lumps as a bulk term plus surface and curvature terms, for B^(1/4) = 145 MeV and seven strange quark masses. The bulk terms are 829, 835, 874, 896, 911, 917 and 917 MeV for 0, 50, 150, 200, 250, 300 and 350 MeV. P. 15 says how the bulk term is defined: "In bulk equilibrium the chemical potentials of the three quark flavors are equal", and the expansion is made "Neglecting Coulomb energy". That is a different condition from the neutral matter with electrons of p. 7. P. 17, still in Section 3.2.2: "Coulomb effects were not included above", and including them would "change the results by" a few MeV for a large strange quark mass. The example it then gives is larger than a few MeV: 934 MeV for neutral two-flavour matter against the 917 MeV of equation 57. That the seven numbers hold no electrons is this record's reading of those sentences. Solving the review's equation 48 for equal chemical potentials gives back the seven printed numbers, which supports the reading. The calculation's script does this, and the fact-checker of this record did it separately.

What this means for the calculation. The script computes both: the bulk term under the review's own condition, which is what it sets beside the seven printed numbers, and neutral matter in weak equilibrium, which is what it uses for stars.

P. 17, Section 3.3, also gives the window: three-flavour matter "could be absolutely stable relative to" iron for B^(1/4) between 144 and 163 MeV.

Not opened: the published volume. The pages above are those of the arXiv PDF.
