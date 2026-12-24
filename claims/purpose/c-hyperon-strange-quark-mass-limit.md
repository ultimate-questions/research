---
id: c-hyperon-strange-quark-mass-limit
kind: computed
question: q-purpose-optimal-blackholes
statement: "In published mean field models of neutron stars with hyperons (Knorren, Prakash and Ellis 1995; Weissenborn, Chatterjee and Schaffner-Bielich 2012), rebuilt here and set beside 16 printed masses, a 10% lighter strange quark lowers the highest neutron star mass in all 8 main cases when hyperon masses alone are moved: by 0.045 to 0.107 solar masses in seven and by 0.006 in the eighth, where hyperons are few. With the nucleon mass moved as well it is 7 of 8. Both rules are first order and this project's. The models have no first-order transition, and no other session has recomputed the result."
calc:
  script: calc/hyperon_strange_quark_mass_limit.py
  key: falls_when_lighter_cases
  value: 8
  rel_tol: 0.02
depends_on:
- r-knorren-hyperon-model-inputs
- r-knorren-hyperon-benchmarks
- r-weissenborn-hyperon-phi-model
- r-weissenborn-effective-mass-scan
- r-gal-review-strangeness-neutron-stars
- r-alexandrou-strange-sigma-term
- r-shanahan-hyperon-sigma-terms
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
Run `python3 calc/hyperon_strange_quark_mass_limit.py`. It takes about half a minute.

![Left: in models of neutron stars with hyperons the highest star mass rises steadily with the strange quark mass and reaches the value without hyperons at three times the present mass, except in one case where hyperons play a minor role and the line is nearly flat. Right: a strange quark 10 percent lighter lowers the highest mass in the seven cases with plentiful hyperons under every rule tried. In the eighth the change is small and its sign depends on the rule.](../../docs/examples/hyperon-strange-quark.svg)

**Why this entry exists.** The neutron star test of the proposal rests on one step that only the proposer had stated: [lower the strange quark mass and the highest neutron star mass falls](r-smolin-mass-limit-2006.md). The proposer had kaons in mind. This project computed the step for kaons three times, and [the third calculation](c-kaon-meson-exchange-strange-quark-mass-limit.md), in a model where the kaon phase is a stable one, found that the step holds in sign. That calculation leaves hyperons out. [A review of the field](r-gal-review-strangeness-neutron-stars.md) reports that with hyperons in the matter the kaons condense later and then change the highest mass by about 0.01 solar masses, while hyperons themselves lower it to 1.4 to 1.8. If that is right, hyperons are the strange particles that matter, and the question has to be asked of them.

**The model.** The eight baryons of the octet, electrons and muons, in the mean-field approximation. Baryons interact through a scalar meson, the omega and the rho. Matter is neutral and in equilibrium under the weak interaction. Hyperons come in continuously as the density rises, so there is no mixed phase and no choice of how to build a transition. That removes the weak point of the kaon calculations. It also means that this class of model cannot show a sudden change, which matters for what is concluded below. The nucleon part is one of three published sets of constants, called GM1, GM2 and GM3, and [the first set of hyperon couplings is one ratio for all hyperons](r-knorren-hyperon-model-inputs.md), fixed by the binding of the Lambda in nuclear matter. [The second set takes the vector couplings from the quark model and fixes the scalar ones by the potential each hyperon feels in nuclear matter](r-weissenborn-hyperon-phi-model.md), with or without a further meson, the phi, that acts only among hyperons and pushes them apart. A third set, from the first paper, makes every coupling proportional to the baryon's mass. The masses of the hyperons, the muon, the omega and the phi are standard values that the papers do not print.

**The rebuilt model against the papers.** Nothing in the script was tuned to these numbers. Masses are in solar masses and densities in units of the density of nuclear matter.

[The 1995 paper](r-knorren-hyperon-benchmarks.md), seven masses printed to three or two decimals:

| Case | Highest mass, printed | This script | Central density, printed | This script |
|---|---|---|---|---|
| GM1, no hyperons | 2.346 | 2.361 | 5.70 | 5.62 |
| GM2, no hyperons | 2.064 | 2.076 | 6.58 | 6.52 |
| GM3, no hyperons | 2.005 | 2.016 | 7.14 | 7.15 |
| GM1, one coupling for all hyperons | 1.776 | 1.785 | 6.53 | 6.52 |
| GM2, one coupling for all hyperons | 1.655 | 1.661 | 6.96 | 7.02 |
| GM3, one coupling for all hyperons | 1.544 | 1.550 | 7.98 | 7.99 |
| GM2, couplings in proportion to mass | 2.04 | 2.047 | not printed | 6.77 |

