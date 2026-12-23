---
id: c-hyperon-strange-quark-mass-limit
kind: computed
question: q-purpose-optimal-blackholes
statement: "In two published mean field models of neutron stars with hyperons (Knorren, Prakash and Ellis 1995; Weissenborn, Chatterjee and Schaffner-Bielich 2012), rebuilt here to within 0.006 to 0.016 solar masses of nine printed masses, a 10% lighter strange quark lowers the highest neutron star mass in all 8 cases computed: by 0.045 to 0.107 solar masses in the seven where hyperons are plentiful in the heaviest star and by 0.006 where they are few. The rule that a hyperon's mass above the nucleon's scales with the strange quark mass is this project's, and nobody else has recomputed the result."
calc:
  script: calc/hyperon_strange_quark_mass_limit.py
  key: falls_when_lighter_cases
  value: 8
  rel_tol: 0.02
depends_on:
- r-knorren-hyperon-model-inputs
- r-knorren-hyperon-benchmarks
- r-weissenborn-hyperon-phi-model
- r-gal-review-strangeness-neutron-stars
- r-alexandrou-strange-sigma-term
- r-ozel-freire-mass-distributions
- r-ozel-2012-birth-masses
- r-ozel-2012-second-fit
- r-heger-remnants-by-metallicity
created:
  session: 20261223-116603
  by: founder
  date: '2026-12-23'
checks: []
---
Run `python3 calc/hyperon_strange_quark_mass_limit.py`. It takes about twenty seconds.

![Left: in models of neutron stars with hyperons the highest star mass rises steadily with the strange quark mass and reaches the value without hyperons at three times the present mass, except in one case where hyperons play a minor role and the line is nearly flat. Right: a strange quark 10 percent lighter lowers the highest mass in all eight cases, by 0.045 to 0.107 solar masses in seven and by 0.006 in the eighth.](../../docs/examples/hyperon-strange-quark.svg)

**Why this entry exists.** The neutron star test of the proposal rests on one step that only the proposer had stated: [lower the strange quark mass and the highest neutron star mass falls](r-smolin-mass-limit-2006.md). The proposer had kaons in mind. This project computed the step for kaons three times, and [the third calculation](c-kaon-meson-exchange-strange-quark-mass-limit.md), in a model where the kaon phase is a stable one, found that the step holds in sign. That calculation leaves hyperons out. [A review of the field](r-gal-review-strangeness-neutron-stars.md) reports that with hyperons in the matter the kaons condense later and then change the highest mass by about 0.01 solar masses, while hyperons themselves lower it to 1.4 to 1.8. If that is right, hyperons are the strange particles that matter, and the question has to be asked of them.

**The model.** The eight baryons of the octet, electrons and muons, in the mean-field approximation. Baryons interact through a scalar meson, the omega and the rho. Matter is neutral and in equilibrium under the weak interaction. Hyperons come in continuously as the density rises, so there is no mixed phase and no choice of how to build a transition, which was the weak point of the kaon calculations. The nucleon part is one of three published sets of constants, called GM1, GM2 and GM3, and [the first set of hyperon couplings is one ratio for all hyperons](r-knorren-hyperon-model-inputs.md), fixed by the binding of the Lambda in nuclear matter. [The second set takes the vector couplings from the quark model and fixes the scalar ones by the potential each hyperon feels in nuclear matter](r-weissenborn-hyperon-phi-model.md), with or without a further meson, the phi, that acts only among hyperons and pushes them apart. A third set, from the first paper, makes every coupling proportional to the baryon's mass. The masses of the hyperons, the muon, the omega and the phi are standard values that the papers do not print.

**The rebuilt model against the papers.** [The first paper prints the first seven of these masses](r-knorren-hyperon-benchmarks.md) and [the second paper the last two](r-weissenborn-hyperon-phi-model.md). Nothing in the script was tuned to them.

