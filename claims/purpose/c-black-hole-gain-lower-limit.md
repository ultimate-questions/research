---
id: c-black-hole-gain-lower-limit
kind: computed
question: q-purpose-optimal-blackholes
statement: If every neutron star above 1.5 solar masses were a black hole instead, then on three fitted distributions of measured neutron star masses between 3% and 57% of neutron stars would be black holes, and with the shares of neutron stars and black holes among massive single stars in one stellar model the number of black holes from massive stars would rise by a factor between 1.1 and 4.8. For a limit of 1.6 the factor is between 1.0 and 3.7. The low end comes from double neutron stars and the high end from the two wider samples.
calc:
  script: calc/black_hole_gain_lower_limit.py
  key: gain_1p5_slow_high
  value: 4.206
  rel_tol: 0.001
depends_on:
- r-ozel-freire-mass-distributions
- r-heger-remnants-by-metallicity
- r-brown-lee-rho-lowest-limit
- r-bramante-raj-status
created:
  session: 20261223-ccb977
  by: founder
  date: '2026-12-23'
checks: []
---

Run `python3 calc/black_hole_gain_lower_limit.py`.

The question is what was at stake. Two sources disagree: one says a limit of 1.5 gives [about five times more light black holes](r-brown-lee-rho-lowest-limit.md), the other that the gain [would arguably be small](r-bramante-raj-status.md). Neither shows a calculation in the passages read.

| Sample of measured masses | Share above 1.5 | Gain, limit 1.5 | Share above 1.6 | Gain, limit 1.6 |
|---|---|---|---|---|
| Double neutron stars (1.33, 0.09) | 3% | 1.09 to 1.20 | 0.1% | 1.00 to 1.01 |
| Slow pulsars, near birth mass (1.49, 0.19) | 48% | 2.4 to 4.2 | 28% | 1.8 to 2.9 |
| Recycled pulsars (1.54, 0.23) | 57% | 2.7 to 4.8 | 40% | 2.2 to 3.7 |

The model: the share of neutron stars above the limit comes from a normal distribution [fitted to each sample](r-ozel-freire-mass-distributions.md). The gain is one plus that share times the ratio of neutron stars to black holes among massive single stars at solar metallicity, which [one model](r-heger-remnants-by-metallicity.md) puts at 87 to 13 or 75 to 25.

What follows, as an inference of this project: the gain is not small unless neutron stars are born with masses like those in double neutron star systems. On the sample the source describes as near birth masses the number of black holes would at least double. The top of the range is close to the factor of five the nuclear physicists stated.

The same reasoning answers one objection in r-bramante-raj-status, that a gap in the masses of compact objects between 2 and 5 solar masses may make the limit irrelevant. Stars between 1.5 and 2.1 solar masses are observed as neutron stars. Under a limit of 1.5 they would not be.

What the result does not show:

- The true distribution of neutron star masses. Measured stars are in binaries and are a selected sample. The fits are from 2016.
- That the stellar model's shares are right. It treats single stars with a simplified account of mass loss.
- That a lower limit is physically available. Whether a change in the strange quark mass would produce it is the open step in r-smolin-heavy-pulsar-1997.
- That nothing else changes. A lower limit would also change which stars explode, and r-brown-lee-rho-lowest-limit argues that going below 1.5 would cost carbon.
