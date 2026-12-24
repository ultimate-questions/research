---
id: c-njl-strange-quark-mass-limit
kind: computed
question: q-purpose-optimal-blackholes
statement: "In the three-flavour model of Nambu and Jona-Lasinio with the parameters printed in Buballa's review (2005), joined to nucleon matter by a Maxwell construction, a strange quark one tenth lighter lowers the highest star mass by 0.027 to 0.033 solar masses at 4 of 4 pairs of parameter set and nucleon set when the nucleon mass is held fixed. The model's bag constant falls with it by 3.6 to 3.9 MeV in the fourth root. When the nucleon mass follows the strange quark mass the fall shrinks, and it turns into a rise at a strange content of the nucleon of 27 to 61 MeV, depending on the pair."
calc:
  script: calc/njl_strange_quark_mass_limit.py
  key: pairs_lighter_lowers
  value: 4
  rel_tol: 0.02
depends_on:
- r-buballa-njl-model-parameters
- r-buballa-njl-printed-numbers
- r-buballa-njl-hybrid-stars
- r-knorren-hyperon-model-inputs
- r-knorren-hyperon-benchmarks
- r-alexandrou-strange-sigma-term
- r-shanahan-hyperon-sigma-terms
- r-flag-2024-strange-sigma-term
- r-romani-2025-mass-bound
created: {session: 20261224-e9c2cd, by: founder, date: 2026-12-24}
checks: []
---
Run `python3 calc/njl_strange_quark_mass_limit.py`. It takes about ten seconds.

![Two panels. Left: the highest mass of a compact star against the strange quark mass, for two parameter sets of the quark model and two sets of nucleon couplings, with the nucleon mass held fixed. All four lines rise with the strange quark mass. Right: the change of that mass for a strange quark one tenth lighter, against the strange content of the nucleon. All four lines start below zero, rise, and cross zero between 27 and 61 MeV.](../../docs/examples/njl-strange-quark.svg)

**Why this entry exists.** The neutron star test of the proposal rests on one step that only the proposer had stated: [lower the strange quark mass and the highest neutron star mass falls](r-smolin-mass-limit-2006.md). [The fifth calculation](c-strange-quark-matter-mass-limit.md) put the strange quark into the model itself, in the bag model of quark matter, and found that its answer turned on what was held fixed while the strange quark mass was changed: the bag constant, or the density at which nucleons give way to quarks. Neither is a constant of nature. This entry uses a model of quark matter in which the term that stands where the bag constant stood [is not an input](r-buballa-njl-model-parameters.md). It follows from the quark masses and the couplings.

**The plan came first.** The test was planned in the log of session 20261223-116603, under Next, and that plan was committed (a13ad26) before any of the model was run. The plan named three outcomes for a strange quark one tenth lighter: A, the highest mass falls, which is the proposer's step. B, it does not change. C, it rises. It named the controls and their tolerances, a stopping rule, one sensitivity run and what each outcome would mean. It also said that the planner expected A, from reading the source. The log of this session copies the plan. Everything computed after the twelve planned masses were seen is marked as exploratory below.