[The 2012 paper](r-weissenborn-hyperon-phi-model.md), nine masses printed to two decimals. The last four are from [its family of nucleon parts](r-weissenborn-effective-mass-scan.md), described below:

| Case | Printed | This script |
|---|---|---|
| GM1, quark model couplings, Xi potential −28 MeV | 1.75 | 1.758 |
| the same with the phi | 1.96 | 1.967 |
| GM1, quark model couplings, Xi potential −40 MeV | 1.69 | 1.699 |
| the same, Xi potential +40 MeV | 1.92 | 1.922 |
| the same, Xi potential +40 MeV, with the phi | 2.04 | 2.043 |
| effective mass 0.8, compression modulus 200 MeV, no hyperons | 1.87 | 1.874 |
| effective mass 0.8, compression modulus 300 MeV, no hyperons | 2.01 | 2.006 |
| effective mass 0.8, 200 MeV, with hyperons | about 1.39 | 1.419 |
| effective mass 0.8, 300 MeV, with hyperons | about 1.63 | 1.650 |

The constants of the three nucleon sets, put through this script, give back the properties the paper says they were fitted to: a binding of 16.36 to 16.39 MeV against 16.3, a symmetry energy of 32.5 MeV, effective masses of 0.700 and 0.780, compression moduli of 299, 299 and 239 MeV against 300, 300 and 240, and fields of 281.5 and 215.9 MeV for GM1 against the printed 282 and 216.

**Nucleon parts built from the saturation properties.** [The 2012 paper does not only use published sets](r-weissenborn-effective-mass-scan.md). It derives the five nucleon constants from five properties of nuclear matter at its normal density and varies two of them, the effective mass of the nucleon and the compression modulus. The script does the same. Asked for the properties of GM1 and GM3, the derivation gives back the published constants to within 0.4 and 0.5 hundredths of their values. Three derived sets are used: two at an effective mass of 0.8, where the paper prints masses to compare with, and one at 0.65 with a compression modulus of 300 MeV, which is stiffer than GM1 and is used in result 6. For the last four rows of the table the paper gives ranges over the compression modulus. The lower end of each range is set beside the run at 200 MeV and the upper end beside the run at 300 MeV, which the text supports for stars of nucleons and the figure's key, as a checker read it, for stars with hyperons. The paper does not name the hyperon potentials of that part of its study. The script takes −30 MeV for the Lambda, +30 for the Sigma and −18 for the Xi, the values the paper's section on potentials singles out. The paper works with −28 for the Xi elsewhere, and which one its figure used is not stated.

**An offset against the 1995 paper that is not explained.** All seven masses rebuilt from the 1995 paper are higher than the printed ones, by 0.006 to 0.015. The offset is there without hyperons, so it does not come from the hyperon part. Against the 2012 paper the picture is different. Its seven masses printed without an "about" are met to between −0.004 and +0.009, and with two printed decimals a gap of up to 0.005 is rounding. The two "about" values are met to +0.020 and +0.029, with hyperon potentials that had to be assumed. So the offset belongs to the comparison with the 1995 paper more than to this script. What its authors did differently was not found. Tried and ruled out as the source: the treatment of matter below nuclear density (the mass is the same whether the table starts at 0.1 or 0.4 of nuclear density), muons (leaving them out moves the mass the other way), the number of grid points and the unit constants. The offset is a seventh to a third of the smallest effect reported below for the seven main cases and larger than the effect in the eighth. One printed number is in doubt: for GM3 with hyperons [two other tables of the same paper print 1.554](r-knorren-hyperon-benchmarks.md) where the table used here prints 1.544.

**Tests of the arithmetic.** The energy density computed as a sum over species agrees with the one from the thermodynamic identity to one part in ten thousand million. The slope of pressure against the neutron chemical potential gives back the baryon density to 0.34 hundredths at worst, by differences on the grid. A run with three times as many densities and a finer search for the heaviest star, made outside the script, moved no mass and no change by as much as 0.0001. Two runs give identical output.

