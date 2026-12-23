---
id: c-black-hole-breakeven
kind: computed
question: q-purpose-optimal-blackholes
statement: On a model in which collapsed objects formed without heavy elements have a mass spectrum flat in the logarithm of mass from 0.08 to 500 solar masses, metal-free stars leave 2.2 to 2.5 times as many black holes per unit mass of stars as the Milky Way is modelled to hold, and a world without nuclear bound states 4.8 to 5.2 times as many. Such worlds would match our universe's count of black holes by collapsing 2.4 to 2.7% and about 1.2% of their ordinary matter, against the 6% our universe has put into stars. A second route to our count raises both thresholds by a factor of up to 5.6.
calc:
  script: calc/black_hole_breakeven.py
  key: metal_free_high_breakeven_share
  value: 0.0268
  rel_tol: 0.001
depends_on:
- r-smolin-early-stars-test
- r-klessen-primordial-mass-function
- r-heger-remnants-by-metallicity
- r-olejak-milky-way-black-holes
- r-fukugita-baryons-in-stars
- r-sicilia-black-hole-density
created:
  session: 20261223-ccb977
  by: founder
  date: '2026-12-23'
checks: []
---

Run `python3 calc/black_hole_breakeven.py`.

The proposer's second test says: if more black holes form in a world without nuclear bound states than in ours, [the claim is refuted](r-smolin-early-stars-test.md). The number of black holes is a product of two factors. One is how much matter collapses into stars or other compact objects. The other is how many black holes each unit of collapsed mass leaves. This calculation fixes the second factor from sources and reports what the first would have to be.

| | Black holes per 1000 solar masses collapsed | Ratio to ours | Share of matter that must collapse to match us |
|---|---|---|---|
| Our universe ([Milky Way model](r-olejak-milky-way-black-holes.md), [6% of matter in stars](r-fukugita-baryons-in-stars.md)) | 2.1 | 1 | 6% (what it did) |
| Stars without heavy elements | 4.8 to 5.2 | 2.2 to 2.5 | 2.4 to 2.7% |
| No nuclear bound states | 10.2 to 11.0 | 4.8 to 5.2 | 1.2 to 1.3% |

On these inputs our universe has made one black hole per 7,800 solar masses of ordinary matter.

The model for the two comparison worlds:

- Collapsed objects have a mass spectrum flat in the logarithm of mass between 0.08 and 500 solar masses. That is what [a review of simulations](r-klessen-primordial-mass-function.md) adopts for stars formed from gas without heavy elements. The review says understanding of that spectrum is still quite limited.
- With burning but without heavy elements, stars above 20 or 25 solar masses leave a black hole, except those between 140 and 260, which are disrupted ([stellar model](r-heger-remnants-by-metallicity.md)).
- Without nuclear bound states there is no burning. Every object above the largest mass that degeneracy pressure holds becomes a black hole. That mass is set to 2 or 3 solar masses. The proposer writes that it is unlikely to fall much.

Sensitivity:

- Upper end of the spectrum. With 100 solar masses in place of 500 the metal-free threshold falls to 0.8 to 0.9%. With 1000 it rises to 3.9 to 4.2%.
- Our universe's count. The Milky Way figure is from one model. A [cosmic estimate](r-sicilia-black-hole-density.md) puts at most about 1% of ordinary matter in stellar black holes. At an average of 14 solar masses each that allows up to 5.6 times as many black holes as the Milky Way route. On that upper route the thresholds are 14 to 15% for metal-free stars and 6.5 to 7% without nuclear bound states.
- The spectrum itself. If collapse without heavy elements made objects of one large mass and not a spread, a world that collapsed the same 6% of its matter would match us only if those objects were below about 470 solar masses each. Objects of a hundred thousand solar masses, which the review says can form in extreme conditions, would give far fewer black holes than we have.

What follows, as an inference of this project: the test now turns on one quantity. Per unit of collapsed mass, a world without heavy elements leaves more black holes than ours, by a factor of about 2 to 5. The proposal passes its second test only if such a world collapses a correspondingly smaller share of its matter, or collapses it into far larger and fewer objects.

What the result does not show:

- What share of its matter such a world would collapse. No source opened gives it. In our universe, stars without heavy elements formed only for a short time, because the first of them made heavy elements. The review says the effect of their feedback on later star formation carries major uncertainties.
- What a world without nuclear bound states would do. No simulation of one was found. The spectrum used for it is borrowed from simulations of metal-free gas in our universe.
- Anything about black holes not made by stars.
- That counting black holes by number is right. The proposal counts universes, one per black hole.
