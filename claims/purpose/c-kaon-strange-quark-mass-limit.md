---
id: c-kaon-strange-quark-mass-limit
kind: computed
question: q-purpose-optimal-blackholes
statement: 'In the kaon condensation model of Thorsson, Prakash and Lattimer (1994), with the strange quark mass scaled and all else fixed, a 10% lighter strange quark lowers the density at which kaons first appear by 2.7 to 5.5% in all nine published cases. The highest neutron star mass then falls in four and rises in four of the eight published cases at the two stiffer forces and never moves by more than 0.04 solar masses. Over a wider range it is not monotonic: in the four cases scanned it is lowest at 0.7 to 1.6 times the present strange quark mass. The model does not fix the sign of the effect.'
calc:
  script: calc/kaon_condensate_strange_quark.py
  key: mmax_largest_move_10pc
  value: 0.039
  rel_tol: 0.05
depends_on:
- r-thorsson-kaon-model-thresholds
- r-thorsson-kaon-benchmark-masses
- r-thorsson-kaon-other-forms
- r-alexandrou-strange-sigma-term
created:
  session: 20261223-116603
  by: founder
  date: '2026-12-23'
checks: []
---
Run `python3 calc/kaon_condensate_strange_quark.py`.

![Two panels. Left: the density at which kaons first appear falls in all nine cases when the strange quark is made lighter. Right: the highest neutron star mass against the strange quark mass in four cases. Two lines have their lowest point below the present mass or at it, two above it.](../../docs/examples/kaon-strange-quark.svg)

**How this entry came to its present form.** Its first version used four cases and one step size and concluded that a lighter strange quark lowers the limit in one case of four and that the proposer's step "does not hold as stated". A critic with a fresh context, working inside the same session, reran the script and broke that conclusion on four points: the four cases left out four published ones, one row changed sign with the size of the step, the explanation given for the signs was wrong for two rows, and a conditional the question page drew from it was false. The critic's runs were repeated by the author and the script now prints what they found. That critique does not count as a check under the rules, since it came from the author's own session. Nobody from another session has recomputed anything here.

**The step this tests.** The neutron star test rests on one physical step, which the ledger had only in the proposer's words: [a heavy star would show that lowering the strange quark mass gives a lower limit and more black holes](r-smolin-heavy-pulsar-1997.md), and [the strange quark mass can be varied to raise and lower that limit](r-smolin-mass-limit-2006.md). No source opened varies the strange quark mass. This calculation does, inside one published model.

**The model.** [Thorsson, Prakash and Lattimer (1994)](r-thorsson-kaon-condensate-masses.md) describe kaons and nucleons with a chiral Lagrangian at lowest order, a parametrised nuclear force, electrons and muons in equilibrium and the equations of relativistic stellar structure. It was chosen because its authors are not the proposer, its formulas are complete in the source and it publishes tables against which a reimplementation can be tested. It is not independent of the line of work the proposal used.

**The one new ingredient.** [In the model the square of the kaon mass and three coefficients for baryon masses each enter multiplied by the strange quark mass](r-thorsson-kaon-model-thresholds.md). Scaling the strange quark mass by a factor scales those four numbers by it. The nuclear force, the pion decay constant and the nucleon mass are held fixed. This rule is this project's reading of the paper's formulas. The paper never varies the strange quark mass. One of the three couplings is not fixed by the model. Its authors bracket it, and the ledger calls their lowest value the weakest coupling and the next one the stronger.

**Two families of stars.** Where the pressure would fall with density the paper holds it constant between two densities, and this calculation does the same. The stars then come in two families. In the first the heaviest star sits at the pressure where the condensate sets in. Here that is the onset family. In the second the star has a large condensed core. Here that is the dense family. The highest mass is the larger of the two family maxima. The paper's tables list one star per case and do not say which family it belongs to. [Its central density does](r-thorsson-kaon-other-forms.md): above about 12 times nuclear density for five of the eight cases used here and near 5 to 7 for the other three. Reading the first as the dense family is this project's reading.

**Benchmark.** The reimplementation was tested against the paper's tables before anything was varied. Each published star is compared with the family its central density points to.

| Quantity | Published | Here |
|---|---|---|
| Nine threshold densities, in units of nuclear density | 2.30 to 4.95 | each within 0.006 |
| The first threshold with electrons only | 3.90 | 3.895 |
| Region of constant pressure, one case | 2.26 to 5.47 | 2.26 to 5.48 |
| Highest mass without a condensate, two stiffnesses | 1.723, 1.937 | 1.739, 1.949 |
| Weakest coupling, form u, 180 and 240 MeV | 1.428, 1.752 | 1.441, 1.764 |
| Weakest coupling, form 2u²/(1+u) | 1.418, 1.741 | 1.431, 1.753 |
| Weakest coupling, form √u | 1.448, 1.782 | 1.461, 1.790 |
| Stronger coupling, form u | 1.441, 1.576 | 1.456, 1.589 |