A critic inside this session, a subagent with a fresh context, wrote separate code for the same model, with another way of doing the integrals and another form of the equations of the star. It reports the same masses to 0.001 for the six cases of the 1995 paper's main table and for the two quark model cases, and the same two changes for a lighter strange quark to four decimals. It also reports that adding a crust changes no mass by more than 0.0001. That is a real test of the arithmetic. It is not an independent recomputation in this ledger's sense, because it was made inside the author's session, and no check is recorded for it. The critic found one slip: the constant that turns an energy density into the units of the star equations was 0.03 hundredths too low. It is corrected here, which lowered every mass by 0.0003 to 0.0004 and left the changes as they were. The three kaon scripts carry the old constant.

**The rules for the strange quark mass, which are this project's.** The papers have no strange quark mass in them.

- *The first rule.* A hyperon differs from a nucleon by having one or two strange quarks in place of light ones, and to first order in the quark masses the mass of each hyperon above the nucleon is proportional to the strange quark mass. The three differences are scaled by one factor. All couplings stay as they are.
- *The nucleon term.* The nucleon's own mass depends on the strange quark mass too, [by 45.6 MeV at the present mass according to one lattice calculation](r-alexandrou-strange-sigma-term.md). This term is first order as well. With it, every baryon shifts by that amount in addition.
- *The second rule.* [A lattice-based analysis gives the response of each baryon of the octet directly](r-shanahan-hyperon-sigma-terms.md): about 21 MeV for the nucleon and 157, 205 and 315 MeV for the Lambda, the Sigma and the Xi. Under this rule each mass moves by its own value. The differences between hyperon and nucleon then move at 0.73 to 0.78 of the pace the first rule gives them, and the nucleon term is less than half the other one. The two lattice values for the nucleon, 21 ± 6 and 45.6, do not agree, and the calculation runs each with its own rule.
- *The phi.* In a further variant the mass of the phi, a meson made of a strange quark and its antiquark, moves with the strange quark as well.

Neither rule is better founded than the other in what it holds fixed: both move masses and leave every coupling alone. An earlier version of this entry counted the cases by the first rule without the nucleon term and set the nucleon term aside as unreliable. A critic pointed out that the same objection applies to the rule itself. The counts below are given for all four combinations.

**Results.**

1. *A 10% lighter strange quark lowers the limit in every case where hyperons are plentiful, under every rule. Where they are few the change is small and its sign depends on the rule.*

| Nucleon set | Hyperon couplings | Highest mass | Strangeness per baryon at its centre | First rule | with the nucleon term | Second rule, hyperons relative to the nucleon | Second rule, every baryon |
|---|---|---|---|---|---|---|---|
| GM1 | one for all | 1.785 | 0.69 | −0.0619 | −0.0510 | −0.0460 | −0.0411 |
| GM2 | one for all | 1.661 | 0.55 | −0.0508 | −0.0420 | −0.0383 | −0.0343 |
| GM3 | one for all | 1.550 | 0.60 | −0.0500 | −0.0409 | −0.0374 | −0.0332 |
| GM1 | quark model | 1.758 | 0.73 | −0.1069 | −0.0945 | −0.0821 | −0.0764 |
| GM1 | quark model with phi | 1.967 | 0.65 | −0.0452 | −0.0340 | −0.0353 | −0.0302 |
| GM1 | the same, other potential depths | 1.987 | 0.61 | −0.0447 | −0.0335 | −0.0350 | −0.0298 |
| GM3 | the same, other potential depths | 1.691 | 0.57 | −0.0471 | −0.0372 | −0.0367 | −0.0322 |
| GM2 | in proportion to mass | 2.047 | 0.18 | −0.0062 | +0.0040 | −0.0048 | −0.0002 |

The count of falls is 8 of 8, 7 of 8, 8 of 8 and 7 of 8 with one case that does not move, since 0.0002 is at the edge of what the calculation resolves. A 10% heavier strange quark raises the limit in 8 of 8 under the first rule, by 0.007 to 0.096.

2. *The nucleon term works against the hyperons.* A lighter nucleon by itself raises the limit in this model: by 0.011 to 0.013 for a 10% lighter strange quark in stars with no hyperons at all when the term is 45.6 MeV, and by 0.005 to 0.006 when it is 21 MeV. In the seven main cases the larger term takes between a ninth and a quarter off the fall. In the eighth it decides the sign. Under the first rule the sign of the eighth case turns at a nucleon term of about 28 MeV, by interpolation, which lies between the two lattice values.