| Case | Highest mass, printed | This script | Central density, printed | This script |
|---|---|---|---|---|
| GM1, no hyperons | 2.346 | 2.362 | 5.70 | 5.62 |
| GM2, no hyperons | 2.064 | 2.077 | 6.58 | 6.52 |
| GM3, no hyperons | 2.005 | 2.017 | 7.14 | 7.15 |
| GM1, one coupling for all hyperons | 1.776 | 1.785 | 6.53 | 6.52 |
| GM2, one coupling for all hyperons | 1.655 | 1.662 | 6.96 | 7.02 |
| GM3, one coupling for all hyperons | 1.544 | 1.550 | 7.98 | 7.99 |
| GM2, couplings in proportion to mass | 2.04 | 2.047 | not printed | 6.77 |
| GM1, quark model couplings | 1.75 | 1.759 | not printed | 5.13 |
| GM1, quark model couplings and the phi | 1.96 | 1.967 | not printed | 6.28 |

Masses are in solar masses and densities in units of the density of nuclear matter. The constants of the three nucleon sets, put through this script, give back the properties the paper says they were fitted to: a binding of 16.36 to 16.39 MeV against 16.3, a symmetry energy of 32.5 MeV, effective masses of 0.700 and 0.780, compression moduli of 299, 299 and 239 MeV against 300, 300 and 240, and fields of 281.5 and 215.9 MeV for GM1 against the printed 282 and 216.

**An offset that is not explained.** All nine rebuilt masses are higher than the printed ones, by 0.006 to 0.016 solar masses. The offset is there without hyperons, so it does not come from the hyperon part. Tried and ruled out as its source: the treatment of matter below nuclear density (the mass is the same whether the table starts at 0.1 or 0.4 of nuclear density), muons (leaving them out moves the mass the other way), the number of grid points and the unit constants. What is left is something in how the papers treated the low-density end or integrated the star, which they do not describe. The offset is a fifth to a third of the smallest effect reported below for the seven main cases and larger than the effect in the eighth. One printed number is in doubt: for GM3 with hyperons [two other tables of the same paper print 1.554](r-knorren-hyperon-benchmarks.md) where the table used here prints 1.544. Against 1.554 the rebuilt 1.550 would be 0.004 low and the offset would not be of one sign.

**Tests of the arithmetic inside the script.** The energy density computed as a sum over species agrees with the one from the thermodynamic identity to one part in ten thousand million. The slope of pressure against the neutron chemical potential gives back the baryon density to 0.34 hundredths at worst, by differences on the grid. A run with three times as many densities and a finer search for the heaviest star, made outside the script, moved no mass and no change by as much as 0.0001. Two runs give identical output.

**The rule for the strange quark mass, which is this project's.** The papers have no strange quark mass in them. A hyperon differs from a nucleon by having one or two strange quarks in place of light ones, and to first order in the quark masses the mass of each hyperon above the nucleon is proportional to the strange quark mass. That is the rule: the three differences are scaled by one factor. All couplings stay as they are. Two variants test what the rule leaves out. In the first, every baryon also shifts by the part of the nucleon mass that [lattice calculations assign to the strange quark](r-alexandrou-strange-sigma-term.md), 45.6 MeV at the present mass. In the second, the mass of the phi, a meson made of a strange quark and its antiquark, moves with the strange quark as well.

**Results.**

1. *A lighter strange quark lowers the limit in 8 of 8 cases, and a heavier one raises it in 8 of 8.*

| Nucleon set | Hyperon couplings | Highest mass | Strangeness per baryon at its centre | 10% lighter | 10% heavier |
|---|---|---|---|---|---|
| GM1 | one for all | 1.785 | 0.69 | −0.0619 | +0.0595 |
| GM2 | one for all | 1.662 | 0.55 | −0.0508 | +0.0524 |
| GM3 | one for all | 1.550 | 0.60 | −0.0500 | +0.0506 |
| GM1 | quark model | 1.759 | 0.73 | −0.1069 | +0.0956 |
| GM1 | quark model with phi | 1.967 | 0.65 | −0.0452 | +0.0480 |
| GM1 | the same, other potential depths | 1.987 | 0.61 | −0.0447 | +0.0468 |
| GM3 | the same, other potential depths | 1.691 | 0.57 | −0.0471 | +0.0477 |
| GM2 | in proportion to mass | 2.047 | 0.18 | −0.0062 | +0.0073 |