All ten masses come out high, by 0.008 to 0.016 solar masses. The cause is not identified. The first version of this entry blamed the low-density part of the star, where the paper uses two published equations of state and this calculation a power law. The critic changed the exponent of that power law and the masses moved by 0.0003 or less, so that is not the cause. The critic also digitised two of the paper's figures and found the offset is not uniform along the sequence of stars: near zero for light stars and largest, 0.033, at the point where the condensate enters. The author did not repeat the digitising. An offset that is the same in two rows cancels in their difference, and one that is not does not, so differences smaller than about 0.01 between families should not be leaned on. [The published values for the form u are in one record](r-thorsson-kaon-benchmark-masses.md) and [those for the other two forms in another](r-thorsson-kaon-other-forms.md).

**Result one: the threshold.** In all nine published cases a lighter strange quark lowers the density at which kaons first appear.

| Strange quark mass | Change in threshold density |
|---|---|
| 10% lighter | -2.7 to -5.5% |
| 10% heavier | +2.3 to +5.2% |
| halved | -19 to -32% |

The threshold moves by a quarter to a half of the fractional change in the strange quark mass: 0.25 to 0.54 across the nine cases. The direction is not a numerical accident. In the model's condition for the threshold, one side holds the kaon mass and the attraction tied to the strangeness of the proton and is proportional to the strange quark mass. The other side does not contain it.

The threshold does not rise without limit. As the strange quark is made very heavy it levels off at 11.1, 5.3 and 3.45 times nuclear density for the three couplings. At the weakest coupling it passes the centre of the heaviest star without a condensate only when the strange quark is 3.8 times heavier than now for the stiff force and 8.2 times for the softer one. At the stronger coupling it never gets there. So inside this model no change of the strange quark mass near its present value switches the condensate off, and at the stronger coupling none does at all.

This threshold is where kaons would first appear if the transition were smooth. Where the pressure is held constant, the density at which stars first meet condensed matter is the start of that region, and it behaves differently. At the weakest coupling it falls with a lighter strange quark, like the threshold. At the stronger coupling it rises: 2.20, 2.26 and 2.29 times nuclear density for a strange quark 10% heavier, as now and 10% lighter at the stiff force, and 1.40, 1.54 and 1.66 at the softer one. So "kaons appear sooner with a lighter strange quark" is true of the threshold in nine cases of nine and false of what stars see in the two cases at the stronger coupling.

**Result two: the highest mass for a change of 10%.** Solar masses, for the eight published cases at the two stiffer forces.

| Stiffness, form, coupling | 10% lighter | Present | 10% heavier | Change when lighter | Change when heavier | What carries the limit at present |
|---|---|---|---|---|---|---|
| 180 MeV, u, weakest | 1.450 | 1.447 | 1.478 | +0.003 | +0.031 | onset family, 0.006 above the dense one |
| 240 MeV, u, weakest | 1.731 | 1.764 | 1.792 | -0.033 | +0.028 | one family, no region of constant pressure |
| 180 MeV, 2u²/(1+u), weakest | 1.440 | 1.464 | 1.494 | -0.024 | +0.030 | onset family, 0.034 above the dense one |
| 240 MeV, 2u²/(1+u), weakest | 1.714 | 1.753 | 1.785 | -0.039 | +0.032 | onset family |
| 180 MeV, √u, weakest | 1.468 | 1.461 | 1.480 | +0.007 | +0.019 | dense family, 0.006 above the onset one |
| 240 MeV, √u, weakest | 1.767 | 1.790 | 1.809 | -0.023 | +0.019 | one family, no region of constant pressure |
| 180 MeV, u, stronger | 1.461 | 1.456 | 1.453 | +0.005 | -0.003 | dense family |
| 240 MeV, u, stronger | 1.604 | 1.589 | 1.577 | +0.015 | -0.013 | dense family |

A 10% lighter strange quark lowers the limit in four cases and raises it in four. A 10% heavier one raises it in six and lowers it in two. No change is larger than 0.039.

