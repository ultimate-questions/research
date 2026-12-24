---
id: c-njl-vector-term-mass-limit
kind: computed
question: q-purpose-optimal-blackholes
statement: "In the three-flavour NJL model of Buballa's review (2005) with a repulsive vector term of 0.25 to 1 times the scalar coupling, joined to nucleon matter, a strange quark one tenth lighter lowers the highest star mass in 5 of 12 cases and leaves it unchanged in 7 with the nucleon mass fixed. With the nucleon mass following by the lattice averages of its strange content, the highest mass rises in 12 of 12 cases in solar masses but falls in 12 of 12 against the mass scale of stars, which moves with it. Every case reaches 1.937 solar masses. The three-flavour form of the term is this project's."
calc:
  script: calc/njl_vector_term_mass_limit.py
  key: cases_lighter_lowers
  value: 5
  rel_tol: 0.02
depends_on:
- r-buballa-njl-model-parameters
- r-buballa-njl-vector-term
- r-knorren-hyperon-model-inputs
- r-shanahan-hyperon-sigma-terms
- r-flag-2024-strange-sigma-term
- r-alexandrou-strange-sigma-term
- r-romani-2025-mass-bound
created: {session: 20261224-a33394, by: founder, date: 2026-12-24}
checks: []
---
Run `python3 calc/njl_vector_term_mass_limit.py`. It takes about half a minute.

![Four panels against the strength of the vector term, from zero to one times the scalar coupling, for two parameter sets of the quark model and two sets of nucleon couplings. Top left: the highest star mass rises from 1.90 to 2.09 solar masses without the term to the values for nucleons alone, 2.36 and 2.02, and every case with the term lies above the measured 1.937. Top right: with the nucleon mass held fixed, the change for a strange quark one tenth lighter goes from about minus 0.03 without the term to zero at full strength. Bottom left: with the nucleon mass following by 41 MeV, the change in solar masses is positive at every strength above zero. Bottom right: the same change measured against the mass scale of stars is negative at every strength.](../../docs/examples/njl-vector-term.svg)

**Why this entry exists.** The neutron star test of the proposal rests on one step that only the proposer had stated: [lower the strange quark mass and the highest neutron star mass falls](r-smolin-mass-limit-2006.md). [The sixth calculation](c-njl-strange-quark-mass-limit.md) tested the step in a quark model whose vacuum term is computed. It found the step at 4 of 4 pairs with the nucleon mass held fixed, and a sign that differs between pairs once the nucleon mass follows the strange quark mass by the lattice value of its strange content. But that model has no repulsion between quarks, [its source says a star well above two solar masses would put it in question](r-buballa-njl-hybrid-stars.md), and only one of its four pairs reached the measured 1.937. This entry adds the repulsion and asks the same question.

**The plan came first.** The test was planned in the log of session 20261224-e9c2cd, under Next, item 4, and that plan was committed (6c01dba) before any number with a vector term in three flavours was computed. It named the outcomes for a strange quark one tenth lighter: A, the highest mass falls. B, it does not change, because no stable star holds quark matter. C, it rises. It named four observables, the controls with their tolerances, a stopping rule and what each outcome would mean. The planner wrote down an expectation: B in some pairs with the nucleon mass fixed, and C where the nucleon mass follows. This session is by the same contributor in the same conversation as the planning session. It is not an independent test of the plan.

