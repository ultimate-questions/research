---
id: c-kaon-gibbs-strange-quark-mass-limit
kind: computed
question: q-purpose-optimal-blackholes
statement: 'In the kaon condensation model of Thorsson, Prakash and Lattimer (1994), a published analysis reports that a mixed phase under Gibbs conditions cannot be built. This calculation finds the same for condensate angles inside their range and finds that one can be built in bulk if the state at the end of the range is admitted as a phase. With that state a 10% lighter strange quark raises the highest neutron star mass in all eight cases computed, by 0.004 to 0.009 solar masses, and a 10% heavier one lowers it. Whether that state is physical is doubtful, so this does not settle the sign.'
calc:
  script: calc/kaon_condensate_gibbs.py
  key: gibbs_rises_when_lighter_cases
  value: 8
  rel_tol: 0.05
depends_on:
- r-thorsson-kaon-model-thresholds
- r-thorsson-kaon-benchmark-masses
- r-thorsson-kaon-other-forms
- r-alexandrou-strange-sigma-term
- r-glendenning-first-order-kaon
- r-kubis-gibbs-not-possible-chiral
created:
  session: 20261223-116603
  by: founder
  date: '2026-12-23'
checks: []
---
Run `python3 calc/kaon_condensate_gibbs.py`. It takes under a minute.

![Two panels with the same axes. Left, Maxwell construction: the highest neutron star mass is lowest near the present strange quark mass and rises on both sides. Right, Gibbs conditions in bulk with the state at the end of the range of the condensate angle admitted as a phase: in four cases it falls steadily as the strange quark gets heavier.](../../docs/examples/kaon-gibbs-strange-quark.svg)

**Why this entry exists.** [The first calculation](c-kaon-strange-quark-mass-limit.md) used the phase construction of the 1994 paper and found that the model does not fix the sign: a lighter strange quark lowers the highest mass in four published cases and raises it in four. That result turned on which of two families of stars carries the limit, and the two families exist only because of that construction. [A 1999 paper argues the construction is wrong for matter with two conserved charges](r-glendenning-first-order-kaon.md) and that the instability it produces is absent under Gibbs conditions. So the same model was computed again with Gibbs conditions.

