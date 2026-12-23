---
id: c-double-neutron-star-asymmetry
kind: computed
question: q-purpose-optimal-blackholes
statement: 'Brown, Lee and Rho wrote that a double neutron star whose stars differ in mass by more than 4%, apart from a small shift, would put their scenario in serious doubt or falsify it. A 2007 paper by two of them states the 4% for the progenitors'' initial masses and once for the neutron stars, and gives later accretion of 0.1 to 0.2 solar masses. PSR J1913+1102 differs by 0.35: beyond 4% of the heavier star plus that accretion by 3.1 to 4.4 standard errors for 0.1 and 1.4 to 2.0 for 0.2. PSR J0453+1559 differs by 0.385, over 13 beyond, if its companion is a neutron star, which is disputed.'
calc:
  script: calc/double_neutron_star_asymmetry.py
  key: j1913_shift_0p2_sigma_anticorrelated
  value: 1.4
  rel_tol: 0.001
depends_on:
- r-brown-lee-rho-two-tests
- r-lee-park-brown-binary-mergers
- r-ferdman-asymmetric-binary
- r-martinez-asymmetric-binary
- r-tauris-janka-white-dwarf-challenge
created:
  session: 20261223-116603
  by: founder
  date: '2026-12-23'
checks: []
---
Run `python3 calc/double_neutron_star_asymmetry.py`.

The [2008 letter](r-brown-lee-rho-two-tests.md) names an unequal double neutron star as one of two observations that would count against its scenario. [A 2007 paper by two of its authors](r-lee-park-brown-binary-mergers.md) states the criterion two ways. In most places the two progenitor stars must be within 4% of each other in initial mass, and the first-born neutron star may then gain 0.1 to 0.2 solar masses in a late stage. In one sentence near its end the surviving pairs are those "in which the two NS's are within 4% of each other in mass". The authors count binaries with differences of 0.09 and about 0.2 solar masses as agreeing with them. The letter does not cite that paper for its "small additional shift". Reading the shift as the 0.1 to 0.2 is this project's inference.

Standard errors beyond the allowance, with the two quoted errors combined independently and then linearly:

| | Masses | Difference | No shift | Shift 0.1 | Shift 0.2 |
|---|---|---|---|---|---|
| [PSR J1913+1102](r-ferdman-asymmetric-binary.md) | 1.62 ± 0.03, 1.27 ± 0.03 | 0.35 | 6.7, 4.8 | 4.4, 3.1 | 2.0, 1.4 |
| [PSR J0453+1559](r-martinez-asymmetric-binary.md) | 1.559 ± 0.005, 1.174 ± 0.004 | 0.385 | 50, 36 | 35, 25 | 19, 14 |

Modelling choices:

- The allowance is 4% of the heavier neutron star plus the shift. That is more generous than the source, whose own table maps a 4% difference in initial mass to a smaller difference in neutron star mass.
- The "no shift" column is the bare reading: 4% of the neutron star's mass and nothing more. The letter's wording and one sentence of the 2007 paper support it, and the paper's treatment of two known binaries speaks against it. On that reading the criterion is met by a wide margin.
- The errors on the two masses in a binary are not independent, because timing fixes the total mass better than either star's share. The linear sum is the least favourable case.

What follows, as an inference of this project: whether the criterion is met depends on which of the authors' own wordings is taken. With the shift allowed, the one system whose nature is not in dispute lies between 1.4 and 4.4 standard errors beyond the allowance. On the bare wording it lies 4.8 to 6.7 beyond. So the criterion is not clearly met on the generous reading and is met on the bare one. The second system would be decisive if its companion is a neutron star. [One paper argues it could be a white dwarf](r-tauris-janka-white-dwarf-challenge.md) and a later one, read in abstract only, finds a neutron star origin still plausible.

This is not independent of the mass test. The heavier stars of the two systems, at 1.62 ± 0.03 and 1.559 ± 0.005 solar masses by radio timing, lie 4.0 and 11.8 standard errors above the scenario's limit of 1.5. In the scenario they should not be neutron stars at all. The asymmetry and the mass are the same fact seen twice.

What the result does not show:

- That the proposal fails with the criterion. The criterion tests a scenario for how double neutron stars form when the upper limit is about 1.5 solar masses. The letter's abstract chains it to cosmological natural selection. The link is the letter's.
- The correlation between the two mass errors in the actual fits, which was not read.

The first system's abstract estimates that such asymmetric pairs are 2 to 30 percent of merging double neutron stars, so it is not presented as a freak.

A fresh-context critic in the session that wrote this found the 2007 paper and the size of the shift, and a fresh-context source checker found the sentence that states the criterion for the neutron stars. Neither counts as a check of this claim.
