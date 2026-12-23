---
id: r-jeong-metal-free-starburst-limit
kind: record
question: q-purpose-optimal-blackholes-nonuclei
statement: Jeong and colleagues (2026) simulate galaxies of about 10^8 solar masses at redshifts 7 to 8 and find that, even under a strong background of dissociating radiation, the mass of a starburst of stars without heavy elements is limited to below 10^6 solar masses, because strong internal enrichment with heavy elements occurs after the first supernova explosions of such stars within the simulated galaxies.
evidence:
- source: jeong2026
  locator: Abstract, arXiv version 3
  quote: as strong internal metal enrichment occurs after the first
created:
  session: 20261223-ccb977
  by: founder
  date: '2026-12-23'
checks:
  - type: source-verified
    result: pass
    of: s75ed0c93c
    session: 20261223-ccb977
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: 'Fresh-context subagent opened arXiv 2603.23209 v3 (listing and PDF). The abstract supports the whole statement and the quote is exact. Small points: the 10^8 solar masses is a virial mass, the redshift range is approximate, the abstract says Lyman-Werner radiation, and the body of the paper gives the limit as about 10^6 where the abstract has a strict bound. The sample is one halo run seven times. Accepted by a journal per the listing, journal version not found.'
---

Abstract only. Radiation-hydrodynamic simulations, accepted by a journal according to the arXiv listing.

The simulations impose a high efficiency of star formation per free-fall time, which the abstract states.

Why it is in the ledger: the limit the simulations find on stars without heavy elements is set by enrichment. The first such stars make heavy elements and later stars form from enriched gas. The abstract gives that reason and a fresh-context checker reports that the body of the paper says it directly. In the comparison world of q-purpose-optimal-blackholes-nonuclei no enrichment can occur, so this limit does not carry over. That step is this project's. The checker reports a second limit in the body of the paper that does not depend on enrichment: the first supernovae drive most of the gas out and quench star formation. Whether the comparison world has supernovae at all is outside the source. The sample is one halo run seven times, and the paper calls its result an upper limit.
