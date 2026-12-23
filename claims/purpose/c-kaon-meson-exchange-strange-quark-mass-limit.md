---
id: c-kaon-meson-exchange-strange-quark-mass-limit
kind: computed
question: q-purpose-optimal-blackholes
statement: "In the kaon condensation model of Glendenning and Schaffner-Bielich (1999), where a mixed phase under Gibbs conditions exists and which this calculation rebuilds and matches to the paper's numbers, a 10% lighter strange quark lowers the highest neutron star mass in all 22 combinations of eleven cases and two rules for how the strange quark mass enters, by 0.001 to 0.10 solar masses, and a 10% heavier one raises it in all 22. With each piece of matter neutral by itself the sign is the same in 11 of 12. Under a third, stronger rule it is mixed. The rules are this project's, not the paper's."
calc:
  script: calc/kaon_condensate_meson_exchange.py
  key: falls_when_lighter_cases_mass_and_sigma_rules
  value: 22
  rel_tol: 0.02
depends_on:
- r-glendenning-kaon-model-inputs
- r-glendenning-kaon-benchmarks
- r-glendenning-first-order-kaon
- r-kubis-gibbs-not-possible-chiral
- r-alexandrou-strange-sigma-term
created:
  session: 20261223-116603
  by: founder
  date: '2026-12-23'
checks: []
---
Run `python3 calc/kaon_condensate_meson_exchange.py`. It takes about twenty seconds.

![Left: in a model of neutron stars with a kaon condensate the highest star mass rises steadily with the strange quark mass, for two nucleon parts and two rules. Right: a strange quark 10 percent lighter lowers the highest mass in every case under the two main rules and in nine of eleven under a third.](../../docs/examples/kaon-meson-exchange-strange-quark.svg)

**Why this entry exists.** The neutron star test of the proposal rests on one step that only the proposer had stated: [lower the strange quark mass and the highest neutron star mass falls](r-smolin-mass-limit-2006.md). This project computed that step twice in a model from 1994 and got no usable answer. [With the construction of the 1994 paper the sign was mixed](c-kaon-strange-quark-mass-limit.md). [With Gibbs conditions the sign was the opposite of the proposer's](c-kaon-gibbs-strange-quark-mass-limit.md), but [a published analysis finds that in that model no mixed phase exists under Gibbs conditions and that its kaon-condensed phase is unstable](r-kubis-gibbs-not-possible-chiral.md), so neither calculation describes an equilibrium on firm ground. The same analysis says that in the model of this entry the Gibbs construction can be made, and [the model's authors carried it out](r-glendenning-first-order-kaon.md). So this is the model in which the question can be asked properly.

