---
id: c-strange-quark-matter-mass-limit
kind: computed
question: q-purpose-optimal-blackholes
statement: "In the bag model of quark matter (Madsen 1998; Weissenborn and others 2011) joined to nucleon matter by a Maxwell construction, rebuilt here beside 22 printed numbers, the highest star mass falls with the strange quark mass where the star is mostly quark matter and rises where it is mostly nucleons, without a jump. So a lighter strange quark can raise or lower it. At the lowest point between, placed at 100 MeV, it is 1.37 solar masses without strong-interaction corrections and 1.90 at a4 = 0.6. The fixed bag constant is this project's choice. No other session has recomputed this."
calc:
  script: calc/strange_quark_matter_mass_limit.py
  key: floor_height_gm1_printed_ms_100_a4_1
  value: 1.3686
  rel_tol: 0.02
depends_on:
- r-madsen-bag-model-strange-matter
- r-madsen-strange-star-mass
- r-weissenborn-quark-stars-a4
- r-weissenborn-hybrid-stars-a4
- r-knorren-hyperon-model-inputs
- r-knorren-hyperon-benchmarks
- r-romani-2025-mass-bound
- r-psr-j0740-mass
created:
  session: 20261223-116603
  by: founder
  date: '2026-12-23'
checks: []
---
Run `python3 calc/strange_quark_matter_mass_limit.py`. It takes a little over half a minute.

![Two panels. Each line is the highest mass of a compact star against the strange quark mass at one fixed bag constant. Without the correction for the strong interaction the lines for small bag constants fall, the lines for large bag constants rise, and the lines between have a lowest point at 1.38 to 1.74 solar masses. With a strong correction the lowest points lie at 1.91 to 2.09.](../../docs/examples/strange-quark-matter-valley.svg)

![The highest star mass in a world whose bag constant puts the lowest point at the present strange quark mass, against the strength of the correction. It rises from 1.37 solar masses without the correction to 1.90 at a4 = 0.6 and 2.16 at a4 = 0.5, and crosses the mass of the pulsar PSR J1614-2230 near a4 = 0.6.](../../docs/examples/strange-quark-matter-floor.svg)

**Why this entry exists.** The neutron star test of the proposal rests on one step that only the proposer had stated: [lower the strange quark mass and the highest neutron star mass falls](r-smolin-mass-limit-2006.md). This project computed the step four times in models of hadrons, the last time [with hyperons](c-hyperon-strange-quark-mass-limit.md). In all four the strange quark mass is not in the model. It enters through a rule this project added, and strange particles come in continuously. A critic inside this session pointed out what such models cannot show: a sudden change. A change of phase to quark matter could give one. In the bag model of quark matter the strange quark mass is a parameter of the model itself, so no rule is needed. This entry asks the same question there.