3. *With the mass of the phi moved as well it is 3 of 3.* The three cases that have the phi fall by 0.037 to 0.041 where they fell by 0.045 to 0.047 before.

4. *Over a wide range the limit never turns in seven cases, down to where the model stops being usable.* From half the present strange quark mass to three times, under the first rule, the limit rises at every step, by 0.5 to 1.0 solar masses in all. At three times the present mass the hyperons are nearly gone from the heaviest star and the limit is within 0.0011 of its value without hyperons. At half the mass the limit is between 1.35 and 1.81. Two runs at half the mass were dropped, for different reasons. For GM3 with one coupling the heaviest star lies beyond the 12 nuclear densities the table covers. For GM1 with one coupling the model itself ends first: the effective mass of the nucleon reaches zero before the heaviest star is reached, at 7.8 nuclear densities by the critic's separate code. The low end of the range sits close to that kind of end in other cases too. The heaviest stars at half the mass have centres at 8.3 to 11.8 nuclear densities, and in one of them the nucleon's effective mass at the centre is 0.03 of its free value. In the eighth case the limit stays between 2.035 and 2.076 over the whole range and is not monotonic: at half the mass it is 2.050, which is 0.003 above its present value.

5. *What happens inside.* At the present mass the first hyperon appears at 1.8 to 2.6 times nuclear density. With a 10% lighter strange quark it appears earlier in every case, at 1.6 to 2.4. In the seven main cases the centre of the heaviest star holds 0.55 to 0.73 units of strangeness per baryon. Lighter hyperons replace energetic neutrons sooner, the pressure rises more slowly with density and the star can carry less. This is the known softening by hyperons, shifted by the strange quark mass.

6. *The cases that reach the heavy stars.* [Radio timing has measured](c-pulsar-masses-against-limits.md) 1.937 ± 0.014 for one star and 2.08 ± 0.07 for another. Three of the eight cases have a limit that is not below the first: the two quark model cases with the phi, at 1.967 and 1.987, and the case with few hyperons, at 2.047. Against the second star the two quark model cases lie 1.6 and 1.3 standard errors low. They are one model with two sets of potential depths. So the script adds a case with a stiffer nucleon part from the 2012 paper's family, with an effective mass of 0.65, the quark model couplings and the phi:

| | Stiffer nucleon part, quark model with phi |
|---|---|
| Highest mass | 2.131 |
| The same without hyperons | 2.545 |
| Strangeness per baryon at the centre | 0.65 |
| 10% lighter, first rule | −0.0425 |
| with the nucleon term | −0.0303 |
| second rule, hyperons relative to the nucleon | −0.0333 |
| second rule, every baryon | −0.0277 |
| 10% heavier, first rule | +0.0455 |
| half the mass, first rule | −0.162 |

The response is the same as for GM1 to within about a tenth. This nucleon part is not a set printed in any paper. Its star without hyperons would reach 2.5 solar masses, and whether so stiff a nucleon part agrees with other measurements of neutron stars was not examined. The same nucleon part without the phi gives 1.886 and a fall of 0.102. The printed 1.75 of the second paper belongs to a repulsive Sigma potential. The script gives the same 1.758 for a depth of +40 MeV and of 0, and 1.732 for −40.

7. *The more hyperons lower the limit, the more a lighter strange quark lowers it.* The first paper fixes the hyperons' coupling to the scalar meson at 0.6 of the nucleon's and lets the coupling to the omega follow from the binding of the Lambda. The script repeats this for nine values from 0.4 to 1.2, for GM1 and GM3. Each step keeps the binding of the Lambda at 28 MeV and repels hyperons more strongly at high density. The step at 0.6 is the published case. All columns after the fourth are for the first rule.