**The model.** Nucleons and kaons both interact by exchanging a scalar meson and two vector mesons, in the mean-field approximation. [The nucleon part is fixed by five properties of nuclear matter and the kaon's vector couplings by a counting rule](r-glendenning-kaon-model-inputs.md). One number is left free, the depth of the potential a kaon feels in nuclear matter, which fixes the kaon's scalar coupling. The paper runs depths from 80 to 150 MeV. A second nucleon part, stiffer, is added here because the paper's own cannot carry [the heaviest stars that have been weighed](c-pulsar-masses-against-limits.md): compression modulus 300 MeV and effective mass 0.70 in place of 240 and 0.78. That choice is this project's. The masses of the kaon and the nucleon are not given in the paper and standard values are used.

**The rebuilt model against the paper.** [The paper prints these numbers](r-glendenning-kaon-benchmarks.md). Nothing in the script was tuned to them.

| Potential, MeV | Density where the kaon phase appears, paper | This script | Order found |
|---|---|---|---|
| −80 | 4.5 | 4.50 | second |
| −90 | 4.2 | 4.17 | first |
| −100 | 3.8 | 3.81 | first |
| −110 | 3.4 | 3.39 | first |
| −120 | 2.9 | 2.92 | first |
| −130 | 2.4 | 2.40 | first |
| −140 | 1.8 | 1.83 | first |
| −150 | 1.2 | 1.22 | first |

Densities are in units of the saturation density. The largest gap is 0.03. One difference in kind: at −90 MeV the paper calls the transition second order and the script finds a first-order one with a mixed phase only 0.22 saturation densities wide. For −120 MeV the paper gives energy densities of 460 and 1140 MeV per cubic fm for the two phases where the mixed phase starts and the script gives 458 and 1141. The paper's star of highest mass at −120 MeV has 1.555 solar masses and the script's has 1.556. The paper says the mixed phase reaches the centre of that star, and in the script the centre is mixed with 52 percent of the volume in the kaon phase.

**Tests the script runs on itself.**

| Test | Result |
|---|---|
| The fitted nucleon part must return the five properties it was fitted to | it does, for both nucleon parts |
| Along each table the pressure must change with the baryon chemical potential at a rate equal to the baryon density | holds within 0.02 percent |
| The energy density from the thermodynamic identity must equal the model's own sum of field, particle and kaon energies | agrees to 4e-11 |
| Along the mixed phase its pressure must not be below that of neutral matter without kaons at the same baryon chemical potential | never below, in the 6 main cases that have a mixed phase. The smallest margin is 0.0063 MeV per cubic fm, at the first point after the start |
| The same against neutral matter with kaons in one phase | never below, in the same 6 cases. The margin goes to zero where the mixed phase ends, as it must |
| The heaviest star must lie inside the computed table | holds in all 163 runs |
| Two runs must give the same output | they do |

The fourth and fifth tests are the comparison the paper itself describes: take the solution with the highest pressure. Two tables end early, at the deepest potential of each nucleon part, because the effective mass of the nucleon reaches zero there. The heaviest stars of those two cases lie below that point, with effective masses at the centre of 0.04 and 0.06 nucleon masses. Results from those two cases stand on the edge of what the model can describe.

**How the strange quark mass enters. This part is the project's and not the paper's.** The model has no strange quark mass in it. Three rules were run side by side. In all three the square of the kaon mass goes in proportion to the strange quark mass, as in the two earlier calculations. They differ in the kaon's coupling to the scalar meson.

- *Mass.* The coupling stays as it is. This fits the picture of the paper, where the kaon's couplings are counted from its light quark.
- *Sigma.* The coupling goes in proportion to the kaon mass. Then the square of the kaon's whole effective mass goes in proportion to the strange quark mass at a given scalar field. That is how the strange quark mass enters the chiral model of the two earlier calculations, so this rule carries that model's scaling over.
- *Strong.* The coupling goes in proportion to the strange quark mass. Nothing argues for this. It is run as an outer case.

The vector couplings are never changed. In a further variant the nucleon mass moves too, by [the part of it that comes from the strange quark](r-alexandrou-strange-sigma-term.md).

**Result 1. With a mixed phase under Gibbs conditions, a lighter strange quark lowers the limit under both main rules in every case.** Highest mass in solar masses at the present strange quark mass, and its change when the strange quark is 10% lighter under each rule. The last column is the change for a 10% heavier strange quark under the sigma rule.

| Nucleon part | Depth, MeV | Order | Kaon phase appears at | Highest mass | Lighter, mass | Lighter, sigma | Lighter, strong | Heavier, sigma |
|---|---|---|---|---|---|---|---|---|
| paper's | 60 | second | 5.27 | 1.982 | −0.0233 | −0.0214 | −0.0197 | +0.0147 |
| paper's | 80 | second | 4.50 | 1.913 | −0.0452 | −0.0357 | −0.0271 | +0.0274 |
| paper's | 100 | first | 3.81 | 1.788 | −0.0760 | −0.0508 | −0.0283 | +0.0414 |
| paper's | 120 | first | 2.92 | 1.556 | −0.0972 | −0.0621 | −0.0049 | +0.0530 |
| paper's | 140 | first | 1.83 | 1.379 | −0.0186 | −0.0010 | +0.0184 | +0.0025 |
| stiffer | 60 | second | 4.45 | 2.337 | −0.0191 | −0.0205 | −0.0219 | +0.0129 |
| stiffer | 80 | second | 3.92 | 2.292 | −0.0355 | −0.0339 | −0.0324 | +0.0245 |
| stiffer | 100 | second | 3.45 | 2.210 | −0.0576 | −0.0485 | −0.0401 | +0.0382 |
| stiffer | 120 | first | 3.04 | 2.078 | −0.0801 | −0.0590 | −0.0393 | +0.0519 |
| stiffer | 140 | first | 2.57 | 1.905 | −0.0626 | −0.0391 | −0.0152 | +0.0456 |
| stiffer | 160 | first | 2.00 | 1.772 | −0.0348 | −0.0149 | +0.0059 | +0.0175 |

Under the mass rule the limit falls by 0.019 to 0.097 and under the sigma rule by 0.001 to 0.062. A heavier strange quark raises it in all 22. Under the strong rule the limit falls in 9 of 11 cases and rises in the two with the deepest potentials, and a heavier strange quark raises it in 8 and lowers it in 3. The smallest responses, under every rule, are at the deepest potential of each nucleon part, the two cases at the edge of the model.

**Result 2. The other way of building the transition gives the same sign.** In the six cases that have a mixed phase, the transition was also built with each piece of matter neutral by itself. In four of them that gives a step in density at constant pressure, the Maxwell construction. In the other two the kaons then come in without a step.

| Nucleon part | Depth, MeV | Transition | Highest mass | With Gibbs conditions | Lighter, mass | Lighter, sigma |
|---|---|---|---|---|---|---|
| paper's | 100 | no step | 1.788 | 1.788 | −0.0751 | −0.0506 |
| paper's | 120 | a step from 3.28 to 4.38 | 1.596 | 1.556 | −0.1054 | −0.0604 |
| paper's | 140 | a step from 2.59 to 4.70 | 1.364 | 1.379 | −0.0227 | +0.0007 |
| stiffer | 120 | no step | 2.078 | 2.078 | −0.0800 | −0.0590 |
| stiffer | 140 | a step from 2.70 to 2.97 | 1.905 | 1.905 | −0.0630 | −0.0396 |
| stiffer | 160 | a step from 2.32 to 3.17 | 1.769 | 1.772 | −0.0370 | −0.0153 |

A 10% lighter strange quark lowers the limit in 11 of these 12 and raises it by 0.0007 in one, the deepest potential of the paper's nucleon part under the sigma rule. A heavier one raises it in all 12. In the 1994 model the sign changed with the construction. Here it does not. [Two later studies of the mixed phase with its electric and surface energies](r-norsen-reddy-finite-size-mixed-phase.md) [put real matter between the two constructions](r-maruyama-maxwell-effectively-justified.md), and one of them finds a shift of about 0.1 solar masses in this same model. That is as large as the changes found here, but it is a shift of the limit itself. Since both ends give the same sign and nearly the same size, what lies between is unlikely to reverse it. That last sentence is an inference and was not computed.

**Result 3. Moving the nucleon mass as well does not change the sign.**

| Nucleon part | Depth, MeV | Lighter, mass | With nucleon mass | Lighter, sigma | With nucleon mass |
|---|---|---|---|---|---|
| paper's | 120 | −0.0972 | −0.0843 | −0.0621 | −0.0413 |
| stiffer | 120 | −0.0801 | −0.0612 | −0.0590 | −0.0401 |
| stiffer | 140 | −0.0626 | −0.0468 | −0.0391 | −0.0226 |

A lighter nucleon raises the limit, as in the earlier calculations, and takes about 0.02 off the fall.

**Result 4. Over a wide range the limit rises steadily with the strange quark mass.** Highest mass for a potential 120 MeV deep, with the strange quark at 0.5 to 2.0 times its present mass.

| Nucleon part | Rule | 0.5 | 0.7 | 0.9 | 1.0 | 1.1 | 1.3 | 1.5 | 2.0 |
|---|---|---|---|---|---|---|---|---|---|
| paper's | mass | 1.377 | 1.398 | 1.459 | 1.556 | 1.659 | 1.803 | 1.893 | 1.994 |
| paper's | sigma | 1.434 | 1.451 | 1.494 | 1.556 | 1.609 | 1.694 | 1.758 | 1.864 |
| stiffer | mass | 1.767 | 1.854 | 1.998 | 2.078 | 2.146 | 2.243 | 2.301 | 2.358 |
| stiffer | sigma | 1.821 | 1.904 | 2.019 | 2.078 | 2.130 | 2.210 | 2.265 | 2.336 |

Every step to a heavier strange quark raises the limit, in all four rows. At twice the present mass it is close to the value without kaons, 2.018 for the paper's nucleon part and 2.363 for the stiffer one. The present strange quark mass sits on the steep part of each curve. It is not at a lowest point and not on a flat stretch.

**Result 5. If the potential is shallow, kaons are absent from the heaviest star and small changes do nothing.** Without kaons the heaviest star has a central density of 7.08 saturation densities with the paper's nucleon part and 5.64 with the stiffer one. Sigma rule.

| Nucleon part | Depth, MeV | Kaons appear at | Centre of the heaviest star without kaons | 10% lighter | 30% lighter | Half |
|---|---|---|---|---|---|---|
| paper's | 0 | 8.40 | 7.08 | 0 | −0.0025 | −0.0432 |
| paper's | 20 | 7.23 | 7.08 | −0.0009 | −0.0194 | −0.0928 |
| paper's | 40 | 6.18 | 7.08 | −0.0094 | −0.0532 | −0.1631 |
| stiffer | 0 | 6.33 | 5.64 | 0 | −0.0067 | −0.0675 |
| stiffer | 20 | 5.66 | 5.64 | −0.0014 | −0.0258 | −0.1188 |
| stiffer | 40 | 5.03 | 5.64 | −0.0095 | −0.0582 | −0.1848 |

At depths of 0 and 20 MeV the kaons would appear only beyond the centre of the heaviest star. A 10% lighter strange quark then changes the limit by 0.0014 or less. One that is 30% lighter lowers it by 0.003 to 0.026 and one of half the present mass by 0.04 to 0.12. There is no critical value: the fall sets in gradually. So in this model everything turns on one number, the depth of the kaon potential in nuclear matter. Results 1 to 4 hold where it is 40 MeV or more.

**What follows by inference, labelled as this project's reading.**

1. In this model, wherever kaons are present in the heaviest stars, the proposer's step holds in sign: a lighter strange quark means a lower limit. It holds under both ways of building the transition and under the two rules that have an argument behind them.
2. The size is 0.02 to 0.10 solar masses for a change of a tenth under the mass rule and 0.001 to 0.06 under the sigma rule. In the five cases whose limit is not below the 1.937 that [radio timing has measured](c-pulsar-masses-against-limits.md), the fall is 0.019 to 0.080 under the mass rule and 0.021 to 0.059 under the sigma rule.
3. The step holding is not good news for a local maximum. The proposal says small changes leave the number of black holes unchanged or lower it. If a lighter strange quark lowers the limit, and a lower limit means more black holes as the proposer argues, then the present strange quark mass is not at a maximum in this direction. In this model the limit keeps falling all the way down to half the present mass. The proposer's later form of the prediction, that kaons do condense and the limit is near 2, does not escape this: with kaons present and a limit near 2, the limit could still be lowered. How much such a lowering is worth in black holes is reckoned in [the fourth calculation](c-hyperon-strange-quark-mass-limit.md). The answer there is a range, from nothing to about a tenth for a strange quark lighter by a tenth, and turns on how many neutron stars come close to the limit.
4. The way out, inside this model, is a shallow kaon potential. Then kaons are absent from the heaviest stars, small changes of the strange quark mass do nothing, and the neutron star masses say nothing against a local maximum. So inside this model the question of whether the heavy stars count against the proposal comes down to a quantity of nuclear physics that can be measured: how deep the potential is that a kaon feels in nuclear matter. [Analyses of kaonic atoms give 85 or 180 MeV](r-cieply-kaon-potential-depth.md), both deeper than the 40 MeV from which this model has kaons in its heaviest stars. That is not the end of it, because this model leaves hyperons out. [A review reports](r-gal-review-strangeness-neutron-stars.md) that with hyperons in the matter the kaons condense later and then matter little. [A fourth calculation](c-hyperon-strange-quark-mass-limit.md) therefore asks the same question of hyperons and finds the same sign, with larger effects.
5. A lighter strange quark might cost black holes by some other route that this calculation does not contain. The proposer's own position is that it leaves stars and chemistry as they are.

**Mirror case.** Had the limit risen with a lighter strange quark here, the present mass would again not sit at a lowest point of the limit, and a heavier strange quark would be the change that gives more black holes. Either sign of a response that is not zero counts the same way. Only a flat response is what a local maximum predicts, and this model gives one only for a shallow potential. The earlier calculation that found the opposite sign is not set aside because of its sign. It is set aside because the phase it rests on is doubtful, for reasons given in that entry, and the four cases there that agreed with the proposer are set aside with it.

**What this does not show.**

- It does not show that kaons condense in neutron stars, nor how deep the kaon potential is at the densities of a neutron star core.
- It does not show what a lighter strange quark does to real neutron stars. It is one mean-field model. Hyperons are left out, as in the paper, and they too would get lighter with the strange quark. [The fourth calculation](c-hyperon-strange-quark-mass-limit.md) takes them up. A condensate of neutral kaons is left out, as in the paper.
- The rules for the strange quark mass are this project's. The paper's model has no strange quark mass in it. Under the strong rule the sign is mixed at the deepest potentials.
- The mixed phase is a bulk one. Coulomb and surface energies are left out. Only the two ends, bulk Gibbs and Maxwell, were computed.
- The paper's own nucleon part gives 2.018 solar masses without kaons and less with them, which is below stars that have been weighed once masses from companion modelling are counted. The stiffer nucleon part was this project's choice when the script was written. Its compression modulus of 300 MeV and effective mass of 0.70 turn out to be those of [a published set called GM1](r-knorren-hyperon-model-inputs.md), and the fourth calculation, which takes that set's printed constants, gets 2.362 solar masses without strangeness where this script gets 2.363.
- A lower limit means more black holes only on the proposer's reasoning, which [another calculation in this ledger puts numbers on](c-black-hole-gain-lower-limit.md). Whether anything else changes with the strange quark mass was not examined.
- No one outside this session has recomputed it. The match to the paper's numbers tests the model at the present strange quark mass. It does not test the rules.
