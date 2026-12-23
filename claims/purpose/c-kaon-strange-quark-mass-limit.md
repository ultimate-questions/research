---
id: c-kaon-strange-quark-mass-limit
kind: computed
question: q-purpose-optimal-blackholes
statement: 'In the kaon condensation model of Thorsson, Prakash and Lattimer (1994), with the strange quark mass scaled and all else fixed, a 10% lighter strange quark lowers the density at which kaons condense by 3 to 5% in all nine published cases. The maximum neutron star mass with a condensate then moves by -0.03 to +0.02 solar masses: down in one of four cases, up in three. Having a condensate at all lowers it by 0.2 to 0.4. The calculation reproduces nine published thresholds within 0.01 and six masses within 0.02. In this model a lighter strange quark does not reliably lower the mass limit.'
calc:
  script: calc/kaon_condensate_strange_quark.py
  key: mmax_largest_move_10pc
  value: 0.033
  rel_tol: 0.05
depends_on:
- r-thorsson-kaon-model-thresholds
- r-thorsson-kaon-benchmark-masses
created:
  session: 20261223-116603
  by: founder
  date: '2026-12-23'
checks: []
---
Run `python3 calc/kaon_condensate_strange_quark.py`.

![Two panels. Left: the density at which kaons condense falls in all nine cases when the strange quark is made lighter. Right: the maximum neutron star mass with a condensate barely moves and goes both ways, far below the masses without a condensate.](../../docs/examples/kaon-strange-quark.svg)

**The step this tests.** The neutron star test rests on one physical step, which the ledger had only in the proposer's words: [a heavy star would show that lowering the strange quark mass gives a lower limit and more black holes](r-smolin-heavy-pulsar-1997.md), and [the strange quark mass can be varied to raise and lower that limit](r-smolin-mass-limit-2006.md). No source opened varies the strange quark mass. This calculation does, inside one published model.

**The model.** [Thorsson, Prakash and Lattimer (1994)](r-thorsson-kaon-condensate-masses.md) describe kaons and nucleons with a chiral Lagrangian at lowest order, a parametrised nuclear force, electrons and muons in equilibrium and the equations of relativistic stellar structure. It was chosen because its authors are not the proposer, its formulas are complete in the source and it publishes tables against which a reimplementation can be tested. It is not independent of the line of work the proposal used.

**The one new ingredient.** [In the model the square of the kaon mass and three coefficients for baryon masses each enter multiplied by the strange quark mass](r-thorsson-kaon-model-thresholds.md). Scaling the strange quark mass by a factor scales those four numbers by it. The nuclear force, the pion decay constant and the nucleon mass are held fixed. This rule is this project's reading of the paper's formulas. The paper never varies the strange quark mass.

**Benchmark.** The reimplementation was tested against the paper's tables before anything was varied.

| Quantity | Published | Here |
|---|---|---|
| Nine threshold densities, in units of nuclear density | 2.30 to 4.95 | each within 0.006 |
| The first threshold with electrons only | 3.90 | 3.895 |
| Region of constant pressure, one case | 2.26 to 5.47 | 2.26 to 5.48 |
| Maximum mass without a condensate, two stiffnesses | 1.723, 1.937 | 1.739, 1.949 |
| Maximum mass, weakest coupling | 1.428, 1.752 | 1.441, 1.764 |
| Maximum mass, stronger coupling | 1.441, 1.576 | 1.456, 1.589 |

All six masses come out high by 0.012 to 0.016 solar masses. A likely cause is the crust, where the paper uses two published equations of state and this calculation a power law. An offset that is the same in every case cancels in the differences below. [The published values are in a record of their own](r-thorsson-kaon-benchmark-masses.md).

**Result one: the threshold.** In all nine published cases a lighter strange quark lowers the density at which kaons condense.

| Strange quark mass | Change in threshold density |
|---|---|
| 10% lighter | -2.7 to -5.5% |
| 10% heavier | +2.3 to +5.2% |
| halved | -19 to -32% |

The threshold moves by a quarter to a half of the fractional change in the strange quark mass: 0.25 to 0.54 across the nine cases. The direction is not a numerical accident. In the model's condition for the threshold, one side holds the kaon mass and the attraction tied to the strangeness of the proton and is proportional to the strange quark mass. The other side does not contain it.

**Result two: the mass limit.** Maximum masses in solar masses, for the four cases with a published value:

