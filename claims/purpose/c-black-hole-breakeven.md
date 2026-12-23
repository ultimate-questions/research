---
id: c-black-hole-breakeven
kind: computed
question: q-purpose-optimal-blackholes-nonuclei
statement: 'A world without nuclear bound states, in which every object above 2 to 3 solar masses becomes a black hole, would match our count of black holes by forming 1.8 to 2.0% of its ordinary matter into objects, if their masses are spread evenly in the logarithm from 0.08 to 500 solar masses. Our universe has formed about 10% into stars. On an upper bound for our own count the threshold is 6.5 to 7.0%. Across four mass spectra and both counts, the black holes left per unit of mass formed are 0.8 to 24 times ours for that world and 0.2 to 8 times ours for first-generation stars that burn.'
calc:
  script: calc/black_hole_breakeven.py
  key: no_nuclei_3_breakeven_share
  value: 0.0195
  rel_tol: 0.001
depends_on:
- r-smolin-early-stars-test
- r-klessen-primordial-mass-function
- r-heger-remnants-by-metallicity
- r-olejak-milky-way-black-holes
- r-fukugita-baryons-in-stars
- r-fukugita-black-hole-inventory
- r-sicilia-black-hole-density
- r-lee-park-brown-binary-mergers
- r-gurian-metal-free-efficiency
- r-gurian-worked-examples
created:
  session: 20261223-ccb977
  by: founder
  date: '2026-12-23'
checks: []
---
Run `python3 calc/black_hole_breakeven.py`.

The proposer's test from early star formation says: if more black holes form in a world without nuclear bound states than in ours, [the claim is refuted](r-smolin-early-stars-test.md). The number of black holes is a product of two factors. One is how much matter forms into stars or other compact objects. The other is how many black holes each unit of mass formed leaves. This calculation works out the second factor under stated assumptions and reports what the first would then have to be.

Everything is counted per unit of mass formed into objects. Stars shed mass, so [the mass ever formed into stars is 1.6 times the mass now in them](r-fukugita-black-hole-inventory.md).

**Our universe.**

| Route | Black holes per 1000 solar masses formed | Ordinary matter per black hole |
|---|---|---|
| [Model of the Milky Way](r-olejak-milky-way-black-holes.md) and [6% of matter now in stars](r-fukugita-baryons-in-stars.md) | 2.06 | 5,000 solar masses |
| [Cosmic inventory](r-fukugita-black-hole-inventory.md) | 2.14 | 4,800 |
| Upper bound: [at most 1% of matter in stellar black holes](r-sicilia-black-hole-density.md) at 14 solar masses each | 7.4 | 1,400 |

Our universe has formed about 9.7% of its ordinary matter into stars. The first two routes agree, which is weaker support than it looks, because both rest on stellar models of the same kind.

**Comparison populations**, with a mass spectrum flat in the logarithm of mass from 0.08 to 500 solar masses, which is what [a review of simulations](r-klessen-primordial-mass-function.md) adopts for the first generation of stars. The review says understanding of that spectrum is still quite limited.

| | Black holes per 1000 solar masses formed | Ratio to ours | Share of matter that must form into objects to match us |
|---|---|---|---|
| No nuclear bound states | 10.2 to 11.0 | 5.0 to 5.4 | 1.8 to 2.0% |
| First-generation stars in our universe | 4.8 to 5.2 | 2.3 to 2.5 | 3.8 to 4.2% |

- **No nuclear bound states.** No burning. Every object above the largest mass that degeneracy pressure holds becomes a black hole. That mass is set to 2 or 3 solar masses. The proposer writes only that it is unlikely to fall much. With 6 solar masses the threshold is 2.3%.
- **First-generation stars.** They burn and begin with no heavy elements. Stars above 20 or 25 solar masses leave a black hole, except those between 140 and 260, which are disrupted ([stellar model](r-heger-remnants-by-metallicity.md)). This row is not a world. Such stars make heavy elements, and their fates rest on burning carbon. It is shown because it is the only population without heavy elements that has been modelled.

**How much the ratio depends on the mass spectrum and on our own count.** Each cell gives the ratio to ours on the Milky Way route and then on the upper bound.

| Mass spectrum | No nuclear bound states | First-generation stars |
|---|---|---|
| Flat in the logarithm, 0.08 to 500 | 5.0 to 5.4, then 1.4 to 1.5 | 2.3 to 2.5, then 0.65 to 0.71 |
| Flat, top at 100 | 17 to 19, then 4.8 to 5.3 | 6.7 to 7.8, then 1.9 to 2.2 |
| Flat, top at 1000 | 2.8 to 3.0, then 0.79 to 0.84 | 1.5 to 1.6, then 0.42 to 0.45 |
| Power law like today's, 0.1 to 100 | 14 to 24, then 3.9 to 6.7 | 0.68 to 0.96, then 0.19 to 0.27 |

Two further sensitivities. If objects formed without heavy elements all had one large mass and not a spread, a world forming the same share of its matter as ours would match us only if those objects were below about 490 solar masses each. And [one model of star formation without heavy elements](r-gurian-worked-examples.md) gives, for single episodes in small early halos, 0.07 to 1.6% of a halo's ordinary matter formed into stars in five worked cases and 43% in a sixth that its authors flag. Those shares are this project's reading of the model's table.

![Share of matter that must form into objects to match our count of black holes](../../docs/examples/black-hole-breakeven.svg)

The figure is drawn by `docs/examples/black_hole_breakeven_figure.py` from this script's output.

What follows, as an inference of this project:

- For the world the proposer names, the count per unit of mass formed is higher than ours on fifteen of the sixteen combinations in the table, because nothing above the degenerate limit can avoid collapse. The exception is the heaviest spectrum on the upper bound.
- So the proposal passes this test only if such a world forms a much smaller share of its matter into objects than our universe's tenth: below about a fiftieth on the main routes, below about a fifteenth on the upper bound.
- For first-generation stars the sign is not fixed. The ratio runs from a fifth to eight depending on the spectrum and the route.
- The test therefore turns on three things no source opened settles: the mass spectrum of objects formed without heavy elements, our own count of black holes and the share of matter such a world would form into objects.

What the result does not show:

- What share of its matter such a world would form into objects. No source opened gives it. In our universe stars without heavy elements formed only briefly, because the first of them made heavy elements.
- What a world without nuclear bound states would do. No simulation of one was found. Its mass spectrum is borrowed from simulations of the first stars in our universe.
- The uncertainties on the inputs, which are not propagated. The share of matter in stars is quoted as 6 ± 1% and the mass of the Milky Way's disk to about a fifth.
- Anything about black holes not made by stars.
- That counting black holes by number is right. The proposal counts universes, one per black hole.

A fresh-context critic in the session that wrote this found that an earlier version compared mass formed with mass remaining and presented one choice of spectrum as a result. This version is the repair. A critique from inside the author's session does not count as a check.