| Scalar ratio | Omega ratio | Highest mass, GM1 | Lowered by hyperons | 10% lighter | with the nucleon term | Half the mass |
|---|---|---|---|---|---|---|
| 0.4 | 0.39 | 1.374 | 0.987 | −0.0896 | −0.0792 | −0.485 |
| 0.5 | 0.52 | 1.571 | 0.790 | −0.0778 | −0.0672 | dropped |
| 0.6 | 0.65 | 1.784 | 0.578 | −0.0620 | −0.0511 | dropped |
| 0.7 | 0.78 | 1.991 | 0.370 | −0.0450 | −0.0339 | dropped |
| 0.8 | 0.91 | 2.166 | 0.196 | −0.0310 | −0.0196 | −0.144 |
| 0.9 | 1.04 | 2.286 | 0.075 | −0.0202 | −0.0084 | −0.092 |
| 1.0 | 1.17 | 2.348 | 0.013 | −0.0096 | +0.0028 | −0.048 |
| 1.1 | 1.31 | 2.361 | 0.000 | −0.0006 | +0.0121 | −0.011 |
| 1.2 | 1.44 | 2.361 | 0.000 | 0.0000 | +0.0128 | +0.004 |

Over the 18 steps of the two nucleon parts:

- With a 10% lighter strange quark and hyperon masses alone, the limit falls in 15 steps and does not move in 3. It rises in none. The three are the steps in which hyperons are absent from the heaviest star.
- The fall shrinks along with the amount by which hyperons lower the limit, but more slowly: where hyperons cost the star only 0.013 solar masses, a 10% lighter strange quark still costs it 0.010.
- With the nucleon term the limit falls in 12 steps and rises in 6, by 0.003 to 0.013. The sign turns once hyperons lower the limit by less than a few hundredths of a solar mass.
- At half the strange quark mass, hyperon masses alone, the limit falls in 10 steps and rises in 2, by 0.0035 and 0.0011. Six runs were not usable. The two rises are at the strongest repulsion: hyperons repelled more strongly than nucleons stiffen the matter once a lighter strange quark lets them in.
- GM3 gives the same picture, with falls of 0.079 to 0.008 and no change at the last two steps.

An omega coupling of the hyperons above the nucleon's own, which the last four steps need, is outside what the quark model gives, two thirds, and is used here only to see where the response goes. One more variant belongs here. The eighth case of result 1 takes couplings in proportion to the baryon's mass and holds the printed ratios fixed. If the couplings follow the masses when the masses are moved, which is what that scheme says, the case falls by 0.014 for a 10% lighter strange quark and by 0.092 at half the mass.

![For two nucleon parts and nine strengths of repulsion: the more hyperons lower the limit, the more a 10 percent lighter strange quark lowers it. With hyperon masses alone the change is zero only where hyperons are absent from the heaviest star and is never positive. With the nucleon mass moved as well it turns positive where hyperons matter little.](../../docs/examples/hyperon-repulsion-scan.svg)

8. *What the fall would be worth in black holes is not pinned down: between nothing and about a tenth for a 10% lighter strange quark.* The proposer's chain is that every neutron star heavier than the new limit would be a black hole instead. [Another entry](c-black-hole-gain-lower-limit.md) turns that into numbers from [fitted distributions of neutron star masses](r-ozel-freire-mass-distributions.md) and [the shares of massive stars that leave neutron stars and black holes](r-heger-remnants-by-metallicity.md), and the script applies the same method to the fall found here under the first rule, for the three cases with plentiful hyperons and a limit not below 1.937.

| Case | Strange quark | Limit moves from | to | More black holes on three samples that stand for masses at birth | On two samples of stars that have gained mass |
|---|---|---|---|---|---|
| GM1, quark model with phi | 10% lighter | 1.967 | 1.922 | 0 to 1.1% | 1.6 to 11% |
| | half the mass | | 1.798 | 0 to 8.9% | 14 to 66% |
| the same, other potential depths | 10% lighter | 1.987 | 1.942 | 0 to 0.9% | 1.3 to 9.5% |
| | half the mass | | 1.813 | 0 to 7.7% | 12 to 61% |
| stiffer nucleon part | 10% lighter | 2.131 | 2.089 | 0 to 0.1% | 0.1 to 2.3% |
| | half the mass | | 1.969 | 0 to 1.2% | 1.6 to 17% |

These numbers are a range and not a bound, for three reasons.