2. *With the nucleon mass moved as well it is 7 of 8.* The seven falls shrink to between 0.034 and 0.095. In the eighth case, where hyperons are few, the sign turns: the limit rises by 0.004 with a lighter strange quark. The reason is that a lighter nucleon by itself raises the limit in this model, by 0.011 to 0.013 for a 10% lighter strange quark in stars with no hyperons at all. That number depends on holding the couplings fixed while the nucleon mass moves, which no source prescribes, so its size and even its sign are not to be relied on.

3. *With the mass of the phi moved as well it is 3 of 3.* The three cases that have the phi fall by 0.037 to 0.041 where they fell by 0.045 to 0.047 before.

4. *Over a wide range the limit never turns in seven cases.* From half the present strange quark mass to three times, the limit rises at every step, by 0.5 to 1.0 solar masses in all. In two cases the run at half the mass was dropped because its heaviest star lay at the end of the table, and the range starts at 0.7. At three times the present mass the hyperons are nearly gone from the heaviest star and the limit is within 0.0011 of its value without hyperons. At the low end of the range the limit is between 1.34 and 1.81. Nowhere in the range is there a floor. In the eighth case the limit stays between 2.035 and 2.077 over the whole range and is not monotonic: it is 2.050 at half the mass and 2.035 at 0.7.

5. *What happens inside.* At the present mass the first hyperon appears at 1.8 to 2.6 times nuclear density. With a 10% lighter strange quark it appears earlier in every case, at 1.6 to 2.4. In the seven main cases the centre of the heaviest star holds 0.55 to 0.73 units of strangeness per baryon. Lighter hyperons replace energetic neutrons sooner, the pressure rises more slowly with density and the star can carry less. This is the known softening by hyperons, shifted by the strange quark mass.

6. *The cases that reach the heavy stars.* Three of the eight cases have a limit that is not below the 1.937 that [radio timing has measured](c-pulsar-masses-against-limits.md). Two are the quark model cases with the phi, which fall by 0.045, or by 0.037 with the phi mass moved. The third is the case with few hyperons, which falls by 0.006. The printed 1.75 of the second paper belongs to a repulsive Sigma potential. The script gives the same 1.759 for a depth of +40 MeV and of 0, and 1.732 for −40.

7. *The response fades only as hyperons leave the star.* The first paper fixes the hyperons' coupling to the scalar meson at 0.6 of the nucleon's and lets the coupling to the omega follow from the binding of the Lambda. The script repeats this for nine values from 0.4 to 1.2, for GM1 and GM3. Each step keeps the binding of the Lambda at 28 MeV and repels hyperons more strongly at high density. The step at 0.6 is the published case.

| Scalar ratio | Omega ratio | Highest mass, GM1 | Lowered by hyperons | 10% lighter | The same with the nucleon mass moved | Half the mass |
|---|---|---|---|---|---|---|
| 0.4 | 0.39 | 1.374 | 0.987 | −0.0896 | −0.0792 | −0.485 |
| 0.5 | 0.52 | 1.571 | 0.790 | −0.0778 | −0.0672 | dropped |
| 0.6 | 0.65 | 1.784 | 0.578 | −0.0620 | −0.0511 | dropped |
| 0.7 | 0.78 | 1.991 | 0.370 | −0.0450 | −0.0339 | dropped |
| 0.8 | 0.91 | 2.166 | 0.196 | −0.0310 | −0.0196 | −0.144 |
| 0.9 | 1.04 | 2.287 | 0.075 | −0.0203 | −0.0084 | −0.092 |
| 1.0 | 1.17 | 2.348 | 0.013 | −0.0096 | +0.0028 | −0.048 |
| 1.1 | 1.31 | 2.362 | 0.000 | −0.0006 | +0.0121 | −0.011 |
| 1.2 | 1.44 | 2.362 | 0.000 | 0.0000 | +0.0128 | +0.004 |