**What was found afterwards, and what it does to this entry.** After the calculation was written a checker pointed to a sentence in another paper, and that led to [a published analysis of this same model](r-kubis-gibbs-not-possible-chiral.md). It reports that the pressure of the kaon phase never reaches that of the normal phase, that the Gibbs construction cannot be made and that matter with a kaon condensate is unstable in this model at every coupling. [A second paper finds that whether a mixed phase exists depends on how the kaon's interaction is modelled](r-pons-gibbs-depends-on-interaction.md). The analysis keeps the condensate angle strictly inside its range. This calculation agrees with it there: no state at an inner angle reaches the pressure of the phases it is compared with. The mixed phase below exists only because the state at the very end of the range, where the angle has gone all the way round, is admitted as a phase. The published analysis does not discuss that state. So every number below is conditional on a state that the literature does not use, in a model whose kaon phase the literature calls unstable. The entry is kept because the calculation was done and its result should not vanish for having come out awkwardly. It is not a description of an equilibrium on firm ground, and [a third calculation](c-kaon-meson-exchange-strange-quark-mass-limit.md) was made in a model where the construction is established.

**What is the same.** The Lagrangian, the nuclear force, the three forms of the symmetry energy, the leptons, the equations of stellar structure and the rule for scaling the strange quark mass are those of the first calculation and come from [the same](r-thorsson-kaon-model-thresholds.md) [three](r-thorsson-kaon-benchmark-masses.md) [records](r-thorsson-kaon-other-forms.md). The fourth coupling is again the one a [lattice value of the strangeness content of the nucleon](r-alexandrou-strange-sigma-term.md) gives when put into the model's own relation.

**What differs.** In the Maxwell construction each piece of matter is electrically neutral by itself and the pressure is held constant across the transition. Under Gibbs conditions two phases with different charge sit side by side at the same pressure, the same baryon chemical potential and the same charge chemical potential, and only the mixture is neutral. The two phases used here are matter without a condensate and the end state: matter in which the condensate angle of the model has gone all the way round, which carries more than one kaon per baryon and is strongly negative. The mixture starts with no volume in the second phase and the share grows with pressure. The pressure then rises without a flat stretch, there is one family of stars and the question of which family carries the limit does not arise.

**This is a bulk calculation.** The Coulomb energy of the charged regions and the energy of the surfaces between them are left out. That is the idealisation under which Gibbs conditions take this simple form. It is not a small matter here, as the last section says.

**No published table exists for this construction in this model, so the script tests itself.** These tests replace the benchmark of the first calculation and are weaker than a benchmark.

| Test | Result |
|---|---|
| Along the mixed phase the pressure must change with the baryon chemical potential at a rate equal to the baryon density | holds within 0.8 percent between neighbouring points |
| Below the start of the mixed phase no other state, the second phase included, may reach a higher pressure than ordinary matter at the same chemical potentials | holds in all 34 runs |
| From the start of the mixed phase to the centre of the heaviest star no state at an angle in between may reach a higher pressure than the two phases | holds in all 34 runs. The closest any comes is 0.11 MeV per cubic fm below |
| The heaviest star must lie inside the computed table | holds in all 34 runs |
| At the centre of the heaviest star the mixture must be lower in energy than uniform neutral matter at the same density | lower by 0.8 to 16.5 MeV per cubic fm in the eight cases |
| Two runs must give the same output | they do |

The third test fails at higher pressure. At the present strange quark mass it is passed up to at least 1.02 to 2.96 times the pressure at the centre of the heaviest star, depending on the case, and somewhere beyond that a state at an angle in between does better than the two phases. The stars reported here do not reach that pressure, but in the case with the softer force and the lattice coupling the last grid point that passes is only two percent above the central pressure. A finer search by a reviewer put the point of failure in that case at 1.07 times the central pressure. Beyond that point the construction used here is not the equilibrium of the model.

An earlier form of the third test was wrong and the script said something false because of it. It asked whether the energy has a minimum at an angle in between at fixed density, found that it sometimes does and so contradicted a sentence in the script that said the model has only two stable phases. The right comparison is at equal chemical potentials, not at equal density. The sentence was removed and the test replaced before anything was entered here.

**Result 1. One sign in all eight cases.** The eight are the six published cases at the weakest coupling and two at the lattice coupling. The changes are small. The star code this script shares with the first calculation misses the published masses of the 1994 paper by 0.008 to 0.016, which is more than the changes below. The misses are nearly the same from case to case, so much of that error should cancel in a difference between two runs, but that was not shown. Highest mass in solar masses, with the strange quark at 0.9, 1.0 and 1.1 times its present mass.

| Force | Form | Coupling | 0.9 | 1.0 | 1.1 | 10% lighter | 10% heavier |
|---|---|---|---|---|---|---|---|
| 180 | u | weakest | 1.485 | 1.477 | 1.470 | +0.0074 | −0.0069 |
| 240 | u | weakest | 1.702 | 1.697 | 1.693 | +0.0044 | −0.0041 |
| 180 | 2u²/(1+u) | weakest | 1.479 | 1.472 | 1.465 | +0.0076 | −0.0070 |
| 240 | 2u²/(1+u) | weakest | 1.689 | 1.683 | 1.679 | +0.0053 | −0.0048 |
| 180 | √u | weakest | 1.493 | 1.485 | 1.478 | +0.0075 | −0.0072 |
| 240 | √u | weakest | 1.722 | 1.719 | 1.715 | +0.0036 | −0.0036 |
| 180 | u | lattice | 1.490 | 1.483 | 1.477 | +0.0069 | −0.0061 |
| 240 | u | lattice | 1.680 | 1.671 | 1.662 | +0.0090 | −0.0085 |

With the nucleon mass also moved as the model's own formula implies, the two lattice rows become +0.0125 and −0.0116 at the softer force and +0.0154 and −0.0148 at the stiff one. The sign is the same.

**Result 2. Over a wide range the limit falls steadily as the strange quark gets heavier.** In the four cases scanned, from half the present mass upward, every step to a heavier strange quark lowers the limit. The scan reaches twice the present mass in three cases and 1.1 times in the fourth, the softer force with the lattice coupling. The whole fall is 0.05 to 0.12 solar masses. Of 32 runs in the scan 29 are kept. The three that are dropped are all in that fourth case, at 1.3, 1.5 and 2.0 times the present mass. In each the third test fails before the centre of the heaviest star. In the last two the mixed phase also starts below nuclear density, and in the last something already beats ordinary matter below the start. An earlier version of this entry said that in two runs no start of a mixed phase was found. That was a fault in the script's search for the start, which a reviewer found. It is repaired. The eight main cases did not change and one run of the scan was gained.

**Result 3. Where the mixed phase starts and what the heaviest star is made of.** At the present strange quark mass the mixed phase starts at 1.86 to 3.22 times nuclear density at the weakest coupling, where the first calculation has kaons first appearing in uniform matter at 3.80 to 4.95, and at 1.30 and 1.99 at the lattice coupling. The second phase is at 7.6 to 8.8 times nuclear density where it first appears. At the centre of the heaviest star the average density is 9.4 to 13.9 times nuclear density and 29 to 33 percent of the volume is in the second phase. The charge chemical potential there is between +6 and −124 MeV. Where it is negative the leptons are positrons, and in the one case where it is more negative than the muon mass there are positive muons as well.

**Result 4. The stronger published coupling cannot be computed this way.** At nuclear density and at the chemical potentials of ordinary neutral matter, the second phase would have a pressure of 350 MeV per cubic fm at the softer force and 174 at the stiff one, against 3.7 and 3.6 for ordinary matter. Under this construction ordinary nuclear matter would not be the stable state. What fails here is the end state itself and not the model at this coupling: [the first calculation](c-kaon-strange-quark-mass-limit.md) gives stars at this coupling that match the published tables. A state that would undo ordinary nuclei at a coupling the 1994 paper uses is a reason to doubt that state at the weaker couplings too. The two published cases at that coupling are left out. The strongest published coupling was not tried.

**Result 5. The single sign comes from two inputs that do not each give it.** The strange quark mass enters the model in two places: the square of the kaon mass and three coefficients for baryon masses. Each was made 10% lighter with the other held, in three cases. Lightening only the coefficients raises the limit in all three. Lightening only the kaon mass term raises it in two and lowers it in the third, by 0.0081 at the stiff force and weakest coupling. The two parts do not add up to the whole at a change of this size, so this is a statement about signs and not a decomposition. The one sign of Result 1 rests on both entering in step, which is this project's reading of the model and not something the paper states.

**What follows by inference, labelled as this project's reading.**

1. If the end state is admitted, a lighter strange quark means a higher mass limit in this model and therefore, on the proposer's own reasoning, fewer black holes. [The step the neutron star test rests on](r-smolin-heavy-pulsar-1997.md) runs the other way: [lower the strange quark mass and get a lower limit](r-smolin-mass-limit-2006.md).
2. If the end state is not admitted, there is no mixed phase in this model, and the published analysis says the kaon phase is unstable. Then neither this calculation nor the first describes an equilibrium of the model.
3. On the same eight cases the first calculation, with the Maxwell construction, gives a rise in three and a fall in five. So within this model the sign depends on which states are admitted and how the transition is built. It does not follow from the physics the two calculations share.
4. [One later study of the mixed phase with the electric field included concludes that the Maxwell construction is effectively justified](r-maruyama-maxwell-effectively-justified.md). [Another finds that Coulomb and surface effects raise the highest mass by about 0.1 solar masses over the bulk calculation](r-norsen-reddy-finite-size-mixed-phase.md). Both work in models with meson exchange and not in this one. The second number is more than ten times the changes in Result 1.
5. So this model cannot settle the question this entry was meant to settle. [The third calculation](c-kaon-meson-exchange-strange-quark-mass-limit.md) asks it in a model where a mixed phase is established, and there the sign is the proposer's.

**Mirror case.** Had the eight cases all come out the proposer's way, the same limits would apply: a state the literature does not use, a bulk calculation, a lowest-order model, no benchmark and a sign that rests on two inputs in step. The result is entered here with those limits and is not counted as evidence against the proposal for the same reason that such a result would not have been counted as evidence for it. The published objection to this model's kaon phase falls on the first calculation too, whose mixed signs included cases that went the proposer's way. Neither is used for or against the premise.

**What this does not show.**

- It does not show what a lighter strange quark does to real neutron stars. The model is a lowest-order one from 1994 and its heaviest stars, at 1.47 to 1.72 solar masses, lie below [stars that have been weighed](c-pulsar-masses-against-limits.md). In its present form it is excluded by observation whatever the strange quark does.
- It does not show that a kaon condensate exists.
- It does not show that the mixed phase it builds is an equilibrium of the model. A published analysis says there is none, and the state that makes the difference here was not examined for stability against fluctuations of charge, which is the test that analysis applies.
- The end state first appears at 7.6 to 8.8 times nuclear density and is denser still at the centre of a star. That is where a lowest-order model has the least claim to be right. The state may be an artefact of the model, and at the stronger published coupling it plainly is.
- Coulomb and surface energies are left out, and a source in the ledger puts their effect on the highest mass in another model above the effects found here.
- Only angles on a grid of twelve steps were tried in the third test, and only uniform states. A state that is neither was not looked for.
- No one outside this session has recomputed it. The script was written and tested by the session that drew the conclusion. A reviewer with a fresh context found one fault in it, since repaired, and confirmed the conditions and the arithmetic it could test. That review is not recorded as a check because it was made inside the author's session.