| Stiffness, coupling | 10% lighter | Present | 10% heavier | No condensate |
|---|---|---|---|---|
| 180 MeV, weakest | 1.450 | 1.447 | 1.478 | 1.739 |
| 240 MeV, weakest | 1.731 | 1.764 | 1.792 | 1.949 |
| 180 MeV, stronger | 1.461 | 1.456 | 1.453 | 1.739 |
| 240 MeV, stronger | 1.604 | 1.589 | 1.577 | 1.949 |

A 10% lighter strange quark moves the limit by -0.033, +0.003, +0.005 and +0.015 solar masses. It falls in one case and rises in three, in two of them by less than 0.01. The sign follows the coupling. At the weakest coupling the limit rises with the strange quark mass. At the stronger one it falls. Two effects compete. A lighter strange quark starts the condensate at a lower density, which softens the star earlier. It also weakens every term through which the condensate lowers the pressure, because those terms are proportional to the strange quark mass.

Against that, having a condensate at all lowers the limit by 0.19 to 0.36 solar masses in the same four cases.

**What follows, as an inference of this project.** Three things, all inside this one model.

1. The first half of the proposer's step holds in direction and holds weakly. A lighter strange quark makes kaons condense at lower density, by 3 to 5% for a 10% change.
2. The second half does not hold as stated. Once a condensate is present the limit is nearly flat in the strange quark mass and moves in either direction. "Lowering the strange quark mass gives a lower limit" is true in one of four cases.
3. The large effect is the one of having a condensate or not. A lighter strange quark lowers the limit appreciably only if it brings a condensate into stars that had none. For a small change that requires the threshold to lie within a few percent of the density at the centre of the heaviest star. Nothing in the ledger says it does, and [one later paper suggests it may lie beyond the densities of stable stars](r-pandharipande-kaon-threshold.md).

For the neutron star test: the measured heavy stars contradict the limit the proposal stated. They count against a local maximum only through the premise that a small lowering of the strange quark mass would lower the limit, and this model does not support that premise in general.

The mirror case, by the symmetry test of `docs/evidence.md`. Had the measured limit turned out near 1.6, the same result would have kept it from counting for the proposal. A limit that hardly responds to small changes in the strange quark mass says little about whether that mass sits at a local maximum, whichever value the limit has.

A side remark on slopes. In each of the four cases the limit has a small slope that is not zero, so in each there is one direction of change that lowers the limit a little and would add a few black holes. A point that is exactly a local maximum in the strange quark mass would have none. The slopes are far smaller than what a lowest-order model can establish about nature, so this is noted and nothing is built on it.

**Modelling choices.**

- The scaling rule. It is exact in the model, which sets the two light quark masses to zero in the terms that matter, and approximate in nature.
- The nucleon mass is held fixed. The model has a formula for how it moves with the strange quark mass. With that formula applied, the 10% lighter values at the stronger coupling become 1.481 and 1.625 instead of 1.461 and 1.604, so the limit rises by a further 0.02. At the weakest coupling the formula gives no change. Comparing masses in solar units between worlds with different nucleon masses is itself a convention.
- The nuclear force is held fixed. In nature a different strange quark mass would change it a little.
- Masses are computed for one of the paper's three forms of the symmetry energy, the one with a published value at both couplings. The paper says star properties depend much more on the stiffness than on that form.
- The maximum is taken over all central pressures. In one case, 180 MeV at the weakest coupling, two branches of stars come within 0.006 solar masses of each other. The paper lists the denser branch, 1.428 against 1.441 here, and the overall maximum here is 1.447 on the branch that ends where the condensate sets in. The changes in that row involve a switch between the two.
- Where the pressure would fall with density it is held constant between two densities, as in the paper.

**What the result does not show.**

- Anything about real stars directly. Every star with a condensate in these tables is lighter than 1.8 solar masses, below the 1.937 ± 0.014 [measured by radio timing](c-pulsar-masses-against-limits.md). So the model as tabulated is itself excluded as a description of nature. It is used here for the direction and size of a dependence, which is a weaker use.
- What a stiffer nuclear force would give. A scratch attempt to refit the force for higher stiffness produced stars that got lighter as the force got stiffer, which is unphysical, and was dropped. It is not in the ledger calculation.
- Higher orders of the chiral expansion and correlations, which [a later paper](r-pandharipande-kaon-threshold.md) says raise the threshold.
- Hyperons. A lighter strange quark also lowers the masses of particles that contain it and that can appear in dense matter, which softens a star by another route. That could restore the proposer's direction. It was not modelled.
- Any other effect of the strange quark mass on the number of black holes.
- Whether holding the pressure constant is the right construction. A fresh-context checker reported a 1998 paper that argues it is not. That paper was not opened.
- The erratum to the 1994 paper, which was not opened.

Nobody independent has recomputed this. It was written in one session.