**The model.** Quark matter is the model of Nambu and Jona-Lasinio with three flavours, [as Buballa's review writes it](r-buballa-njl-model-parameters.md): quarks with a four-point coupling and a six-point coupling that mixes the flavours, in mean field, with a sharp cutoff on the three-momentum. Each quark gets most of its mass from the condensates, and the condensates depend on the masses. The script solves these gap equations together with charge neutrality and equilibrium under the weak interaction, with massless electrons, at each baryon chemical potential. The pressure is counted from the vacuum of the same model, so no bag constant is put in. There is no pairing of quarks and no vector term. The two parameter sets are those of the review's Table 3.1, RKH and HK. Nucleon matter is the mean field model with the couplings GM1 and GM3 of [an earlier record](r-knorren-hyperon-model-inputs.md), as in the fifth calculation, without hyperons and without a crust. The two phases are joined by a Maxwell construction, and stars are built with the equations of general relativity for a star that does not rotate.

**What is changed.** The strange quark mass of the Lagrangian, from 0.5 to 1.5 times the fitted one. The two couplings, the cutoff and the light quark mass stay as fitted. [The review itself takes this step once](r-buballa-njl-printed-numbers.md), to 85 MeV. In the main run nothing in the nucleon phase changes. In the sensitivity run the nucleon mass moves with the strange quark mass.

**The rebuilt model against the review.** The plan named these numbers and tolerances before the model was built. Masses, chemical potentials and energies in MeV, bag constants in MeV per cubic fm, densities in units of 0.17 per cubic fm.

| Number | Printed | Here | Within tolerance |
|---|---|---|---|
| RKH, light quark mass in vacuum | 367.7 | 367.65 | yes |
| RKH, strange quark mass in vacuum | 549.5 | 549.48 | yes |
| RKH, cube root of the light condensate | -241.9 | -241.95 | yes |
| RKH, cube root of the strange condensate | -257.7 | -257.69 | yes |
| RKH, bag constant | 291.7 | 291.72 | yes |
| HK, light quark mass in vacuum | 335 | 335.51 | yes |
| HK, strange quark mass in vacuum | 527 | 528.07 | no, by 0.07 |
| HK, cube root of the light condensate | -246.9 | -246.86 | yes |
| HK, cube root of the strange condensate | -267.0 | -267.00 | yes |
| HK, bag constant | 295.5 | 295.48 | yes |
| RKH, equal chemical potentials, transition | 361 | 361.08 | yes |
| RKH, light mass after it | 52.5 | 52.55 | yes |
| RKH, strange mass after it | 464.4 | 464.37 | yes |
| RKH, density after it | about 2.4 | 2.36 | yes |
| RKH, light condensates gone, strange mass | 462.8 | 462.78 | yes |
| RKH, light condensates gone, bag constant | 113.2 | 113.16 | yes |
| RKH, neutral matter, onset of strange quarks | 3.85 | 3.85 | yes |
| RKH, neutral matter, lowest energy per baryon | 1102 | 1102.02 | yes |
| RKH, density there | 2.25 | 2.25 | yes |
| RKH, strange quark mass lowered to 85 MeV, lowest energy per baryon | 1075 | 1075.05 | yes |

Nineteen of twenty are within tolerance. The last row tests how the model answers to the strange quark mass. With 85 MeV the share of strange quarks at the lowest energy is 0.0016 here, and 0.0005 with 86 MeV, which fits the review's statement that 85 MeV is where they just appear. The review prints two more points of this kind in the same passage, which the plan had missed and a checker of the record pointed out after the planned numbers were seen: a lowest energy per baryon of about 930 MeV for a strange quark mass of 10 MeV, and for 25 MeV with massless light quarks. The script gives 928.1 and 931.0. They were not controls of the plan and had no tolerance set in advance.

**The control outside tolerance.** The plan's stopping rule allows two attempts to find the cause of a failed control. The first: rounding of the printed parameters of HK moves the strange mass only between 527.7 and 528.4 MeV, so rounding of the inputs does not explain 527. This first attempt was made outside the script. The second: the review's own printed condensates for HK, put through its gap equation 3.5, give 528.1 MeV for the strange quark and 335.7 for the light quarks. The same arithmetic for RKH gives 549.5 and 367.5, which match the table. So the table's two masses for HK, which it prints as whole numbers and says are taken from the literature, do not follow from the table's own other entries to better than 1 MeV. The review's text gives 335.5 MeV for the light mass of the same set, as this script does. This reading is this session's. The original paper of that parameter set could not be opened: its arXiv version holds only the first chapter. Under the stopping rule the test was then read.

**Tests of the arithmetic.** The slope of the quark pressure against the baryon chemical potential gives back the baryon density to one part in 750 or better along every table used for the twelve masses. Halving the spacing of the quark matter table moves none of the twelve masses by more than 0.00003 solar masses, and a finer integration of the star moves none by 0.00001. A second solution of the gap equations exists at low density, a thin gas of quarks that keep their vacuum masses. Its pressure never exceeds 0.7 MeV per cubic fm, where nucleon matter has 21 or more, so it plays no part. The stars of nucleons alone reach 2.361 and 2.016 solar masses here against [the printed 2.346 and 2.005](r-knorren-hyperon-benchmarks.md), the same small excess as in the fifth calculation, which has no crust either. There is no printed star with a core of this quark matter and these nucleon sets to rebuild.

**Choices that are this project's.**

- Changing the strange quark mass of the Lagrangian with the couplings and the cutoff held as fitted. The review does this once. Whether the couplings would stay put if the strange quark mass of nature were different is not known. It is the question of the fifth calculation one level down.
- The nucleon sets GM1 and GM3, without hyperons and without a crust. The review used other hadronic matter.
- A Maxwell construction, as the review uses.
- The quark matter table ends where a Fermi momentum reaches the cutoff, at a baryon chemical potential of 1792 MeV for RKH and 1884 MeV for HK. The mass of the star at the top of the table is lower than the reported highest mass in all 44 cases and is not rising there.
- The highest mass is the heaviest stable star, whether or not it holds quark matter.
- In the sensitivity run the nucleon mass moves by the nucleon's strange content times the relative change of the strange quark mass, and the nucleon couplings stay as they are. This is a first-order rule and this project's.

**First observable of the plan: the bag constant.** The plan listed two predictions: no change if the bag constant is a constant, and a higher bag constant for a lighter strange quark if the transition density is what stays fixed. The model does neither. Its bag constant falls with a lighter strange quark: from 291.7 to 273.0 MeV per cubic fm for RKH at 0.9 times the fitted mass and from 295.5 to 274.9 for HK, which is 3.6 and 3.9 MeV in the fourth root. With a heavier strange quark it rises by 3.3 and 3.6. The plan did not list this outcome.

**Second observable of the plan: the twelve masses.** Solar masses. The nucleon mass is held fixed.

| Quark set, nucleon set | 0.9 times | fitted | 1.1 times | change, lighter | change, heavier |
|---|---|---|---|---|---|
| RKH, GM1 | 2.0620 | 2.0940 | 2.1116 | -0.0320 | +0.0176 |
| HK, GM1 | 1.8874 | 1.9168 | 1.9415 | -0.0294 | +0.0246 |
| RKH, GM3 | 1.9062 | 1.9336 | 1.9538 | -0.0274 | +0.0202 |
| HK, GM3 | 1.8718 | 1.9049 | 1.9266 | -0.0331 | +0.0217 |

Outcome A at 4 of 4 pairs. The scan from 0.5 to 1.5 times never falls as the strange quark mass grows, in any pair. At the fitted mass the nucleons give way to quarks at baryon chemical potentials of 1350, 1256, 1452 and 1413 MeV, in the order of the table, where nucleon matter is at 3.4, 2.9, 5.0 and 4.8 times its saturation density of 0.153 per cubic fm. A core of quark matter adds little or nothing: the heaviest star with a core exceeds the star whose centre has just reached the transition by 0.011 solar masses in one pair and by less than 0.001 in the others. In the pair RKH with GM3 the star becomes unstable when the core appears. Only RKH with GM1 reaches [the mass of PSR J1614-2230](r-romani-2025-mass-bound.md), 1.937 solar masses, at the fitted strange quark mass.

**What moves the limit.** A lighter strange quark raises the pressure of quark matter at a given chemical potential, the transition comes earlier, and the heaviest star is the star at the transition or close to it. For a strange quark one tenth lighter the transition moves down by 13 to 37 MeV in the baryon chemical potential. In the pair HK with GM1 the quark matter at the transition holds no strange quarks at all, and the limit still falls by 0.029. There the pressure of quark matter at the old transition rises by 1.85 MeV per cubic fm, and the effective bag constant the review gives for matter of light quarks at high density, where the light condensates are gone, falls by 1.86. So in that pair the strange quark acts through the vacuum alone. In the other pairs strange quarks are present and add to the rise, which is 6 to 18 MeV per cubic fm. The larger bag constant of the first observable, which falls by 19 to 21, is not the term that moves the transition, because the light condensates are gone at these densities while the strange condensate is not.

**The sensitivity run declared in the plan.** The nucleon mass is now moved with the strange quark mass, by the two values of the nucleon's strange content in the ledger: [45.6 MeV](r-alexandrou-strange-sigma-term.md) and [0.022 of the nucleon mass](r-shanahan-hyperon-sigma-terms.md), which is 20.7 MeV. A lighter strange quark then makes the nucleon lighter, nucleon matter gains pressure, and the transition is pushed back up. Changes of the highest mass in solar masses:

| Quark set, nucleon set | 20.7 MeV, lighter | 20.7 MeV, heavier | 45.6 MeV, lighter | 45.6 MeV, heavier |
|---|---|---|---|---|
| RKH, GM1 | -0.0175 | +0.0029 | 0.0000 | -0.0152 |
| HK, GM1 | -0.0067 | +0.0030 | +0.0198 | -0.0235 |
| RKH, GM3 | -0.0180 | +0.0122 | -0.0068 | +0.0023 |
| HK, GM3 | -0.0213 | +0.0108 | -0.0074 | -0.0032 |

With the smaller value a lighter strange quark still lowers the limit at 4 of 4 pairs, by less. With the larger value it lowers it at 2, leaves it unchanged at 1 and raises it at 1. The plan gave no rule for reading this run. Taken with the main run, outcome A does not survive the larger of the two values in every pair.

**Added after the planned numbers were seen. Exploratory.** The same run on a grid of values of the strange content from 0 to 80 MeV. The change for a lighter strange quark rises almost in a straight line and crosses zero at 45.7, 26.9, 61.0 and 59.0 MeV in the order of the tables. The change for a heavier one crosses zero at 24.6, 23.4, 51.4 and 40.0 MeV. The two crossings differ in each pair because the curves bend as in the left panel of the figure. Between them a change in either direction lowers the limit. At every value on the grid and in every pair a change of one tenth in one direction or the other lowers the limit, by at least 0.003 solar masses. The quark model has an answer of its own to how light quark masses follow the strange quark mass, through the flavour mixing: three times the response of the light quark mass in vacuum is 67 MeV for RKH and 62 MeV for HK. That is not the mass of a nucleon in this model, which has no nucleons, and it is quoted only to show the size. The keys on what moves the limit, in the paragraph above, were also added after the planned numbers were seen.

**At the averages of the lattice review group. Exploratory.** After the runs above, [the review of the Flavour Lattice Averaging Group](r-flag-2024-strange-sigma-term.md) was opened. It gives 41.0 MeV with an error of 8.8 for four flavours of sea quarks and 44.9 MeV with an error of 6.4 for three. Both lie among the crossings. At either value a lighter strange quark lowers the limit at 3 of 4 pairs, by 0.0005 to 0.010 solar masses, and raises it at the fourth, HK with GM1, by 0.015 to 0.019. A heavier strange quark lowers it at 3 of 4 pairs, by 0.0006 to 0.023, and raises it at the fourth, RKH with GM3, by 0.003 to 0.004. So at the best lattice values the sign differs between pairs and every change is under 0.025 solar masses for one tenth. The single lattice results behind the averages run from 16 to 105 MeV, which covers every crossing.

**Set beside published findings. None of these is a benchmark.**

- [The review finds](r-buballa-njl-hybrid-stars.md), with other hadronic matter, transitions to this quark matter at 1441 to 1478 MeV and that the star becomes unstable when the core appears. Here the transitions lie at 1256 to 1452 MeV and a core adds at most 0.011 solar masses. The hadronic matter differs, so the numbers need not agree, but the picture is the same: this quark matter ends the sequence of stable stars or nearly so.
- The review's highest masses with a transition to RKH quark matter are 1.97 and 1.88 solar masses for two hadronic equations of state. Here they are 1.90 to 2.09.
- The review says a neutron star well above two solar masses would put this description of quark matter in question. [The heaviest measured pulsar in the ledger](r-psr-j0740-mass.md) is above every pair here but one, and that one has the stiffest nucleon matter. So the model as it stands is under strain from the measured masses before any question about the strange quark is asked.
- [The fifth calculation](c-strange-quark-matter-mass-limit.md), in the bag model: with the bag constant fixed a lighter strange quark raised the limit at 12 of 24 points and lowered it at 12. With the transition density fixed it lowered it at 12 of 16 and raised it at none. This model agrees with the second convention in sign, for a different reason. There the transition is held in place by raising the bag constant. Here the vacuum term falls and the transition comes earlier.
- [The calculation with hyperons](c-hyperon-strange-quark-mass-limit.md) found a fall for a lighter strange quark at 8 of 8 cases with hyperon masses moved alone and at 7 of 8 with the nucleon mass moved as well.

**What follows, and what is judgement.**

1. By arithmetic: in this model, with nucleon matter held as it is, the proposer's step holds at 4 of 4 pairs, with a size near 0.03 solar masses for one tenth of the strange quark mass.
2. By arithmetic: the step weakens when the nucleon mass follows the strange quark mass, and its sign turns at a strange content of the nucleon of 27 to 61 MeV, depending on the pair. Of the two values named in the plan, 20.7 MeV lies below every crossing and 45.6 MeV lies among them. So do the two averages of the lattice review group, 41.0 and 44.9 MeV, at which the sign differs between pairs.
3. Judgement: the planned test came out as the planner expected, and the declared sensitivity run then took part of it back. The honest summary is that the sign of the step in this model depends on a number that can be measured or computed, the strange content of the nucleon, and not on a convention as in the fifth calculation. That is narrower than before and it is not a decision. By the rule the plan set for the main run, a sign that differs between pairs is to be reported by case and called undecided, and that is where the best lattice values put this model.
4. Judgement: for the question of a local optimum the sign matters less than whether anything moves. In every case computed here some change of the strange quark mass lowers the limit. Near a crossing the lowering is a few thousandths of a solar mass for one tenth, which is far below what the model can be trusted for.
5. Judgement: all of this holds only if matter in neutron stars turns into quark matter of this kind. The measured masses already strain that.

**The three symmetry tests.** Direction: the falls, the flat case and the rise come from one script checked against the same twenty printed numbers, and the checks on the arithmetic take no account of which way a number points. The planner expected A and said so in the plan. The result that cut against that expectation, the sensitivity run, is reported at the same length as the one that met it. Source: the model and its numbers come from one review by one author. It is used as the source of a model, not as an authority on stars, and its own caution about heavy stars is quoted. Standard: the same demand made of the earlier calculations is made here, that the printed numbers be rebuilt first, and the one control that missed is reported with its cause and not waved through.

**What this does not show.**

- That neutron stars hold quark matter, of this or any kind.
- What pairing of quarks would change. The review treats it at length and finds that it moves the transition to lower chemical potentials.
- What a vector term between quarks would change.
- What hyperons in the outer phase, a crust, or a mixed phase in place of the Maxwell construction would change.
- Whether the couplings and the cutoff would move with the strange quark mass.
- How the nucleon mass and the nucleon couplings really follow the strange quark mass. The rule used moves the mass alone, to first order.
- Anything beyond a tenth either way with any precision. The scan is for shape.
- How many black holes a change of the limit is worth.
- No other session has rebuilt this. The plan asks a later session to build the model from the review without reading this script.

**Added in session 20261224-a33394. The yardstick of the runs with the nucleon mass moved.** The sensitivity run and the runs at the lattice averages above count the limit in solar masses of our world. A change of the nucleon mass also moves the masses of stars and of collapsing cores, to leading order as its inverse square, so what can bear on the number of black holes is the limit measured against that scale. [The seventh calculation](c-njl-vector-term-mass-limit.md), in an exploratory part, gives the four pairs of this entry against it: at a strange content of 41.0 MeV a lighter strange quark lowers the limit at 4 of 4, and at 44.9 MeV at 3 of 4 with one small rise. That is under the rule used here, which moves the nucleon mass and holds the couplings. Under a pure change of scale the nucleon's share would be nil and the result with the nucleon mass held fixed would stand. The crossings at 27 to 61 MeV are therefore crossings in solar masses and should not be read as the place where the proposer's step fails (t-nucleon-mass-scale-reading). The results with the nucleon mass held fixed are not touched by this.