**The model.** Quark matter is a gas of free up, down and strange quarks and electrons in equilibrium under the weak interaction, held by a bag constant B, [as Madsen's review writes it out](r-madsen-bag-model-strange-matter.md). Up and down quarks are massless. [A paper from 2011](r-weissenborn-quark-stars-a4.md) adds one number, a4, for the effect of the strong interaction on the quarks. With a4 = 1 there is no correction and the model is the plain one. Smaller a4 means a stronger correction. The low-density phase is matter of neutrons, protons, electrons and muons in the mean field model, with the two sets of nucleon couplings GM1 and GM3 that [the fourth calculation took from a paper of 1995](r-knorren-hyperon-model-inputs.md). It holds no strange particles. The two phases are joined by a Maxwell construction: at each baryon chemical potential the phase with the higher pressure is the one present, and the density jumps at the boundary. The highest mass is the largest mass of any star in equilibrium, over all central pressures.

**The rebuilt model against the papers.** Energies are per baryon at zero pressure in MeV, masses in solar masses.

| Printed in [Madsen's review](r-madsen-bag-model-strange-matter.md), all at B^(1/4) = 145 MeV | Printed | This script |
|---|---|---|
| two-flavour matter, no electrons | 934 | 934.0 |
| three massless flavours | 829 | 828.5 |
| bulk term, strange quark mass 0, 50, 150 MeV | 829, 835, 874 | 828.5, 835.0, 873.8 |
| bulk term, 200, 250, 300, 350 MeV | 896, 911, 917, 917 | 895.5, 911.3, 916.9, 916.9 |
| B^(1/4) below which massless strange matter is bound more strongly than iron | 162.8 | 162.8 |
| the same for a neutron gas | 164.4 | 164.4 |
| [highest mass of a star of massless quarks](r-madsen-strange-star-mass.md) | 2.006 | 2.005 |
| its radius in km | 10.94 | 10.93 |
| its central density in 1e15 g per cubic cm | 1.97 | 1.977 |
| its surface density in 1e14 g per cubic cm | 4.102 | 4.102 |

| Printed in [the 2011 paper](r-weissenborn-quark-stars-a4.md), strange quark mass 100 MeV | Printed | This script |
|---|---|---|
| a4 = 0.247, B^(1/4) = 102.24 MeV: two-flavour energy | 934 | 933.8 |
| the same point: three-flavour energy | 930 | 929.7 |
| the same point: highest mass of a quark star | 3.36 | 3.355 |
| the same point: its radius in km | 19 | 18.9 |
| a4 = 0.53, B^(1/4) = 123.7 MeV: two-flavour energy | 934 | 933.7 |
| the same point: highest mass | 2.54 | 2.536 |
| a4 = 1, lowest bag constant allowed: highest mass | at most about 1.92 | 1.920 |

The 22 numbers are met to between 0.5 hundredths below and 0.3 hundredths above. Two of the 22 are the same quantity printed twice (829 MeV). Two are not tests: the paper does not write out how a4 enters two-flavour matter, and the form used here, a4 times the free terms of each flavour, was chosen because it gives back the paper's two-flavour energies of 934 MeV. The bulk terms are computed under the review's own condition for them, equal chemical potentials and no electrons. For neutral matter in weak equilibrium, which is what stars are made of, the script gets 835.0, 875.2, 899.3, 919.8, 931.9 and 933.9 MeV for 50 to 350 MeV.

The stars of nucleons alone come out at 2.361 solar masses for GM1 and 2.016 for GM3, against [the printed 2.346 and 2.005](r-knorren-hyperon-benchmarks.md). This is the offset the fourth calculation found and did not explain.

**No printed star with a quark core.** [The 2011 paper has such stars](r-weissenborn-hybrid-stars-a4.md), but in figures and with nucleon sets this ledger has not opened. So the part of the script that joins the two phases has no printed number to stand beside. What it has is the tests below and two findings of that paper that it meets in kind, described after the results.

**Tests of the arithmetic.** The slope of the quark pressure against the baryon chemical potential gives back the baryon density to one part in ten thousand million, for the printed form, for the variant and for two-flavour matter. For the nucleon phase the energy density from a sum over particles agrees with the thermodynamic identity to three parts in ten thousand million. The star integration lands exactly on each boundary between phases, so that no step straddles the jump in density. Before that was done the highest mass showed noise of about 0.001 from one strange quark mass to the next, and after it none. A run with steps 2.5 times finer moves the mass of the massless quark star from 2.005 to 2.0047. Outside the script, three stars with quark cores in each of two cases were integrated a second way, with plain steps of 2 m and the phase looked up directly from the two pressures. They agree with the script to 0.0005 solar masses or better. Two runs of the script give identical output.

**Choices that are this project's.**

1. *The bag constant and a4 are held fixed while the strange quark mass is varied.* The model has the strange quark mass as a parameter, so no rule for hadron masses is needed. But B and a4 stand for the effects of the strong interaction, and in the real theory those could themselves shift when a quark mass shifts. Nothing opened here says by how much or which way.
2. *The nucleon phase does not change with the strange quark mass.* It holds no strange particles. [The lattice result used in the fourth calculation](r-shanahan-hyperon-sigma-terms.md) gives the nucleon mass a small share from the strange quark, which is left out here.
3. *The form of the a4 term.* The printed term is written for three massless flavours and the paper uses it at 100 MeV only. This script uses it at all strange quark masses. As a check it also runs a variant in which a4 multiplies the free terms of each flavour, which agrees with the printed form for massless quarks.
4. *The present strange quark mass* is taken as 100 MeV, as in the 2011 paper, and as 150 MeV beside it.
5. *The cases.* Twelve combinations of nucleon set, a4 and bag constant were chosen to cover the kinds of star the model has. Counts over them say that something occurs. They do not say how often it would occur in nature.

**Results.**

1. *Three kinds of star, and the sign differs between them.* For a small bag constant quark matter has the higher pressure from the surface inward and the whole star is quark matter. There a heavier strange quark softens the matter and the highest mass falls: from 2.005 at a strange quark mass of zero to 1.745 at 269 MeV for B^(1/4) = 145 MeV without the correction. For a large bag constant the star is nucleons outside with quark matter only in the centre, or the heaviest star is the star of nucleons whose centre has just reached the transition. There a heavier strange quark makes quark matter less favoured, the transition moves to higher pressure and the highest mass rises: from 2.059 to 2.269 for B^(1/4) = 210 MeV. Between the two the curve has a lowest point.
2. *A strange quark 10 percent lighter raises the highest mass at 12 of 24 points and lowers it at 12.* The points are the twelve cases at 100 and at 150 MeV. Where the heaviest star is a quark star it rises at 6 of 6. Where it is a star of nucleons at the transition it falls at 6 of 6. Where it is a star with a quark core it falls at 6 and rises at 6. The largest rise is 0.048 solar masses and the largest fall 0.064.
3. *The lowest point.* In 8 of the 12 cases the curve has its lowest point inside the range from 0 to 300 MeV. Without the correction the lowest points are 1.745, 1.488 and 1.378 solar masses for B^(1/4) = 145, 160 and 175 MeV with GM1, and 1.382 with GM3. At a4 = 0.6 they are 2.089, 2.003 and 1.912 for 128, 135 and 145 MeV with GM1, and 1.915 with GM3. In the other four cases the curve rises over the whole range.
4. *No jump.* In every case the interval of 25 MeV with the largest change was halved seven times, keeping the half with the larger change. The largest change over 25 MeV is 0.13 solar masses. Over 0.2 MeV it is 0.0013 or less in every case. A jump would have kept its size. So in this construction the highest mass slides with the strange quark mass. It does not switch, although the matter in the star changes phase with a jump in density.
5. *Where a world would have to sit for neither change to make more black holes.* For a given a4 and present strange quark mass there is one bag constant at which a strange quark 10 percent lighter and one 10 percent heavier give the same highest mass, both higher than the present one. That is the lowest point of result 3, placed at the present strange quark mass. All 16 that were sought were found. With GM1 and 100 MeV the highest mass there is 1.369 solar masses at a4 = 1, 1.465 at 0.9, 1.580 at 0.8, 1.722 at 0.7, 1.902 at 0.6 and 2.157 at 0.5. With 150 MeV it is 1.400, 1.624, 1.776, 1.974 and 2.262 at a4 = 1, 0.8, 0.7, 0.6 and 0.5. With GM3 and 100 MeV it is 1.376, 1.588 and 1.916 at 1, 0.8 and 0.6. The softer nucleon set changes it by 0.014 at most.
6. *Against the measured masses.* The lowest point reaches [the 1.937 solar masses of PSR J1614-2230](r-romani-2025-mass-bound.md) at an a4 of about 0.59 for 100 MeV and 0.62 for 150 MeV, by a straight line between neighbouring values. It reaches 2.01, which is [the mass of PSR J0740+6620](r-psr-j0740-mass.md) less one standard error, at about 0.56 and 0.59. Without the correction it is more than half a solar mass too low.
7. *What such a world looks like.* At the lowest point the bag constant B^(1/4) is 176.8 MeV at a4 = 1 and 146.1 MeV at a4 = 0.6, for GM1 and 100 MeV. Strange matter at zero pressure has an energy per baryon of 1030 and 984 MeV there, so it is not stable and the stars are stars of nucleons with quark cores. The transition lies at 0.29 and 0.25 baryons per cubic fm, which is 1.9 and 1.7 times the density of nuclei, and every star heavier than 1.17 and 0.96 solar masses has a quark core. The highest mass responds very little to the strange quark mass there: a change of 10 percent either way raises it by 0.0003 at a4 = 1 and by 0.004 at 0.6.
8. *The variant form of the a4 term* gives 1.574 at a4 = 0.8 and 1.882 at 0.6, against 1.580 and 1.902 with the printed form.
9. *Where the two phases alternate.* At a4 = 0.5 the two pressures cross three times, so that the star has a layer of nucleons between two layers of quark matter. The 2011 paper leaves such combinations out. The script builds the star with all its layers. The two values at a4 = 0.5 in result 5 are of this kind, and so are nine of the 424 runs behind results 1 to 4, near the lowest points of two of the cases at a4 = 0.6. The crossing values near 0.59 and 0.56 in result 6 lean on the value at 0.5.

**Two findings of the 2011 paper that the script meets in kind.** [That paper reports](r-weissenborn-hybrid-stars-a4.md) that at a fixed a4 the highest mass of a hybrid star has a minimum at a critical density of about 0.2 per cubic fm and rises again where quark matter dominates. That is a valley along the bag constant, in the Gibbs construction, with other nucleon sets. The script finds a valley along the strange quark mass with the transition at 0.25 to 0.29 per cubic fm for a4 from 0.6 to 1. And the paper reports stars with a pure quark core and at least 1.93 solar masses only for a4 of about 0.6 or less. The script's lowest point reaches 1.937 at about the same a4. These are agreements in kind between different quantities. They are not benchmarks.

**What follows, and what is judgement.**

1. *The step the test rests on is not a general property of dense matter with strangeness.* This follows from results 1 and 2 within the model. In the four earlier calculations a lighter strange quark lowered the highest mass or left it nearly alone, and the open question was by how much. Here the sign itself depends on which kind of star nature has. Where stars are quark stars the proposer's step runs backwards.
2. *The model has a place where the proposal's claim holds exactly in this direction, and it is a narrow one.* At the lowest point neither a lighter nor a heavier strange quark gives more black holes. The lowest point moves by about 7 MeV in the strange quark mass for each MeV of B^(1/4), reckoned from two cases of result 3, so a strange quark mass within a tenth of the lowest point needs B^(1/4) right to about one part in a hundred. On the proposal this is not a coincidence to be explained, since the proposal says the strange quark mass was selected. On any other view nothing puts the world there.
3. *On the proposal, the model turns the test into a statement about a4.* If the world sits at the lowest point, its highest mass is the value of result 5. Without the correction that is 1.37 to 1.40 solar masses, which the measured stars exceed by more than half a solar mass, as they exceed the proposer's own figure of about 1.6. With a4 at about 0.6 or below it is 1.9 or more and the measured stars do not rule it out. So within this model class heavy pulsars do not refute the proposal. They push it into the corner where the strong-interaction correction is large. This is this project's reading. No source opened here says which a4 is right, and the 2011 paper treats a4 as a free effective parameter.
4. *The critic's question has an answer for constructions in equilibrium: no switch.* This follows from result 4. A first-order change of phase in the matter does not make the highest mass jump as the strange quark mass is varied. What the calculation cannot speak to is a switch in time: [Madsen's review says](r-madsen-strange-star-mass.md) that if strange matter is stable all neutron stars are likely to be strange stars. The construction here already assumes the favoured phase is always the one present.
5. *The mirror case.* Read for the proposal: there is a model in which its claim holds exactly and heavy stars exist. Read against it: the claim holds only on a narrow line in the space of bag constant and a4, off that line the highest mass can be lowered by changing the strange quark mass one way or the other, and no observation opened here says the world is on the line. The same curves carry both readings. Which is right turns on the bag constant and a4 of the real world, which this entry does not determine.

**The three symmetry tests.** Direction: the rises and the falls come from the same code, checked against the same printed numbers, and are counted the same way. Tradition: the two source papers were written for other purposes and take no side on the proposal. Field: the counts are over cases this project chose, so in a field with no stake they would be read as showing that both signs occur and nothing more, which is how they are used here.

**What this does not show.**

- It does not show that the bag constant stays fixed when the strange quark mass changes (choice 1). If it does not, the valley has another shape and its lowest point lies elsewhere.
- It is one model of quark matter, and the simplest. The 2011 paper also treats quark matter with pairing, where it says the strange quark mass enters together with the pairing gap. That is not done here.
- The outer phase has no hyperons and no kaons. A star with hyperons outside and quark matter inside was not computed.
- Only the Maxwell construction was done. The 2011 paper reports that the Gibbs construction, with a mixed phase, gives higher masses in most cases.
- The stars have no crust.
- The change in the highest mass was not turned into a number of black holes. The method of [the earlier entry](c-black-hole-gain-lower-limit.md) could be applied.
- A world at the lowest point has quark cores in most neutron stars and a transition below twice the density of nuclei. Whether measured radii, tidal deformabilities or nuclear experiments allow that was not examined.
- It is one direction in the space of constants. The proposal's claim is about all of them.
- No other session has recomputed any of it.