- The share of neutron stars near the limit is read from the tails of normal distributions, 2.7 to 8.4 dispersions above the mean for [the samples that stand for birth masses](r-ozel-2012-birth-masses.md) and 1.7 to 3.2 for the other two. The fits were not made to describe the tails. [A study of the history of the 1.937 star](r-tauris-heavy-pulsar-birth-mass.md) concludes that it was born with at least 1.7 ± 0.15 or with about 1.95 solar masses, far above the means of the fits. If that is right, heavy births do occur.
- Which sample stands for the stars that matter is open. A star that grows past a lower limit by taking mass from a companion collapses whatever its mass at birth, so the last column is not to be discounted for holding such stars. But the column applies their distribution to every neutron star, and most neutron stars are not of that kind. How large the share of neutron stars is that gain much mass is not recorded in this ledger. [The second fit to stars near their birth mass](r-ozel-2012-second-fit.md) and the sample of double neutron stars give the low end.
- The remnant shares are from one stellar model.

The higher the limit today, the smaller the gain: for the stiffer nucleon part the whole range is a fifth to a quarter of that for GM1.

**What follows by inference, labelled as this project's reading.**

1. *The step holds where hyperons are plentiful.* In every case computed in which hyperons lower the limit by more than a few hundredths of a solar mass, a lighter strange quark lowers the limit, under both rules and with or without the nucleon term. That is the proposer's step, for hyperons as for kaons in the third calculation. The hyperon models avoid the mixed phase and the kaon potential, but they have an unknown of their own: how strongly hyperons are repelled at high density. Over that one coupling the response runs from 0.09 to nothing (result 7).

2. *Where hyperons matter little, nothing is settled.* The response is then small, of the size of the nucleon term, and its sign depends on which lattice value is taken for the nucleon. In stars without hyperons the nucleon term alone gives a small rise.

3. *What this means for a local maximum, in sign.* The proposal says that small changes leave the number of black holes unchanged or lower it. On the proposer's own chain, in which a lower limit means more black holes, a world whose heaviest neutron stars are softened by plentiful hyperons is not at a maximum in the direction of the strange quark mass: a lighter strange quark would give more. That is a statement inside hadronic mean-field models. It supposes that nothing else that counts for black holes changes with the strange quark mass.

4. *In size.* The gain is somewhere between nothing and about a tenth for a change of a tenth, and smaller the higher the present limit (result 8). If births and growth close to the limit are rare, the gradient is slight and a small cost by another route would cancel it. If they are not rare, it is not slight. This ledger cannot say which. An earlier version of this entry called the gain at most about one hundredth. A critic showed that this rested on reading the tails of fitted distributions as if they were measured.