Over the 18 steps of the two nucleon parts the limit falls with a 10% lighter strange quark in 15 and does not move in 3. It rises in none. The three are the steps in which hyperons are absent from the heaviest star. The fall shrinks along with the amount by which hyperons lower the limit, but more slowly: where hyperons cost the star only 0.013 solar masses, a 10% lighter strange quark still costs it 0.010. With the nucleon mass moved as well the fall is there in 12 of 18 steps, and the sign turns once hyperons lower the limit by less than a few hundredths of a solar mass. GM3 gives the same picture, with falls of 0.079 to 0.008 and no change at the last two steps. An omega coupling of the hyperons above the nucleon's own, which the last three steps need, is outside what the quark model gives, two thirds, and is used here only to see where the response goes.

![For two nucleon parts and nine strengths of repulsion: the more hyperons lower the limit, the more a 10 percent lighter strange quark lowers it. The change is zero only where hyperons are absent from the heaviest star and is never positive.](../../docs/examples/hyperon-repulsion-scan.svg)

8. *What the fall is worth in black holes.* The proposer's chain is that every neutron star heavier than the new limit would be a black hole instead. [Another entry](c-black-hole-gain-lower-limit.md) turns that into numbers from [fitted distributions of neutron star masses](r-ozel-freire-mass-distributions.md) and [the shares of massive stars that leave neutron stars and black holes](r-heger-remnants-by-metallicity.md), and the script applies the same method to the fall found here, for the two cases with plentiful hyperons whose limit is high enough for the measured stars.

| Strange quark | Limit moves from | to | More black holes, three samples that stand for masses at birth | Two samples of stars that have gained mass since |
|---|---|---|---|---|
| 10% lighter | 1.967 and 1.987 | 1.922 and 1.942 | 0 to 1.1% | 1.3 to 11% |
| half the mass | 1.967 and 1.987 | 1.798 and 1.814 | 0 to 8.9% | 12 to 66% |

The gain is small because few neutron stars are born near the limit. On the sample of double neutron stars it is nothing at all. [The two fits to stars near their birth mass](r-ozel-2012-birth-masses.md) give [the rest of the first column](r-ozel-2012-second-fit.md). The last column is an upper bound of a kind: those stars are heavy because they took mass from a companion, and counting them supposes that stars are born with such masses.

**What follows by inference, labelled as this project's reading.**