**The model.** [The review's vector term](r-buballa-njl-vector-term.md), written there for two flavours, is taken over all three: minus G_V times the square of the whole quark current. In mean field every quark chemical potential is lowered by twice G_V times the quark number density and the pressure gains G_V times that density squared. Electrons do not feel it. So matter with the term follows from the matter of the sixth calculation: at baryon density n the baryon chemical potential rises by 18 G_V n and the pressure and the energy density by 9 G_V n squared. The strengths are 0.25, 0.5 and 1 times the scalar coupling G of [the parameter set](r-buballa-njl-model-parameters.md). Everything else is the sixth calculation: the sets RKH and HK, nucleon matter with [the sets GM1 and GM3](r-knorren-hyperon-model-inputs.md), a Maxwell construction, no pairing of quarks, no hyperons, no crust.

**What is changed.** The strange quark mass of the Lagrangian, to 0.9 and 1.1 times its fitted value. The couplings, G_V among them, the cutoff and the light quark mass stay.

**Choices that are this project's.** The step from two flavours to three with one term for the whole current. A term that acts on each flavour by its own density is another possible form and was not run. The three strengths: 0.5 and 1 are the review's two-flavour cases, 0.25 is added. That G_V does not move with the strange quark mass. And, as before, the rule that moves the nucleon mass alone, to first order, with the nucleon couplings fixed.

**The controls. All six passed before the test was read.**

| Control | Printed | Here | Tolerance |
|---|---|---|---|
| Two flavours, set 2, constituent mass in MeV | 400 | 399.44 | 4 |
| Cube root of its condensate in MeV | -240.8 | -240.71 | 2 |
| Its bag constant in MeV per cubic fm | 141.4 | 141.23 | 5 |
| Massless quarks, no vector term: transition at, in MeV | 368.6 | 368.26 | 3 |
| Massless quarks, G_V equal to the scalar coupling: transition at, in MeV | 444.3 | 443.73 | 3 |
| The twelve masses of the sixth calculation with the term at zero | 12 | 12 of 12 to four decimals | exact |

The plan set the wider tolerances because the review prints that coupling to three digits. All five two-flavour numbers come out a little low, by 0.1 to 0.6, which is what a rounded coupling would do. One more printed number was not in the plan: the vacuum mass with massless quarks, 388.5 MeV, against 387.9 here. With G_V equal to the scalar coupling the mass falls to zero without a jump, as the review says, and up to that point the solution with a mass lies lower than massless quarks at the same chemical potential.

The review's statement that the quark masses at a given density do not depend on the vector term is what the table with the term is built from, so the table cannot test it. The test is separate: the equations are solved with the term in them, from a start 10 MeV away in the masses, at every twelfth row of the tables. Pressure, density and masses agree with the table to seven digits, and the slope of that pressure against the baryon chemical potential gives back the density to 0.00003.

**First observable. Where nucleons give way to quarks.** The heaviest star of nucleons has a central density of 0.863 per cubic fm with GM1 and 1.092 with GM3.

| G_V over G | RKH, GM1 | HK, GM1 | RKH, GM3 | HK, GM3 |
|---|---|---|---|---|
| 0 (sixth calculation) | 1350 MeV | 1256 | 1452 | 1413 |
| 0.25 | 1588 MeV, at 0.68 per cubic fm | 1500, at 0.62 | 1824, at 1.13, beyond | 1763, at 1.07 |
| 0.5 | 1904, at 0.89, beyond | 1802, at 0.82 | 2471, at 1.74, beyond | 2313, at 1.59, beyond |
| 1 | 3044, beyond | 2737, beyond | none in the table | 3687, beyond |

The entries are the baryon chemical potential of the transition and the density of nucleon matter there. "Beyond" means the transition lies above the centre of the heaviest star of nucleons, so no stable star holds quark matter. That is so in 1 of 4 pairs at 0.25, 3 of 4 at 0.5 and 4 of 4 at 1.

**Second observable. The highest mass, nucleon mass fixed.** In solar masses, at 0.9, 1 and 1.1 times the fitted strange quark mass.

| G_V over G | Pair | 0.9 | 1 | 1.1 | Change for lighter | Heaviest star at 1 |
|---|---|---|---|---|---|---|
| 0.25 | RKH, GM1 | 2.2926 | 2.3100 | 2.3217 | -0.0174 | nucleons about to form a quark core |
| 0.25 | HK, GM1 | 2.2403 | 2.2595 | 2.2702 | -0.0192 | quark core, which adds 0.001 |
| 0.25 | RKH, GM3 | 2.0161 | 2.0162 | 2.0162 | none | nucleons alone |
| 0.25 | HK, GM3 | 2.0138 | 2.0160 | 2.0162 | -0.0022 | nucleons about to form a quark core |
| 0.5 | RKH, GM1 | 2.3610 | 2.3611 | 2.3611 | -0.0001 | nucleons alone |
| 0.5 | HK, GM1 | 2.3549 | 2.3590 | 2.3607 | -0.0040 | nucleons about to form a quark core |
| 0.5 | RKH, GM3 | 2.0162 | 2.0162 | 2.0162 | none | nucleons alone |
| 0.5 | HK, GM3 | 2.0162 | 2.0162 | 2.0162 | none | nucleons alone |
| 1 | all four | as for nucleons alone | 2.3611 or 2.0162 | the same | none | nucleons alone |

Outcome A at 5 of 12 cases, B at 7, C at none. By strength: 3 and 1 at 0.25, 2 and 2 at 0.5, 0 and 4 at 1. One of the five is at the edge of the rule: the fall of 0.0001 at 0.5 with RKH and GM1, where the lighter strange quark brings the transition just inside the heaviest star. The rule counts a change above 0.00005, and the two numerical checks move no mass by more than 0.00004. Without the vector term the fall was 0.027 to 0.033 at 4 of 4.

**Third observable. The nucleon mass follows the strange quark mass.** The nucleon mass is moved by the nucleon's strange content times the relative change of the strange quark mass, at four values: 20.7 MeV ([one octet fit](r-shanahan-hyperon-sigma-terms.md)), 41.0 and 44.9 MeV ([the two lattice averages](r-flag-2024-strange-sigma-term.md)) and 45.6 MeV ([one lattice result](r-alexandrou-strange-sigma-term.md)). Counts are pairs out of four in which a lighter strange quark lowers the limit, leaves it or raises it.

| Strange content | G_V over G 0.25 | 0.5 | 1 |
|---|---|---|---|
| 20.7 MeV | 2 lower, 2 raise | 4 raise | 4 raise |
| 41.0 MeV | 4 raise, by 0.0001 to 0.010 | 4 raise, by 0.009 to 0.012 | 4 raise, by 0.010 to 0.012 |
| 44.9 MeV | 4 raise, by 0.002 to 0.011 | 4 raise, by 0.010 to 0.013 | 4 raise, by 0.011 to 0.013 |
| 45.6 MeV | 4 raise, by 0.002 to 0.011 | 4 raise, by 0.010 to 0.013 | 4 raise, by 0.011 to 0.013 |

At the two lattice averages the outcome is C at 12 of 12 cases. The smallest rise, 0.0001 at 41.0 MeV with RKH, GM1 and the weakest term, is again at the edge of the rule. At the same averages a strange quark one tenth heavier lowers the limit at 12 of 12, by 0.005 to 0.014 solar masses. For stars of nucleons alone the rule gives a rise of 0.012 (GM1) and 0.010 (GM3) for a lighter strange quark at 41.0 MeV, and that is the value the cases settle on as the vector term grows.

These are changes in solar masses of our world. An exploratory run below sets them against the mass scale of stars, which moves with the nucleon mass, and there the sign is the other way.

For comparison the script gives the same counts without the vector term, which are the sixth calculation's: 4 lower at 20.7 MeV, 3 lower and 1 raises at 41.0 and at 44.9, and 2 lower, 1 unchanged and 1 raises at 45.6.

**Fourth observable. The measured mass.** All 12 cases reach [1.937 solar masses](r-romani-2025-mass-bound.md): 2.26 to 2.36 with GM1 and 2.016 with GM3. That includes the four cases at 0.25 and 0.5 in which quark matter still sets the limit. So the measured mass does not by itself pick out the cases where the quark route is closed. The plan asked for this to be said either way.

**Added after the planned numbers were seen. Exploratory.**

- *Where the sign turns.* On a grid of strange contents from 0 to 80 MeV, the change for a lighter strange quark crosses zero at 40.8 MeV (RKH, GM1), 34.9 (HK, GM1) and 8.1 (HK, GM3) for the strength 0.25, and at 0.2 and 12.6 MeV for the two GM1 pairs at 0.5. In the other seven cases there is no crossing: the limit rises for a lighter strange quark at any strange content above zero. Without the vector term the crossings were at 27 to 61 MeV. So the vector term moves every crossing but one to lower values, and all of them lie below the lattice averages.
- *The limit set beside the mass scale of stars.* The third observable counts the limit in solar masses of our world. But a lighter nucleon does not only raise the limit. In the equations of a star, if everything with a dimension in the matter follows one mass, the highest mass goes as the inverse square of that mass, and the same holds for any mass that gravity and the nucleon mass set between them, such as the mass at which a core held up by its electrons gives way. That is an argument from the form of the equations. No source was opened for how the masses of collapsing cores follow the nucleon mass in detail, and the electron mass and the light quark masses do not follow. The script tests the part that is arithmetic: under a pure change of scale of nucleon matter the limit times the square of the nucleon mass is unchanged to six decimals. The rule of the third observable, which moves the nucleon mass and holds the couplings as printed, moves the limit by 0.55 (GM1) and 0.57 (GM3) of what a pure change of scale would give. So measured against the mass scale of stars the count turns round: at the two lattice averages a lighter strange quark lowers the limit in 12 of 12 cases, by 0.008 to 0.020 solar masses of our world, and a heavier one raises it in 12 of 12, by 0.008 to 0.016. Without the vector term it is 4 of 4 lower at 41.0 MeV, and 3 lower and 1 higher at 44.9. Under a pure change of scale the nucleon's share would be nil and the counts of the second observable would stand: 5 lower, 7 unchanged. Which of the three holds turns on how the couplings of nuclear matter follow the strange quark mass, which this calculation does not contain.
- *A strength from the literature.* The review's table of three-flavour sets lists a vector coupling of 1.1 times the scalar one for a third set, fitted to the vector mesons. The review does not print the form of that term and its paper was not opened, so the number cannot be mapped onto the term used here. Run as it stands with the two sets used here, it leaves stars of nucleons alone in 4 of 4 pairs.

**Tests of the arithmetic.** The script gives the same output on two runs. Half the spacing of the quark matter table moves no planned mass by more than 0.00004 solar masses, and a finer integration of the star moves none in the fifth decimal.

**Set beside published findings. None of these is a benchmark.**

- [The review says](r-buballa-njl-vector-term.md) that the repulsive vector term "disfavors the existence of bound quark matter" and weakens and finally removes the first-order transition of the model. Here it moves the transition from nucleons to quarks up by 240 to 370 MeV at the weakest strength and out of every star at the strongest. The direction agrees. The review computes no star with a vector term.
- [The sixth calculation](c-njl-strange-quark-mass-limit.md): outcome A at 4 of 4 with the nucleon mass fixed, and at the lattice averages 3 of 4 lower and 1 raises. Here, with the term, A survives at 5 of 12 with the nucleon mass fixed and, counted in solar masses, nowhere at the lattice averages.
- [The calculation with hyperons](c-hyperon-strange-quark-mass-limit.md) found a fall for a lighter strange quark at 8 of 8 cases with hyperon masses moved alone and at 7 of 8 with the nucleon mass moved as well. This entry has no hyperons. Where its quark route is closed, its answer is that of nucleons alone, which is the one case the hyperon calculation did not cover.

**What follows, and what is judgement.**

1. By arithmetic: with the nucleon mass held fixed, the proposer's step survives a vector term only where quark matter still sets the limit, 5 of 12 cases, and it shrinks from about 0.03 solar masses to at most 0.02 at the weakest term, 0.004 at the middle one and nothing at the strongest.
2. By arithmetic: with the nucleon mass following by either lattice average of its strange content, the limit counted in solar masses rises for a lighter strange quark at 12 of 12 cases and falls for a heavier one, by 0.005 to 0.014 solar masses for one tenth.
3. By arithmetic and one argument from the form of the star equations: the same change measured against the mass scale of stars is a fall at 12 of 12 cases under the rule used, and nothing beyond the second observable under a pure change of scale. The sign of the nucleon's share therefore depends on the yardstick and on how the couplings follow, and the calculation fixes neither.
4. Judgement: what bears on the number of black holes is the limit against the masses of the stars and cores that have to exceed it, so the reading of item 2 in plain solar masses should not be used for or against the proposal. The exploratory run was thought of after the planned numbers were seen, and the reading it replaces was the one the planner had expected. Both facts are reasons to hold it loosely. It applies in the same way to the runs with the nucleon mass moved in [the sixth calculation](c-njl-strange-quark-mass-limit.md) and in [the calculation with hyperons](c-hyperon-strange-quark-mass-limit.md), which were read in solar masses.
5. Judgement: what stands is the second observable. In this family of models a lighter strange quark lowers the limit wherever strange matter sets it, and does nothing through that route where a repulsion keeps quark matter out of the heaviest stars. With hyperons the same pattern was found in [the earlier calculation](c-hyperon-strange-quark-mass-limit.md): a fall wherever hyperons are plentiful. So the proposer's step holds where strange particles are in the heaviest stars, and where none is, the response is flat apart from the nucleon's own share, whose size and sign are not known. [Whether hyperons are present in the heaviest stars is open](r-gal-review-strangeness-neutron-stars.md), and so is the strength of the repulsion between quarks.
6. Judgement: for the question of a local optimum this cuts both ways and should be said both ways. A flat response is what a local optimum predicts, and the cases with the quark route closed give it, with the nucleon's share set aside. A fall is what the proposer's own test counts against the proposal, and the cases with strange matter in the heaviest stars give that. The calculation does not say which kind of world this is.

**The three symmetry tests.** Direction: falls, flat cases and rises come from one script that passed the same six controls, and the checks on the arithmetic take no account of which way a number points. The planned result matched the planner's expectation, which is a reason to look harder and not less hard: the two edge cases are named, the count at the weakest strength with the nucleon mass fixed goes against it and is reported, and the run on the mass scale of stars, which takes the expected reading back, is given at greater length than the reading it replaces. The same yardstick is applied to falls and to rises. Source: the model comes from one review, used as the source of equations and control numbers and not as an authority on stars. The form of the term in three flavours and its strengths are this project's, which is the largest freedom in the result and is said in the statement. Standard: the rule for the nucleon mass that turns the sign here is the same rule that took back part of outcome A in the sixth calculation. It is not trusted more now that it gives a clean count.

**What this does not show.**

- That neutron stars hold quark matter, or what the vector coupling between quarks is.
- What a term that acts on each flavour by its own density would give.
- What hyperons in the outer phase would change. They are the route on which the earlier calculation found the step.
- How the nucleon mass and the nucleon couplings really follow the strange quark mass. The rule moves the mass alone, to first order, and the sign of the nucleon's share against the mass scale of stars comes from that rule.
- How the masses of collapsing cores and of stars follow the nucleon mass beyond the leading inverse square. No source was opened for it.
- What pairing of quarks, a crust or a mixed phase would change.
- Whether G_V, the other couplings and the cutoff would move with the strange quark mass.
- How many black holes a change of the limit is worth.
- No other session has rebuilt this. The plan asks a later session to build it from the review without reading this script.