5. *Slide or switch.* [The proposer's 1997 argument](r-smolin-heavy-pulsar-1997.md) set a limit of about 1.5 with a kaon condensate against one above 2 without, as two states, and [a limit of 1.5 would be worth a factor of 1.1 to 4.8 in black holes](c-black-hole-gain-lower-limit.md). In the models here the limit slides. At half the present strange quark mass it is still 1.80, 1.81 and 1.97 in the three cases of result 8. But sliding is built into this class of model: hyperons enter continuously and there is no first-order transition. A change of phase that this class leaves out, to quark matter for instance, could come with a critical strange quark mass at which the limit drops at once. The critic named a review of strange quark matter. It has since been opened ([what it says about stars](r-madsen-strange-star-mass.md)), and [a fifth calculation](c-strange-quark-matter-mass-limit.md) takes the case of a change of phase to quark matter in the bag model. It finds no jump there either, which follows from how the limit is defined. With the bag constant held fixed it does find something these models lack: a lowest point of the limit as the strange quark mass is varied. With the density of the transition held fixed there is none. So "the limit slides and has no floor" describes these models down to where they stop being usable. It is not a finding about the world.

6. *What a flat response would take.* A local maximum in the strict sense needs a response of zero. With hyperon masses alone that happens here only where hyperons are absent from the heaviest star, and absence at the present mass is not enough: at the step of result 7 where a 10% lighter strange quark does nothing, one of half the mass lowers the limit by 0.011. With the nucleon term nothing computed here is flat. Stars without hyperons respond by +0.005 to +0.013, and the cases with few hyperons respond by a few thousandths with either sign. A zero would take hyperons absent and a nucleon term that is negligible, or two terms that cancel, which the eighth case comes close to under the second rule. The eighth case is weak and not flat. The paper it comes from says its couplings fail to reproduce the binding of the Lambda, and the script finds a Lambda potential of −72.5 MeV for it where the other sets are fitted to −28 and −30. The three flat steps of result 7 keep that binding but need an omega coupling of the hyperons 1.4 to 1.5 times the nucleon's. [The review](r-gal-review-strangeness-neutron-stars.md) describes another route to the same end, a three-body repulsion strong enough to keep hyperons out of neutron stars altogether, and judges it not established. This project has not computed that route.

7. *So the neutron star test reads differently from how the proposer set it up.* The proposer predicted strangeness in neutron stars and a low limit. In these models strangeness in the heaviest stars comes with a response to the strange quark mass that is not zero, and a response that is not zero is what a strict local maximum excludes. Read strictly, the proposal sits better with heavy stars that hold no hyperons. Read with sizes, the test may be weak in both directions, since neither the sharp refutation described in 1997 nor the sharp confirmation that a limit near 1.6 would have been follows from a limit that slides. Which reading applies turns on two things this entry does not settle: how many neutron stars come close to the limit, and whether matter has a transition that these models leave out.

8. *Other routes.* A lighter strange quark might cost black holes by some route that this calculation does not contain. [The proposer's position](r-smolin-mass-limit-2006.md) is that it does not strongly affect the formation of massive stars and supernovas. [Brown, Lee and Rho](r-brown-lee-rho-lowest-limit.md) argue that a limit much below about 1.5 would get in the way of carbon production. On that paper's figure such a cost sets in far below the measured stars. How the cost grows between there and the present limit nobody in this ledger has computed.

**Mirror case.** Had the limit risen with a lighter strange quark, a heavier strange quark would be the change that gives more black holes, and the conclusion for a strict local maximum would be the same. Either sign of a response that is not zero counts the same way. Both signs occur here. Falls: every case with plentiful hyperons. Rises: stars without hyperons with the nucleon term, the eighth case and six steps of the scan with the nucleon term at 45.6 MeV, and the eighth case and two steps of the scan at half the mass. The rises are 0.001 to 0.013 and all belong to cases where hyperons matter little or not at all. None is used in either direction beyond that.

**What this does not show.**

- It does not show that hyperons are present in neutron stars. In [the 2012 paper](r-weissenborn-hyperon-phi-model.md) mean-field models with hyperons reach the measured masses only with an added repulsion among hyperons or with a stiff nucleon part, and [whether the difficulty with hyperons is resolved is open](r-gal-review-strangeness-neutron-stars.md).
- It does not show what a lighter strange quark does to real neutron stars. These are mean-field models with couplings fitted at nuclear density and used at five to eight times that density at the present strange quark mass and at eight to twelve at half of it. Other methods give other equations of state. Three-body forces, quark matter and kaons together with hyperons are not in them. Quark matter is taken up in [the fifth calculation](c-strange-quark-matter-mass-limit.md), without hyperons.
- Both rules are this project's and are first order in the quark mass. The couplings are held fixed. A lighter strange quark would also change meson masses and couplings in ways no source in this ledger prescribes. The variants cover only part of that. Used at half or three times the present mass, a first-order rule is an extrapolation.
- Kaons are left out. On [the first paper's numbers](r-knorren-hyperon-benchmarks.md) they change the limit by 0.01 or less once hyperons are there, with a kaon potential of about 180 MeV.
- The offset from the masses printed in the 1995 paper is unexplained. The critic reports that a further paper, with a crust added to the same model, prints masses for GM1 that this script meets to 0.002. That paper has not been opened by the author and is not in the ledger.
- A lower limit means more black holes only on the proposer's reasoning, which [another calculation in this ledger puts numbers on](c-black-hole-gain-lower-limit.md). Whether anything else changes with the strange quark mass was not examined.
- No one outside this session has recomputed it. The match to the printed masses tests the model at the present strange quark mass. It does not test the rules.

**Added in session 20261224-a33394. The yardstick of the runs with the nucleon term.** The columns above in which the nucleon mass moves as well count the limit in solar masses of our world. A change of the nucleon mass also moves the masses of stars and of collapsing cores, to leading order as its inverse square, so what can bear on the number of black holes is the limit measured against that scale. In [the seventh calculation](c-njl-vector-term-mass-limit.md) the same kind of rule, set against that scale, turned small rises into falls, and under a pure change of scale the nucleon's share would be nil. The columns of this entry have not been recomputed in that way (t-nucleon-mass-scale-reading). The one rise in the table, in the case with few hyperons, comes from the nucleon term and should not be read as a rise against that scale. The columns without the nucleon term are not touched by this.
