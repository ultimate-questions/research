---
id: c-pulsar-masses-against-limits
kind: computed
question: q-purpose-optimal-blackholes
statement: Against the three upper mass limits for neutron stars that Smolin stated, PSR J0740+6620 at 2.08 ± 0.07 solar masses lies 6.9 standard errors above 1.6, 1.1 above 2.0 and 6.0 below 2.5, and PSR J0952-0607 at 2.35 ± 0.17 lies 4.4 above 1.6, 2.1 above 2.0 and 0.9 below 2.5.
calc:
  script: calc/pulsar_mass_limits.py
  key: j0952_vs_2p0_sigma
  value: 2.059
  rel_tol: 0.001
depends_on:
- r-psr-j0740-mass
- r-psr-j0952-mass
- r-smolin-heavy-pulsar-1997
- r-smolin-mass-limit-2006
- r-smolin-mass-limit-2012
created:
  session: 20261223-ccb977
  by: founder
  date: '2026-12-23'
checks: []
---

Run `python3 calc/pulsar_mass_limits.py`. Each figure is the measured mass minus the limit, divided by the quoted uncertainty.

| | 1.6 ([2006](r-smolin-mass-limit-2006.md)) | 2.0 ([2012](r-smolin-mass-limit-2012.md)) | 2.5 ([1997, decisive](r-smolin-heavy-pulsar-1997.md)) |
|---|---|---|---|
| [PSR J0740+6620](r-psr-j0740-mass.md) | +6.9 | +1.1 | −6.0 |
| [PSR J0952-0607](r-psr-j0952-mass.md) | +4.4 | +2.1 | −0.9 |

![Three stated limits and two measured neutron star masses](../../docs/examples/pulsar-mass-limits.svg)

The figure is drawn by `docs/examples/pulsar_mass_limits_figure.py` from the inputs of the script.

A measured star is a lower bound on the true upper limit, so one star above a level is enough to exceed it.

The script also reads each quoted uncertainty as the width of a normal distribution. On that reading the share of the distribution above 2.0 is 0.87 for the first pulsar and 0.98 for the second, and the share above 2.5 is 0.19 for the second and nil for the first. These are properties of the two measurements under one reading of their errors. They are not anyone's estimate of a hypothesis.

The authors of the second measurement give their own bound, which does not depend on the normal reading: [the highest neutron star mass is above 2.09 solar masses at three standard errors](r-romani-maximum-mass-bound.md). That is above the 2012 level and below 2.5.

What the result does not show:

- Which level is the right one. The answer to "do the measurements count against the proposal" is yes at 1.6, probably at 2.0 and no at 2.5, and the level was the proposer's to state. It moved upward twice, the second time after a star near 2 solar masses had been measured.
- That the uncertainties are normal. The first is quoted as a 68.3 per cent credible interval. For the second the abstract gives a plus and minus figure from a model of the companion star's heating. Both abstracts were reopened this session and the full texts were not.
- That a heavy neutron star means more black holes were possible. That step is the proposer's nuclear physics and is unchecked here.
