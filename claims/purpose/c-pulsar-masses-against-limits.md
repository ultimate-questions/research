---
id: c-pulsar-masses-against-limits
kind: computed
question: q-purpose-optimal-blackholes
statement: Against the stated upper mass limits for neutron stars, PSR J1614-2230 at 1.937 ± 0.014 solar masses lies 24 standard errors above 1.6. PSR J0740+6620 at 2.08 ± 0.07 lies 6.9 above 1.6, 1.1 above 2.0, 4.6 below 2.4 and 6.0 below 2.5. PSR J0952-0607 at 2.35 ± 0.11 lies 6.8 above 1.6, 3.2 above 2.0, 0.5 below 2.4 and 1.4 below 2.5. The measurers' own lower bound on the maximum mass at three standard errors is 0.33 above 1.6 and 0.07 below 2.0 from radio timing alone, and 0.12 above 2.0 and 0.38 below 2.5 from all pulsars.
calc:
  script: calc/pulsar_mass_limits.py
  key: j0952_vs_2p0_sigma
  value: 3.182
  rel_tol: 0.001
depends_on:
- r-psr-j0740-mass
- r-psr-j0952-mass
- r-romani-2025-mass-bound
- r-smolin-heavy-pulsar-1997
- r-smolin-mass-limit-2006
- r-smolin-2004-conditions
- r-smolin-mass-limit-2012
- r-brown-lee-rho-two-tests
- r-lattimer-prakash-two-solar-mass
created:
  session: 20261223-ccb977
  by: founder
  date: '2026-12-23'
revisions:
  - {session: 20261223-116603, by: founder, date: 2026-12-23, note: "Replaced the 2022 uncertainty on PSR J0952-0607 (0.17) by the 2025 one (0.11), which moved the calc value from 2.059 to 3.182. Added PSR J1614-2230, the level of 2.4 and the measurers' two bounds at three standard errors to the statement, and four records to depends_on."}
checks: []
---

Run `python3 calc/pulsar_mass_limits.py`. Each figure in the table is the measured mass minus the level, divided by the quoted uncertainty.

| | 1.6 | 2.0 | 2.4 | 2.5 |
|---|---|---|---|---|
| PSR J1614-2230, radio timing | +24.1 | −4.5 | −33.1 | −40.2 |
| [PSR J0740+6620](r-psr-j0740-mass.md), radio timing | +6.9 | +1.1 | −4.6 | −6.0 |
| PSR J0952-0607, [2025](r-romani-2025-mass-bound.md), companion model | +6.8 | +3.2 | −0.5 | −1.4 |
| PSR J0952-0607, [2022](r-psr-j0952-mass.md), companion model | +4.4 | +2.1 | −0.3 | −0.9 |

![Stated levels and measured neutron star masses](../../docs/examples/pulsar-mass-limits.svg)

The figure is drawn by `docs/examples/pulsar_mass_limits_figure.py` from the inputs of the script.

Where the four levels come from:

- **1.6.** The limit the proposal stated in [2004](r-smolin-2004-conditions.md) ("less than 1.6") and [2006](r-smolin-mass-limit-2006.md). The Brown-Bethe scenario it relied on put it at [about 1.5](r-brown-lee-rho-two-tests.md).
- **2.0.** A level with two different roles. In 2008 Brown, Lee and Rho named a star of about 2 solar masses or more as the observation that would count against a scenario whose limit is about 1.5. In [2012](r-smolin-mass-limit-2012.md) the proposer made a limit below 2 the prediction itself.
- **2.4.** The mass at which an [independent review](r-lattimer-prakash-two-solar-mass.md) says significant amounts of exotic matter, a kaon condensate included, would be excluded.
- **2.5.** The mass the proposer called certainly sufficient in [1997](r-smolin-heavy-pulsar-1997.md) and 2004.

A measured star is a lower bound on the true upper limit, so one star above a level is enough to exceed it.

Read level by level, this is what the measurements show:

- The level of 1.6 is exceeded by radio timing alone, by two stars: PSR J1614-2230 by 24 standard errors and PSR J0740+6620 by 6.9. That holds whatever happens to the stars measured by modelling a heated companion, of which the heaviest lies 6.8 above.
- The level of 2.0 is exceeded if the companion-model masses are accepted: the measurers' bound from all pulsars is 2.12 at three standard errors. On radio timing alone it is reached at about one standard error (2.08 ± 0.07) and the three standard error bound is 1.93, below it.
- The levels of 2.4 and 2.5 are not reached. The heaviest star is half a standard error below 2.4 and 1.4 below 2.5.

What the result does not show:

- Which level is the right one, or that the two uses of 2.0 are one test. Records in the ledger fix the order of events. In 2008 a star of about 2 was the margin for refuting a limit of 1.5, written down before the first precise measurement of a star near 2 solar masses in 2010. The proposer's statement of a limit below 2 as the prediction dates from 2012 and cites a review written in the light of that measurement.
- That the uncertainties are normal. The mass of PSR J1614-2230 is taken from the 2025 paper, which cites a radio timing study that was not opened.
- That the companion-model masses are right. The measurers say the cautious reader should use the radio bounds, and one star once put at 2.01 by an optical method has been revised to 1.81.
- That a heavy neutron star means more black holes were possible. That step is the proposer's nuclear physics. Its size is estimated in c-black-hole-gain-lower-limit and disputed in r-bramante-raj-status.
