---
id: r-olejak-milky-way-black-holes
kind: record
question: q-purpose-optimal-blackholes
statement: Olejak and colleagues (2020) build a synthetic catalog of black holes in the Milky Way from a population synthesis code and a model of the Galaxy's star formation history and chemical evolution. They find that the Milky Way now contains about 1.2 x 10^8 single black holes with an average mass of about 14 solar masses and 9.3 x 10^6 black holes in binary systems with an average mass of 19. Their model takes a total stellar mass of 0.91 x 10^10 solar masses for the bulge and a total mass of 5.17 x 10^10 for the disk.
evidence:
- source: olejak2020
  locator: Abstract; Section 2.5.1, p. 4; Section 2.5.2, p. 5; arXiv version 3
created:
  session: 20261223-116603
  by: founder
  date: '2026-12-23'
checks:
  - type: source-verified
    result: pass
    of: se4c9a53db
    session: 20261223-116603
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: Fresh-context subagent opened arXiv 1908.08775 v3 (listing and PDF). The abstract gives the black hole counts and mean masses, Section 2.5.1 p. 4 the bulge mass and Section 2.5.2 p. 5 the disk mass. The statement omits the two quoted uncertainties. The checker noted that the counts include the halo while the two masses do not. Journal version not opened.
---

A model result. Nobody has counted the black holes of the Milky Way, and the paper offers its catalog as a prediction for surveys.

The two masses are inputs the paper takes from an earlier study, which was not opened. The black hole counts cover disk, bulge and halo. The paper puts the stellar mass of the halo at around 2 x 10^9 solar masses (Section 2.5.3, p. 5), about a thirtieth of bulge plus disk.

Used in c-black-hole-breakeven for the number of black holes per unit mass of stars in a galaxy like ours.
