---
id: c-black-hole-gain-lower-limit
kind: computed
question: q-purpose-optimal-blackholes
statement: 'If every neutron star above 1.5 solar masses were a black hole instead, the number of black holes from massive stars would rise by a factor that depends on which sample stands for birth masses: 1.1 to 1.2 on double neutron stars, 1.3 to 2.2 on two 2012 fits to stars near their birth mass and 2.4 to 4.8 on 2016 fits to slow and recycled pulsars, each with remnant shares from one stellar model. A second route, lowering the least initial mass that leaves a black hole from 20 or 25 to 18 solar masses, gives 1.2 to 2.1. For a limit of 1.6 the first route gives 1.0 to 3.7.'
calc:
  script: calc/black_hole_gain_lower_limit.py
  key: gain_1p5_near_birth_2012_max
  value: 2.202
  rel_tol: 0.001
depends_on:
- r-ozel-freire-mass-distributions
- r-ozel-2012-birth-masses
- r-ozel-2012-second-fit
- r-heger-remnants-by-metallicity
- r-brown-lee-rho-lowest-limit
- r-lee-park-brown-binary-mergers
- r-bramante-raj-status
created:
  session: 20261223-ccb977
  by: founder
  date: '2026-12-23'
checks: []
---
Run `python3 calc/black_hole_gain_lower_limit.py`.

The question is what was at stake in the neutron star test: how many more black holes a limit of 1.5 solar masses would give than the limit our universe has. One source says the gain [would arguably be small](r-bramante-raj-status.md). No source opened gives a figure for the total. The "five times more" in [the 2008 letter](r-brown-lee-rho-lowest-limit.md) is [a ratio among binaries](r-lee-park-brown-binary-mergers.md) and not a gain in the total.

**Route one: measured masses.** The share of neutron stars above the limit is read from a normal distribution fitted to a sample. The gain is one plus that share times the ratio of neutron stars to black holes among massive single stars at solar metallicity, which [one model](r-heger-remnants-by-metallicity.md) puts at 87 to 13 or 75 to 25.

| Sample (mean, dispersion) | Share above 1.5 | Gain, limit 1.5 | Share above 1.6 | Gain, limit 1.6 |
|---|---|---|---|---|
| [Double neutron stars](r-ozel-freire-mass-distributions.md) (1.33, 0.09) | 3% | 1.09 to 1.20 | 0.1% | 1.00 to 1.01 |
| [Near birth mass, 2012 fit](r-ozel-2012-birth-masses.md) (1.28, 0.24) | 18% | 1.5 to 2.2 | 9% | 1.3 to 1.6 |
| [Same class, second 2012 fit](r-ozel-2012-second-fit.md) (1.24, 0.20) | 10% | 1.3 to 1.6 | 4% | 1.1 to 1.2 |
| Slow pulsars, 2016 fit (1.49, 0.19) | 48% | 2.4 to 4.2 | 28% | 1.8 to 2.9 |
| Recycled pulsars, 2016 fit (1.54, 0.23) | 57% | 2.7 to 4.8 | 40% | 2.2 to 3.7 |

The second, third and fourth rows are fits by the same first author to the class of stars described as near their birth masses. The two 2012 fits use the same eight stars with different mass estimates for six of them. The share above 1.5 moves from 10% to 18% between those two and to 48% on the 2016 fit. Recycled pulsars have gained mass since birth and are the least suitable row.

**Route two: the mass of the star that collapses.** The 2008 letter says that with a limit of 1.5 black holes form from stars of about 18 solar masses. The stellar model has them form from 20 or 25. With a power-law mass function of slope 2.35 above 9 solar masses, stars between 18 and 25 are 14% of massive stars and those between 18 and 20 are 5%.

| Threshold now | Gain at solar metallicity | Gain at zero metallicity |
|---|---|---|
| 25 solar masses | 2.1 | 1.6 |
| 20 solar masses | 1.2 | 1.2 |

On this route 7 to 16% of neutron stars would be black holes, which is close to the two 2012 fits and far from the 2016 ones.

What follows, as an inference of this project: on four of the six ways of estimating it the gain is between 1.1 and 2.2. It reaches 2.4 to 4.8 only if the 2016 fits to slow or recycled pulsars stand for birth masses. An earlier version of this claim said the number of black holes would at least double. That rested on the 2016 fit alone and is withdrawn. A gain below about two is still a gain, so a lower limit would still have raised the count, if a lower limit was available.

The same reasoning bears on one objection in r-bramante-raj-status, that a gap in the masses of compact objects between 2 and 5 solar masses may make the limit irrelevant. For a limit of 1.5 the objection does not apply, since stars between 1.5 and 2.1 solar masses are observed as neutron stars. For a limit of 2 against 2.4 it may.

What the result does not show:

- The true distribution of neutron star masses at birth. Measured stars are in binaries and are a selected sample. [A review](r-lattimer-prakash-two-solar-mass.md) reports that supernova models imply newly formed neutron stars are no heavier than about 1.5 solar masses. On that premise the gain is close to one.
- That the stellar model's shares are right. It treats single stars with a simplified account of mass loss. At zero metallicity its ratio of neutron stars to black holes is lower and the gains on route one fall by about a third to a half.
- That a lower limit is physically available. Whether a change in the strange quark mass would produce it is the open step in r-smolin-heavy-pulsar-1997. c-kaon-strange-quark-mass-limit computes it in one published model and finds no consistent lowering.
- That nothing else changes. r-brown-lee-rho-lowest-limit argues that going below 1.5 would cost carbon.

A fresh-context critic in the session that wrote this supplied the second route and the 2012 fit, and a fresh-context source checker found the second 2012 fit. Neither counts as a check of this claim.