The pattern behind the signs is the family, and it holds without exception in these runs. The maximum of the dense family rises when the strange quark is made lighter, in all five cases that have one. The maximum of the onset family falls when the strange quark is made lighter, in all four cases at the weakest coupling that have one, and so does the limit in the two cases with a single family, where the centre of the heaviest star lies not far above the threshold. The reason offered here is an interpretation and was not tested separately: a star near the onset is heaviest just before the condensate softens it, so it follows the onset, while every term through which a large condensed core lowers the pressure is proportional to the strange quark mass, so a lighter strange quark softens such a core less.

Which family carries the limit is therefore what decides the sign, and that is the least secure thing in the calculation. In the three cases at 180 MeV and the weakest coupling the limit switches family inside the 10% step, and in two of them the families lie within 0.01 of each other at present. In the first row the limit is carried by the onset family at present and by the dense family once the strange quark is 2% lighter. With smaller steps that row reads -0.0035 for 1% lighter, -0.0045 for 2%, -0.0016 for 5% and +0.003 for 10%. The limit there has a kink where the families cross, between 1 and 2% below the present mass, and rises on both sides of it. And the paper's own table lists, for that row, a star of the dense family at 1.428, while the critic's reading of the paper's figure puts the paper's two families level to within 0.002. The ordering of the families in that row is inside the benchmark offset.

**Result three: a wide range.** For the form u the limit was computed from 0.3 to 2.0 times the present strange quark mass in steps of 0.1, stopping where the paper's own rule calls the solution unrealistic (the region of constant pressure starts below nuclear density) or the construction fails.

| Stiffness, coupling | Lowest limit at | How far below the present value | Halved | Scanned up to |
|---|---|---|---|---|
| 180 MeV, weakest | 1.0 times the present mass | 0.000 | +0.050 | 2.0 |
| 240 MeV, weakest | 0.7 | 0.060 | -0.050 | 2.0 |
| 180 MeV, stronger | 1.2 | 0.004 | +0.051 | 1.3 |
| 240 MeV, stronger | 1.6 | 0.044 | +0.093 | 1.8 |

In none of the four cases is the limit monotonic. Each line falls to a lowest point and rises again. That point lies below the present strange quark mass in one case, at it to the resolution of the scan in one and above it in two. No step of a tenth of the present mass moves the limit by more than 0.033. Over the whole range the limit moves by 0.10 to 0.20, against the 0.19 to 0.36 by which the limit without any condensate lies above the present one. So the limit is a slow ramp in the strange quark mass and nowhere a switch.

A lowest limit is where this one route gives the most black holes. A proposal that the present value is a local optimum predicts that the lowest point sits at the present mass. It does in one case of four to the resolution of the scan, and in a second the present value is within 0.004 of the lowest.

**Result four: where the coupling may sit.** The sign follows the coupling, and the model's authors could only bracket it. [A lattice calculation of the nucleon's strangeness content](r-alexandrou-strange-sigma-term.md), put into the model's own relation, gives a value about a quarter of the way from the weakest to the stronger. This mapping is the project's reading, and only the abstract of the lattice paper was opened. At that value the limit for the form u reads 1.429, 1.416 and 1.404 at 180 MeV for a strange quark 10% lighter, as now and 10% heavier, and 1.645, 1.658 and 1.688 at 240 MeV. A lighter strange quark raises the limit by 0.013 in the first and lowers it by 0.013 in the second. Pinning the coupling does not settle the sign. The stiffness then decides it. A later abstract from the same group gives a lower and much less precise value for the strangeness content, whose range runs from near the weakest coupling up to the value used here. It was opened as a listing only and is not an input of the calculation. It moves the likely coupling toward the weakest rows of the table above, where the signs are also mixed.

**What follows, as an inference of this project.** All of it inside this one model.

1. The first half of the proposer's step holds in direction and holds weakly. A lighter strange quark lowers the threshold for kaons, by 2.7 to 5.5% for a 10% change, in nine cases of nine.
2. The second half, that a lighter strange quark gives a lower limit, has no fixed sign in the model. It holds in four of eight published cases for a 10% step. It holds where stars near the onset carry the limit and fails where stars with a large condensed core do. The earlier wording, that the step "does not hold as stated", claimed more than the calculation shows and is withdrawn.
3. The proposer's picture of a critical value, with a limit near 1.5 on one side and above 2 on the other, is not what the model gives. The limit changes gradually over a factor of several in the strange quark mass. An earlier version of this entry said that a lighter strange quark would lower the limit by 0.2 to 0.4 if the threshold lay within a few percent of the central density of the heaviest star. That was wrong and is withdrawn: near its maximum the mass of a star hardly depends on its central density, so a condensate that just reaches the centre costs almost nothing, and the cost grows smoothly from there.
4. The model does not decide whether the present strange quark mass is a local optimum for black holes through this route. Read for the proposal: the threshold moves the way it needs in every case, a heavier strange quark raises the limit in six of eight cases, and in two of the four cases scanned the present value is at the lowest point or within 0.004 of it. Read against it: in one case a lighter strange quark lowers the limit steadily down to 0.7 times the present mass, in another a heavier one lowers it up to 1.6 times, and both are changes that would add black holes.

