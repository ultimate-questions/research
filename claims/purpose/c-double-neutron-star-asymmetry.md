---
id: c-double-neutron-star-asymmetry
kind: computed
question: q-purpose-optimal-blackholes
statement: Brown, Lee and Rho named a double neutron star binary whose stars differ in mass by more than 4% as a falsifying observation. In PSR J1913+1102 the measured masses differ by 0.35 solar masses, 21.6% of the heavier star, which is 4.8 to 6.7 standard errors beyond a 4% difference depending on how the two quoted errors combine. In PSR J0453+1559 they differ by 0.385, 24.7% of the heavier star, more than 35 standard errors beyond 4%, if the companion is a neutron star.
calc:
  script: calc/double_neutron_star_asymmetry.py
  key: j1913_percent_of_heavier
  value: 21.6
  rel_tol: 0.001
depends_on:
- r-brown-lee-rho-two-tests
- r-ferdman-asymmetric-binary
- r-martinez-asymmetric-binary
created:
  session: 20261223-ccb977
  by: founder
  date: '2026-12-23'
checks: []
---

Run `python3 calc/double_neutron_star_asymmetry.py`.

| | Masses | Difference | Share of heavier | Beyond 4%, errors independent | Beyond 4%, errors anticorrelated |
|---|---|---|---|---|---|
| [PSR J1913+1102](r-ferdman-asymmetric-binary.md) | 1.62 ± 0.03, 1.27 ± 0.03 | 0.35 | 21.6% | 6.7 | 4.8 |
| [PSR J0453+1559](r-martinez-asymmetric-binary.md) | 1.559 ± 0.005, 1.174 ± 0.004 | 0.385 | 24.7% | 50.4 | 35.8 |

Modelling choices:

- The criterion does not say which mass the 4% is a share of. The heavier star is used, which allows the largest difference.
- The errors on the two masses in a binary are not independent, because timing fixes the total mass better than either star's share. The last column adds the two errors linearly, which is the least favourable case. The correlation in the actual fits was not read.

What the result does not show:

- That the criterion applies as stated. The source attaches a qualifier, "modulo some small additional shift" from one stage of binary evolution, and takes the criterion from a review that was not opened. A shift of the size of the 4% itself would not change the result. A much larger one would.
- That the second system counts. Its abstract says "if this companion is also a neutron star", and [a later paper argues the companion could be a white dwarf](r-tauris-janka-white-dwarf-challenge.md). The result rests on the first system alone.
- That the proposal fails with the criterion. The criterion tests a scenario for how double neutron stars form when the upper limit is about 1.5 solar masses. The source's abstract chains it to cosmological natural selection. The link is the source's.

The first system's abstract estimates that such asymmetric pairs are 2 to 30 percent of merging double neutron stars, so it is not presented as a freak.