1. The proposer's step holds for hyperons as it held for kaons in the third calculation: a lighter strange quark means a lower limit. Here it holds without the choices that made the kaon calculations fragile. There is no mixed phase, no kaon potential and one rule.
2. The response is large wherever hyperons are plentiful: 0.03 to 0.11 solar masses for a change of a tenth, two to eight times the standard error of [the best measured heavy pulsar](c-pulsar-masses-against-limits.md).
3. For a local maximum this cuts the same way as the third calculation. The proposal says that small changes leave the number of black holes unchanged or lower it. If a lighter strange quark lowers the limit, and a lower limit means more black holes as the proposer argues, then a world with hyperons softening its heaviest neutron stars is not at a maximum in this direction. The two published cases that are heavy enough for the measured stars and have plentiful hyperons both respond, and in the seven main cases the limit keeps falling down to the lowest strange quark mass computed. [The proposer's 1997 argument](r-smolin-heavy-pulsar-1997.md) set a limit of about 1.5 with a kaon condensate against one above 2 without, as two states. These models show no such step: the limit moves continuously and has no floor in the range computed.

   The size counts as much as the sign, and here the result is weaker than the sign suggests. By result 8 a change of a tenth in the strange quark mass is worth at most about one percent more black holes on the samples that stand for birth masses. A cost of that size by some other route would cancel it, and nothing in this ledger excludes one. Inside this very model there is a competing effect of comparable size on the limit itself, through the nucleon mass (result 2). And the 1997 argument needed more than a slope. It supposed that a lighter strange quark takes the limit from above 2 down to about 1.5, where [the gain is a factor of 1.1 to 4.8](c-black-hole-gain-lower-limit.md). In the two cases here that fit the measured stars, the limit at half the present strange quark mass is still 1.80 and 1.81. So these calculations fix the direction of the response. They do not show that a lighter strange quark would give appreciably more black holes.
4. What would fit a local maximum is a flat response, and result 7 shows what that takes: hyperons absent from the heaviest star. It is not enough that they matter little. A model in which hyperons lower the limit by a hundredth of a solar mass still responds by about as much to a change of a tenth in the strange quark mass. And absence today is not enough for larger changes: at the step where a 10% lighter strange quark does nothing, one of half the mass lowers the limit by 0.011. Only at the strongest repulsion tried is the response flat for small and large changes alike. The eighth case of result 1 is of that kind as well. But the paper it comes from says its couplings fail to reproduce the binding of the Lambda, and the script finds a Lambda potential of −72.5 MeV for it where the other two sets are fitted to −28 and −30. So the one flat case computed here is at odds with the data the other cases are fitted to. [The review](r-gal-review-strangeness-neutron-stars.md) describes another route to the same end, a three-body repulsion strong enough to keep hyperons out of neutron stars altogether, and judges it not established. This project has not computed that route.
5. So the neutron star test of the proposal reads differently from how the proposer set it up, in two ways. Taken strictly, as a statement about the slope, the proposal fits the heavy stars only if strangeness is absent from them and stays absent when the strange quark is made lighter. That is the reverse of the proposer's prediction of strangeness in neutron stars, and it is a statement about nuclear physics that hypernuclear experiments and neutron star measurements bear on. Taken with the sizes of result 8, the test is a weak one in both directions. The sharp refutation described in 1997 and the sharp confirmation that a limit near 1.6 would have been both needed the limit to switch between about 1.5 and above 2 as the strange quark mass crosses some value. In these models it does not switch. It slides, and the slide is worth little in black holes unless the strange quark is made much lighter than half its present mass, which is no longer a small change.
6. A lighter strange quark might cost black holes by some other route that this calculation does not contain. [The proposer's position](r-smolin-mass-limit-2006.md) is that it does not strongly affect the formation of massive stars and supernovas. [Brown, Lee and Rho](r-brown-lee-rho-lowest-limit.md) argue that a limit much below about 1.5 would get in the way of carbon production. A floor of that kind is far below the measured stars, so it does not help: between 1.5 and the measured masses the limit could still be lowered.

**Mirror case.** Had the limit risen with a lighter strange quark, a heavier strange quark would be the change that gives more black holes, and the conclusion for a local maximum would be the same. Either sign of a response that is not zero counts the same way. The one sign change found here, in result 2, is in the case with few hyperons, is 0.004 in size and rests on a number this model cannot fix. It is reported as it is and is not used in either direction.

**What this does not show.**

- It does not show that hyperons are present in neutron stars. In [the 2012 paper](r-weissenborn-hyperon-phi-model.md) mean-field models with hyperons reach the measured masses only with an added repulsion among hyperons or with a nucleon part stiffer than any used here, and [whether the difficulty with hyperons is resolved is open](r-gal-review-strangeness-neutron-stars.md).
- It does not show what a lighter strange quark does to real neutron stars. These are mean-field models with couplings fitted at nuclear density and used at five to eight times that density. Other methods give other equations of state.
- The rule is this project's and is first order in the quark mass. The couplings are held fixed. A lighter strange quark would also change meson masses and couplings in ways no source in this ledger prescribes. The two variants cover only part of that.
- Kaons are left out. On [the first paper's numbers](r-knorren-hyperon-benchmarks.md) they change the limit by 0.01 or less once hyperons are there, with a kaon potential of about 180 MeV.
- The offset from the printed masses is unexplained.
- A lower limit means more black holes only on the proposer's reasoning, which [another calculation in this ledger puts numbers on](c-black-hole-gain-lower-limit.md). Whether anything else changes with the strange quark mass was not examined.
- No one outside this session has recomputed it. The match to the printed masses tests the model at the present strange quark mass. It does not test the rule.