**Which form of the proposal this bears on.** [The 1997 statement](r-smolin-heavy-pulsar-1997.md) speaks of a critical value and of a decrease in the strange quark mass giving a lower limit, without saying how small a change. [The later general statement](r-smolin-master-prediction.md) is about small changes. The 10% results bear on the second and the wide scan on the first. Neither result supports or refutes either form.

**For the neutron star test.** The measured heavy stars contradict the limit the proposal stated. Whether they count against a local maximum depends on what a change in the strange quark mass would do to the limit, and this model leaves that open in sign.

The mirror case, by the symmetry test of `docs/evidence.md`. Had the measured limit turned out near 1.6, the same result would have kept it from counting for the proposal: a model in which the sign of the response is undecided cannot turn a measured limit into evidence about a local maximum, whichever value the limit has. And had this calculation come out with a lighter strange quark lowering the limit in all eight cases, it would have been reported as support for the proposer's step with the same caveats that follow.

**Modelling choices.**

- The scaling rule. At the weakest coupling it is the whole of what the model says. At the stronger coupling the model's own formula also moves the nucleon mass with the strange quark mass, by 17.6 MeV for a 10% change, and the main rows hold it fixed. With that formula applied the stronger-coupling rows read 1.481, 1.456 and 1.433 at 180 MeV and 1.625, 1.589 and 1.557 at 240 MeV. The signs stay and the changes grow to as much as 0.036. The critic notes that a third convention, which measures star masses against a scale set by the nucleon mass, reverses the sign of those two rows. That was not run here. Comparing masses in solar units between worlds with different nucleon masses is a convention, and at the stronger coupling the sign depends on it.
- The nuclear force is held fixed. In nature a different strange quark mass would change it a little.
- Three forms of the symmetry energy and two stiffnesses are used at the weakest coupling. The stronger coupling has published masses only for the form u. The softest of the paper's three forces, 120 MeV, is left out: the paper itself rules it out with a condensate, and a scratch run did not reproduce two of its three published masses.
- The highest mass is taken over all central pressures and both families.
- Where the pressure would fall with density it is held constant between two densities, as in the paper. [A 1999 paper argues that this construction is wrong for matter with two conserved charges and that the correct one has no region of constant pressure](r-glendenning-first-order-kaon.md). The two families of stars exist only because of that region. With the other construction the question of which family carries the limit does not arise. [That calculation was then done, in bulk](c-kaon-gibbs-strange-quark-mass-limit.md). There the limit rises with a lighter strange quark in all eight cases that could be computed. But it needs a state that [a published analysis of this model](r-kubis-gibbs-not-possible-chiral.md) does not admit, and that analysis finds the model's kaon phase unstable at every coupling. That objection falls on this entry as well: the stars with a condensate computed here may not be equilibrium states of the model, and the four cases that go the proposer's way are no more secure than the four that go against. [A third calculation](c-kaon-meson-exchange-strange-quark-mass-limit.md) was made in a model where the transition is on firmer ground.

**What the result does not show.**

- Anything about real stars directly. Every star with a condensate in these tables is lighter than 1.8 solar masses, below the 1.937 ± 0.014 [measured by radio timing](c-pulsar-masses-against-limits.md). So the model as tabulated is itself excluded as a description of nature. It is used here for the direction and size of a dependence, and it turns out not to fix the direction.
- What a stiffer nuclear force would give. A scratch attempt to refit the force for higher stiffness produced stars that got lighter as the force got stiffer, which is unphysical, and was dropped.
- Higher orders of the chiral expansion and correlations, which [a later paper](r-pandharipande-kaon-threshold.md) says raise the threshold.
- Hyperons. The coefficients scaled here are also the mass differences of particles that contain strange quarks and can appear in dense matter, which softens a star by another route. The critic estimates that such particles would appear at 1.9 to 2.9 times nuclear density in this model's matter and that these densities move with the strange quark mass. Their effect on the limit was not modelled by anyone.
- Any other effect of the strange quark mass on the number of black holes.
- The erratum to the 1994 paper, which was not opened.

Nobody independent has recomputed this. It was written in one session and rewritten in its continuation.
