# Ten-choice concealed-image protocol: exact sample sizes, two-site rules, robustness and evidence

Independent statistical review. Every number below is printed by a script in `work/` and saved in `work/out/`. Section 11 says which script produces which number and which two methods agree.

## 0. Summary

**Single site.** Test: reject chance when the number of hits X is at least c. With chance 1/10, alternative 1/5, size at most 0.05 and power at least 0.90:

| | n | pass when | exact size | exact power |
|---|---|---|---|---|
| Smallest n that meets the requirement | 109 | X >= 17 | 0.04321 | 0.90092 |
| Smallest n from which every larger n meets it | 121 | X >= 19 | 0.03205 | 0.90556 |

The requirement fails again at n = 111, 112, 113, 114 and 120. The usual normal approximation gives n = 102, where the exact power is 0.8901. It is 7 short of the smallest answer and 19 short of the stable one.

**Two sites.** The phrase "replicated at two sites" has at least ten formal readings and they need between 55 and 147 trials per site. The common shortcut (give each site the single-site design) meets the requirement under no joint reading: if both sites must pass the joint power is 0.812, and if one passing site is enough the joint size is 0.0845.

**Recommendation.** Both sites must pass. Each site runs a fixed 147 eligible trials and passes at 22 or more hits.

| Quantity (recommended rule, 147 per site, cutoff 22) | exact value |
|---|---|
| Per-site size at 1/10 | 0.03627 |
| Per-site power at 1/5 | 0.95248 |
| P(replicated), both sites at chance | 0.00132 |
| P(replicated), one site at chance, other at 1/5 | 0.03454 |
| P(replicated), one site at chance, other site passing with certainty | 0.03627 |
| P(replicated), both sites at 1/5 | 0.90721 |
| P(a failing site rejects 1/5 in a lower-tail test at 0.05) | 1 (cutoffs meet: X <= 21 rejects 1/5) |

The smallest sample for this rule is 135 per site with cutoff 20 (joint power 0.90446) but the requirement then fails at 136 to 140 and at 144 to 146, so 147 is the smallest per-site n that is safe against ending with a few more trials than planned.

**Findings that were not obvious before the calculation.**

1. Exact power goes down as well as up with n. Adding two trials to the smallest valid design (109 to 111) drops power from 0.9009 to 0.8692.
2. A both-must-pass rule calibrated so that its joint size is 0.05 when both sites are at chance needs only 75 trials per site with cutoff 10. That rule says "replicated" with probability 0.2035 when one site is at chance and the other at 1/5, and its weakest passing outcome (10 of 75 at each site) favours chance over 1/5 by a likelihood ratio of 4.26 to 1 (LR = 0.235).
3. A bare pass is weak evidence for 1/5 specifically. The likelihood ratio of 1/5 against 1/10 is 2.58 at 17 of 109 and 1.69 at 22 of 147. In any single binomial test with n of 180 or more, a bare pass favours chance over 1/5. If the two recommended sites were pooled and the total tested at 0.05, totals 39 to 42 of 294 would pass while favouring chance, by 20.1 to 1 at 39.
4. With a correct randomiser the size cannot be damaged by response preferences or by dependence between participants. The fragile part is anything that lets information about the target through. One leaked trial in nine, or five effective options instead of ten, reproduces the alternative exactly. A no-effect hit rate of 0.112 (a leak on 1.3% of trials) already doubles the single-site false-pass probability.
5. A flaw that both sites share is replicated by both sites. The two-site rule protects against site-specific accidents only.
6. Checking for significance after every trial raises the single-site false-pass probability from 0.043 to 0.156 (n up to 109) and from 0.036 to 0.173 (n up to 147).
7. The 109-trial design cannot use a null result. It has an inconclusive zone and a lower-tail test of 1/5 has power 0.873 there. The 135 and 147 designs have no inconclusive zone: every outcome rejects one of the two rates at 0.05.

Report file: `/tmp/claude-0/s/175749385865/scratchpad/round2/three/report.md`. Figure: `fig_sawtooth.svg` beside it.

## 1. Set-up and modelling choices

Each eligible participant gives one hit or miss. The target is uniform on ten images and independent across participants, so with no effect the hits are independent Bernoulli(1/10) and X is Binomial(n, 1/10). Under the alternative X is Binomial(n, 1/5).

Choices I made where the task left room:

1. **Non-randomised test.** The decision is "pass when X >= c" with no coin toss at the boundary. Size is the exact probability at 1/10. A randomised boundary would give n = 106 (section 9) but is not acceptable for a confirmatory claim.
2. **Best cutoff at each n.** "n meets the requirement" means the smallest c with size at most 0.05 has power at least 0.90. Any larger c has less power.
3. **Two answers for n.** "Smallest" is the first n that meets the requirement. "Stable" is the smallest n from which every larger n meets it. Stable answers for the simple cutoff rules are proven and not just scanned: Hoeffding's inequality guarantees the requirement beyond a computable n and the exact scan runs past that point.
4. **Joint size** is computed with both sites at 1/10 (the global null). Because that is not the only null that matters for replication, I also give the probability of "replicated" when exactly one site is at chance.
5. **Joint power** is computed with both sites at 1/5 and the 0.90 applies to the joint rule.
6. **Equal n at both sites** unless stated.
7. **Combination tests** use the exact one-sided binomial p-value of each site.
8. **Dependence** is modelled by beta-binomial clusters (section 4.4). Other dependence structures were not examined.
9. **Optional stopping** means applying the exact 0.05 test for the current n at each look and stopping at the first pass.
10. **Eligibility** is an independent event with probability f per enrolled participant and is fixed before the outcome is known.
11. **Intervals** are Clopper-Pearson. **Likelihood ratios** compare the two point rates 1/5 and 1/10 only. No prior probabilities are used anywhere.

## 2. Single site

Script: `work/s1_single_site.py`, output `work/out/s1_single_site.txt`.

Exact scan of n = 1 to 700. Hoeffding's inequality guarantees the requirement for every n >= 527.6, so the scan is complete.

- Smallest n: **109, pass at X >= 17**, size 0.04320808, power 0.90092295.
- Sample sizes above 109 that fail: **111, 112, 113, 114, 120**.
- Smallest n from which it always holds: **121, pass at X >= 19**, size 0.03205145, power 0.90556085.

Behaviour around the two answers (best cutoff at each n):

| n | c | size | power | meets |
|---|---|---|---|---|
| 102 | 16 | 0.0466 | 0.8901 | no |
| 103 | 17 | 0.0268 | 0.8441 | no |
| 108 | 17 | 0.0401 | 0.8928 | no |
| **109** | 17 | 0.0432 | 0.9009 | yes |
| 110 | 17 | 0.0465 | 0.9085 | yes |
| 111 | 18 | 0.0272 | 0.8692 | no |
| 114 | 18 | 0.0345 | 0.8955 | no |
| 115 | 18 | 0.0372 | 0.9032 | yes |
| 119 | 18 | 0.0496 | 0.9297 | yes |
| 120 | 19 | 0.0297 | 0.8981 | no |
| **121** | 19 | 0.0321 | 0.9056 | yes |
| 127 | 19 | 0.0490 | 0.9414 | yes |
| 128 | 20 | 0.0298 | 0.9146 | yes |

The cause is discreteness. Within a run of n that shares a cutoff the size creeps up toward 0.05 and power rises. When the size would pass 0.05 the cutoff steps up by one hit, the size falls to about 0.03 and power falls with it. The local minima of power are 0.8441 (n = 103), 0.8692 (111), 0.8981 (120), 0.9146 (128), 0.9283 (136), 0.9398 (144), 0.9533 (153). The first minimum above 0.90 is the one at 128, which is why 121 is the stable answer: 121 to 127 are on the rising run after the last failing minimum at 120.

![Exact power against n](fig_sawtooth.svg)

**Normal approximation against the exact answer.**

| Approximation | n it gives | exact cutoff, size and power at that n | meets | short of 109 / of 121 |
|---|---|---|---|---|
| Normal, separate variances | 101.22 -> 102 | 16, 0.0466, 0.8901 | no | 7 / 19 |
| Normal, null variance at both | 77.07 -> 78 | 13, 0.0453, 0.8082 | no | 31 / 43 |
| Normal with continuity correction | 110.99 -> 111 | 18, 0.0272, 0.8692 | no | lands on a failing n; 10 short of 121 |
| Arcsine | 106.33 -> 107 | 17, 0.0371, 0.8842 | no | 2 / 14 |

The normal formula also overstates power where the design is valid: it claims 0.9157 at n = 109 (exact 0.9009) and 0.9353 at n = 121 (exact 0.9056). The continuity-corrected formula is the closest in size but its answer falls in the failing run 111 to 114. No approximation finds either exact answer.

## 3. Two sites

Script: `work/s2_two_site.py`, output `work/out/s2_two_site.txt`. Worst-case columns from `work/s5_worst_cases.py`.

### 3.1 The readings

- **A. Each site separately meets the single-site requirement.** Nothing is said about how the two results combine, so it has to be evaluated under "both pass" (A1) and "at least one passes" (A2).
- **B. Both must pass, and that joint rule has size at most 0.05 when both sites are at chance.** Per-site size may then be as large as sqrt(0.05) = 0.2236 and per-site power must be sqrt(0.90) = 0.9487.
- **C. Both must pass, each site at size at most 0.05, joint power at least 0.90.** This controls the probability of "replicated" at 0.05 whenever at least one site is at chance.
- **K. As C, with per-site power at least 0.95.** Then a failing site also rejects 1/5 at 0.05. It turns out to need the same n as C.
- **D. At least one site passes,** with per-site size 1 - sqrt(0.95) = 0.02532 so that the joint size is at most 0.05.
- **E. Pooled analysis.** One binomial test on the total. E2 is the same test held to 0.05 squared = 0.0025, the joint size that two separate significant studies would have.
- **F, G. Combined p-values.** Fisher (with the chi-square critical value, and with an exactly calibrated threshold) and Stouffer.
- **H. Pooled test plus direction:** the total passes and each site is individually above 1/10.
- **I. Original then replication.** Site 2 runs only if site 1 passes. I2 is a two-stage version: site 1 is stage 1 with a futility stop and the final test is on the pooled total.
- **J. Compatibility.** The original passes and the replication only has to be "not significantly lower" than the original. This reading is in use in the replication literature and is included as a warning.

### 3.2 Summary table

Joint size is with both sites at 1/10. Joint power is with both sites at 1/5. The column "one at chance" is the probability of "replicated" when one site is at 1/10 and the other at 1/5. A prime marks the stable n (smallest n from which the reading is always met).

| id | reading | n per site | cutoff | exact joint size | exact joint power | one at chance | meets 0.05 / 0.90 |
|---|---|---|---|---|---|---|---|
| A1 | each site at single-site design, both must pass | 109 | 17 and 17 | 0.00187 | 0.8117 | 0.0389 | size yes, **power no** |
| A2 | each site at single-site design, either passes | 109 | 17 or 17 | 0.0845 | 0.9902 | 0.9052 | **size no**, power yes |
| A1' | as A1 at stable n | 121 | 19 and 19 | 0.00103 | 0.8200 | | size yes, **power no** |
| A2' | as A2 at stable n | 121 | 19 or 19 | 0.0631 | 0.9911 | | **size no**, power yes |
| B | both pass, joint size 0.05 at global null | 75 | 10 and 10 | 0.04590 | 0.9023 | 0.2035 | yes |
| B' | same, stable | 88 | 12 and 12 | 0.02791 | 0.9093 | | yes |
| C = K | both pass, each site at 0.05 (and per-site power 0.95) | 135 | 20 and 20 | 0.00234 | 0.9045 | 0.0460 | yes |
| **C' = K'** | **same, stable (recommended)** | **147** | **22 and 22** | **0.00132** | **0.9072** | **0.0345** | yes |
| D | either passes, calibrated | 71 | 13 or 13 | 0.04512 | 0.9007 | 0.6920 | yes |
| D' | same, stable | 82 | 15 or 15 | 0.03047 | 0.9056 | | yes |
| E | pooled total at 0.05 | 55 | total >= 17 | 0.04652 | 0.9085 | 0.4879 | yes |
| E' | same, stable | 61 | total >= 19 | 0.03452 | 0.9125 | 0.4681 | yes |
| E-u | pooled, unequal split | 55 + 54 | total >= 17 | 0.04321 | 0.9009 | | yes |
| E2 | pooled total at 0.0025 | 102 | total >= 34 | 0.00215 | 0.9016 | 0.2779 | yes |
| E2' | same, stable | 108 | total >= 36 | 0.00163 | 0.9072 | | yes |
| F | Fisher, chi-square critical value | 62 | p1 p2 <= 0.008705 | 0.03258 | 0.9009 | 0.5616 | yes |
| F' | same, stable within scan to 400 | 65 | p1 p2 <= 0.008705 | 0.03098 | 0.9105 | | yes |
| Fx | Fisher, exactly calibrated | 57 | p1 p2 <= 0.012546 | 0.04720 | 0.9089 | 0.5839 | yes |
| G | Stouffer | 61 | (z1 + z2)/sqrt 2 >= 1.645 | 0.03241 | 0.9065 | 0.4097 | yes |
| G' | same, stable within scan to 90 | 64 | same | 0.02942 | 0.9134 | | yes |
| H | pooled and each site above chance | 56 | total >= 17, each >= 6 | 0.04952 | 0.9055 | 0.3600 | yes |
| H' | same, stable within scan to 90 | 62 | total >= 19, each >= 7 | 0.03615 | 0.9056 | | yes |
| I | original then replication, each at 109 | 109 | 17 then 17 | 0.00187 | 0.8117 | 0.0389 | size yes, **power no** |
| I-K | original then replication at K' | 147 | 22 then 22 | 0.00132 | 0.9072 | 0.0345 | yes |
| I2 | site 1 as stage 1 with futility stop, pooled final test | 55 | site 1 > 4, total >= 17 | 0.04601 | 0.9062 | 0.4110 / 0.4878 | yes |
| J | original passes, replication not significantly lower | 109 | 17, compatibility | 0.03542 | 0.8841 | 0.0432 / 0.4296 | size yes, **power no** |
| J-min | same, smallest n that nominally meets both | 117 | 18, compatibility | 0.03580 | 0.9001 | 0.4169 (site 2 at chance) | nominally yes |
| J' | same at 147 | 147 | 22, compatibility | 0.02887 | 0.9344 | 0.0363 / 0.3345 | nominally yes |

For I2 and J the two entries in "one at chance" are for site 1 at chance and for site 2 at chance. Allowing unequal cutoffs at the two sites does not reduce the n of reading B (the search returns 10 and 10 at 75).

For comparison, pooling two sites that were each sized for separate analysis and testing the total at 0.05 gives cutoff 30 of 218 (size 0.0458, power 0.9935) and cutoff 39 of 294 (size 0.0426, power 0.9990). These cutoffs are 13.8% and 13.3% of trials, below the 14.52% at which the data start to favour 1/5 over 1/10 (section 5).

### 3.3 Detail on the sequence readings

Running site 2 only if site 1 passes does not change any error rate of the matching both-pass rule. It changes the cost.

| Design | joint size | joint power | E[trials], both at chance | E[trials], both at 1/5 | max |
|---|---|---|---|---|---|
| 109 / 17 each | 0.00187 | 0.8117 | 113.7 | 207.2 | 218 |
| 135 / 20 each | 0.00234 | 0.9045 | 141.5 | 263.4 | 270 |
| 147 / 22 each | 0.00132 | 0.9072 | 152.3 | 287.0 | 294 |
| 75 / 10 each (reading B) | 0.04590 | 0.9023 | 91.1 | 146.2 | 150 |
| I2: 55 per site, stop if site 1 has <= 4 hits, else total >= 17 | 0.04601 | 0.9062 | 91.0 | 109.5 | 110 |

Given that the original has passed, the probability that a no-effect replication also passes is the per-site size: 0.0432 for 109 / 17, 0.0363 for 147 / 22 and 0.2142 for 75 / 10. That conditional number is what a reader of a "replicated" claim cares about and it is the strongest argument against reading B.

Two further points on the sequence reading.

- **Winner's curse.** At n = 109 and cutoff 17 a passing original reports on average a hit rate of 0.1654 when the truth is 0.10, 0.1790 when the truth is 0.15 and 0.2072 when the truth is 0.20. A passing original always looks like a moderate effect.
- **Planning the replication on the original's estimate is a different requirement.** If the original just passes with 17 of 109 (0.156) and the replication is sized against 0.156 instead of 1/5 it needs n = 305 (cutoff 40). A same-size replication (109 / 17) would pass with probability 0.5405 if 0.156 were the true rate. For 18 of 109 the figures are n = 228 and 0.6412; for 20 of 109, n = 150 and 0.8050.

Reading J shows what goes wrong when the replication only has to be compatible with the original. At 109 per site its joint size is 0.0354, almost the whole of the original's 0.0432, so the second site adds nearly nothing. When the original is at 1/5 and the replication site is at chance it declares replication with probability 0.4296 (0.3345 at 147 per site). At 117 per site it meets "size at most 0.05 and power at least 0.90" on paper while having this defect, which shows that those two numbers alone do not define a replication rule.

### 3.4 Recommendation and what each reading protects against

**Recommended: K' (both sites must pass; each site 147 fixed eligible trials; pass at 22 or more hits).** Report the pooled estimate, its exact interval and the likelihood ratio as secondary description, not as a second route to success.

Reasons.

1. It is the only family in which the probability of "replicated" is at most 0.05 whenever at least one site has no effect, whatever happens at the other site (0.0363 at most for 147 / 22). Pooled, Fisher, Stouffer and either-passes rules reach 0.28 to 0.91 when one site is at 1/5 and the other at chance, and go to 1 as the effect or artifact at the one site grows.
2. Each site is a complete experiment. With per-site power 0.9525 and size 0.0363 the upper and lower cutoffs meet (pass at 22 or more, reject 1/5 at 21 or fewer), so a failing site is evidence against 1/5 and a split result has a definite reading: one site rejects chance and the other rejects the alternative.
3. The joint power 0.9072 meets the stated 0.90 and every larger n also meets it.
4. Its weakest passing outcome (22 and 22) still favours 1/5 over chance (LR 2.87), unlike reading B, the either-passes rules and the Fisher rules.

Cost: 294 eligible trials against 110 to 122 for a pooled analysis. That is the price of the word "replicated". If cost dominates, run the sites in sequence (expected 152.3 trials when there is no effect) or use the futility designs of section 4.5.

What each reading protects against:

| Reading | Protects against | Does not protect against |
|---|---|---|
| Both pass, each at 0.05 (C, K) | a chance pass at one site; an artifact, error or fraud confined to one site; a real but site-specific effect being called general | a flaw shared by both sites; low power if the effect is smaller than 1/5 or unequal |
| Both pass, joint size 0.05 (B) | a chance pass at both sites together | a single-site artifact (0.2035 to 0.2142); passes on data that favour chance |
| Either passes (A2, D) | missing an effect that exists at only one site | anything site-specific: one lucky or flawed site is enough |
| Pooled (E, E2) | waste: it has the most power per trial for one common rate | one site carrying the result (0.4879 at 1/10 and 1/5, 0.9155 at 1/10 and 0.30) |
| Fisher, Stouffer (F, G) | as pooled, with p-values instead of counts | as pooled; Fisher is the most sensitive to a single extreme site (0.9698 at 1/10 and 0.30) |
| Pooled plus direction (H) | one site carrying the result entirely (bounded by 0.4935) | a moderate single-site effect (0.3600) |
| Sequence (I) | spending site 2's trials after a failed original | order and time effects; site 2 knows the result of site 1 |
| Compatibility (J) | nothing beyond the original's own test | a replication site at chance (0.33 to 0.43) |

## 4. Robustness

### 4.1 Other true rates (both sites the same)

Script: `work/s3a_rates.py`.

Probability that one site passes:

| Design (n / c) | 0.100 | 0.125 | 0.150 | 0.175 | 0.200 | 0.250 | 0.300 |
|---|---|---|---|---|---|---|---|
| 109 / 17 | 0.0432 | 0.1992 | 0.4714 | 0.7366 | 0.9009 | 0.9936 | 0.9998 |
| 121 / 19 | 0.0321 | 0.1752 | 0.4528 | 0.7338 | 0.9056 | 0.9951 | 0.9999 |
| 135 / 20 | 0.0484 | 0.2418 | 0.5609 | 0.8243 | 0.9510 | 0.9986 | 1.0000 |
| 147 / 22 | 0.0363 | 0.2142 | 0.5399 | 0.8196 | 0.9525 | 0.9989 | 1.0000 |

Probability of "replicated" for the main two-site rules:

| Rule | both 0.15 | both 0.20 | both 0.25 |
|---|---|---|---|
| A1 both pass, 109 | 0.2223 | 0.8117 | 0.9872 |
| B both pass, 75 / 10 | 0.4972 | 0.9023 | 0.9913 |
| K both pass, 135 / 20 | 0.3146 | 0.9045 | 0.9972 |
| K' both pass, 147 / 22 | 0.2915 | 0.9072 | 0.9978 |
| D either passes, 71 / 13 | 0.4545 | 0.9007 | 0.9950 |
| E pooled, 55 per site | 0.4875 | 0.9085 | 0.9944 |
| E2 pooled at 0.0025, 102 per site | 0.2796 | 0.9016 | 0.9984 |
| F Fisher, 62 per site | 0.4432 | 0.9009 | 0.9947 |

All designs lose most of their power if the true rate is 0.15. Sample sizes that would be needed if the alternative of interest were 0.15 or 0.25 (exact, Hoeffding-complete):

| Alternative | single site 0.05 / 0.90: first n (c), stable n (c) | both pass, each 0.05, joint power 0.90 | both pass, each 0.05 and power 0.95 |
|---|---|---|---|
| 0.15 | 368 (47), 405 (52) | 466 (58), 496 (62) | 474 (59), 504 (63) |
| 0.20 | 109 (17), 121 (19) | 135 (20), 147 (22) | 135 (20), 147 (22) |
| 0.25 | 55 (10), 59 (11) | 69 (12), 74 (13) | 70 (12), 74 (13) |

The requirement is very sensitive to the alternative: moving from 1/5 to 0.15 multiplies the sample by 3.35 to 3.43.

### 4.2 Unequal rates at the two sites

| Rule | (0.15, 0.25) | (0.15, 0.20) | (0.20, 0.25) | (0.10, 0.30) |
|---|---|---|---|---|
| A1 both pass, 109 | 0.4684 | 0.4247 | 0.8951 | 0.0432 |
| A2 either passes, 109 | 0.9966 | 0.9476 | 0.9994 | 0.9998 |
| B both pass, 75 / 10 | 0.7020 | 0.6697 | 0.9457 | 0.2142 |
| K both pass, 135 / 20 | 0.5601 | 0.5334 | 0.9497 | 0.0484 |
| K' both pass, 147 / 22 | 0.5393 | 0.5142 | 0.9514 | 0.0363 |
| D either passes, 71 / 13 | 0.9476 | 0.7672 | 0.9777 | 0.9915 |
| E pooled, 55 per site | 0.9103 | 0.7508 | 0.9746 | 0.9155 |
| E2 pooled at 0.0025 | 0.9033 | 0.6515 | 0.9839 | 0.9087 |
| F Fisher, 62 per site | 0.9250 | 0.7420 | 0.9754 | 0.9698 |
| H pooled plus direction | 0.8284 | 0.7248 | 0.9632 | 0.4863 |

A both-pass rule is governed by the weaker site. With rates 0.15 and 0.25 (average 0.20) the recommended rule declares replication with probability 0.54, while the pooled rules keep about 0.91. The same pooled and Fisher rules give 0.91 to 0.97 when the rates are 0.10 and 0.30, which is a single-site effect. Which behaviour is right depends on whether "replicated" is meant to say that the effect is present at each site. I read it that way.

### 4.3 The chance rate is not exactly 1/10

Script: `work/s3b_chance_rate.py`.

**What cannot go wrong.** The no-effect hit probability is the sum over images of P(target = i) times P(response = i). With uniform targets this is exactly 1/10 for every response distribution, however lopsided. Stronger: with independent uniform targets the hit count is exactly binomial for any set of responses, dependent or not (checked by brute force over all target assignments in a small case). Response preferences alone cannot inflate the size.

**Non-uniform target use combined with response preferences.** If one image is the target with probability a and is chosen with probability b (others uniform) the hit rate is ab + (1-a)(1-b)/9:

| a \ b | 0.10 | 0.20 | 0.30 | 0.50 | 1.00 |
|---|---|---|---|---|---|
| 0.10 | 0.1000 | 0.1000 | 0.1000 | 0.1000 | 0.1000 |
| 0.12 | 0.1000 | 0.1022 | 0.1044 | 0.1089 | 0.1200 |
| 0.15 | 0.1000 | 0.1056 | 0.1111 | 0.1222 | 0.1500 |
| 0.20 | 0.1000 | 0.1111 | 0.1222 | 0.1444 | 0.2000 |
| 0.30 | 0.1000 | 0.1222 | 0.1444 | 0.1889 | 0.3000 |

If half the images are over-used as targets by a factor 1+e and responses favour the same half by a factor 1+g, the rate is (1 + eg)/10: 0.104 for e = g = 0.2, 0.109 for 0.3, 0.125 for 0.5. The upper bound is the largest single target probability.

**Partial leakage.** If the target is known on a fraction L of trials and guessed otherwise the rate is L + (1-L)/10. L = 0.01 gives 0.109, L = 0.02 gives 0.118, L = 0.05 gives 0.145, and **L = 1/9 gives exactly 1/5**.

**Fewer effective options.** If only k of the ten options are plausible the rate is 1/k: 0.1111, 0.125, 0.1429, 0.1667 for k = 9, 8, 7, 6, and **exactly 1/5 for k = 5**. If on half the trials two decoys can be ruled out the rate is 0.1125.

**Effect on the single-site false-pass probability:**

| No-effect rate | 0.100 | 0.105 | 0.110 | 0.1111 | 0.120 | 0.125 | 0.130 | 0.1429 | 0.150 | 0.1667 | 0.200 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| leak fraction L | 0 | 0.0056 | 0.0111 | 0.0123 | 0.0222 | 0.0278 | 0.0333 | 0.0476 | 0.0556 | 0.0741 | 0.1111 |
| 109 / 17 | 0.0432 | 0.0629 | 0.0881 | 0.0945 | 0.1564 | 0.1992 | 0.2472 | 0.3880 | 0.4714 | 0.6570 | 0.9009 |
| 121 / 19 | 0.0321 | 0.0487 | 0.0709 | 0.0766 | 0.1340 | 0.1752 | 0.2225 | 0.3658 | 0.4528 | 0.6493 | 0.9056 |
| 135 / 20 | 0.0484 | 0.0724 | 0.1036 | 0.1116 | 0.1887 | 0.2418 | 0.3006 | 0.4673 | 0.5609 | 0.7515 | 0.9510 |
| 147 / 22 | 0.0363 | 0.0566 | 0.0841 | 0.0913 | 0.1630 | 0.2142 | 0.2723 | 0.4421 | 0.5399 | 0.7421 | 0.9525 |

The false-pass probability reaches 0.10 at a no-effect rate of 0.1120 (109 / 17) or 0.1124 (147 / 22), which is a leak on 1.3% to 1.4% of trials. It reaches 0.50 at 0.1524 and 0.1471.

**A shared bias replicates.** If the same no-effect rate h applies at both sites the probability of "replicated" is:

| Rule | h = 0.10 | 0.11 | 0.12 | 0.125 | 0.1429 | 0.15 | 0.1667 | 0.20 |
|---|---|---|---|---|---|---|---|---|
| K' both pass, 147 / 22 | 0.0013 | 0.0071 | 0.0266 | 0.0459 | 0.1955 | 0.2915 | 0.5507 | 0.9072 |
| B both pass, 75 / 10 | 0.0459 | 0.0955 | 0.1701 | 0.2163 | 0.4134 | 0.4972 | 0.6768 | 0.9023 |
| E pooled, 55 per site | 0.0465 | 0.0941 | 0.1654 | 0.2099 | 0.4032 | 0.4875 | 0.6723 | 0.9085 |
| A2 either passes, 109 | 0.0845 | 0.1685 | 0.2883 | 0.3587 | 0.6255 | 0.7206 | 0.8824 | 0.9902 |

The recommended rule has a real margin here that the others lack: its joint size stays under 0.05 up to a shared no-effect rate of about 0.125. It has no margin against a bias the size of the effect.

**Designing against a bounded bias.** If the test must hold size 0.05 against a no-effect rate as high as h_max, with the alternative kept at 1/5:

| h_max | single site, power 0.90: first n (c), stable n (c) | power 0.95: first n (c), stable n (c) |
|---|---|---|
| 0.100 | 109 (17), 121 (19) | 135 (20), 147 (22) |
| 0.105 | 121 (19), 132 (21) | 158 (24), 170 (26) |
| 0.110 | 138 (22), 149 (24) | 176 (27), 187 (29) |
| 0.120 | 182 (30), 193 (32) | 227 (36), 243 (39) |
| 0.125 | 204 (34), 221 (37) | 260 (42), 277 (45) |
| 0.1429 | 372 (65), 399 (70) | 474 (81), 495 (85) |

Allowing for a no-effect rate of 0.11 costs 23% to 30% more trials. Allowing for 0.125 nearly doubles the sample (1.83 to 1.93 times).

### 4.4 Trials that are not independent

Script: `work/s3c_dependence.py`.

Two facts first. With independent uniform targets, dependence between participants' responses does not change the size at all. And independent participants with different individual hit probabilities still give an exactly binomial count, so varying ability does not matter with one trial per person.

Dependence matters in two cases: when randomisation is broken (several participants share one target and respond alike), which inflates the size, and when a real effect varies by session, experimenter or day, which lowers power. Model: clusters of size m, intraclass correlation rho, cluster hit probability Beta-distributed.

Design 147 / 22, per-site false-pass probability with broken randomisation (mean rate 1/10):

| cluster size m | rho = 0 | 0.01 | 0.02 | 0.05 | 0.10 | 0.20 |
|---|---|---|---|---|---|---|
| 2 | 0.0363 | 0.0370 | 0.0378 | 0.0400 | 0.0436 | 0.0506 |
| 5 | 0.0363 | 0.0392 | 0.0422 | 0.0508 | 0.0645 | 0.0888 |
| 10 | 0.0363 | 0.0429 | 0.0494 | 0.0677 | 0.0942 | 0.1343 |
| 147 (whole site) | 0.0363 | 0.1216 | 0.1671 | 0.2232 | 0.2465 | 0.2432 |

Design 147 / 22, per-site power with a clustered real effect (mean rate 1/5):

| cluster size m | rho = 0 | 0.01 | 0.02 | 0.05 | 0.10 | 0.20 |
|---|---|---|---|---|---|---|
| 2 | 0.9525 | 0.9517 | 0.9509 | 0.9484 | 0.9443 | 0.9362 |
| 5 | 0.9525 | 0.9493 | 0.9460 | 0.9364 | 0.9207 | 0.8917 |
| 10 | 0.9525 | 0.9453 | 0.9381 | 0.9173 | 0.8857 | 0.8348 |
| 147 (whole site) | 0.9525 | 0.8514 | 0.7862 | 0.6800 | 0.5944 | 0.5045 |

For 109 / 17 the pattern is the same (size 0.0590 and power 0.8793 at m = 5, rho = 0.05). The last row is a site-level random effect and it is by far the worst: a site-to-site standard deviation in the hit rate of only 0.04 (rho = 0.01) lowers per-site power from 0.95 to 0.85. That is the unequal-rates problem of section 4.2 in another form.

With the same clustering at both sites the joint power of the recommended rule is 0.8769 for m = 5, rho = 0.05 and 0.8414 for m = 10, rho = 0.05. Per-site n that restores power 0.95 under a clustered real effect, keeping the valid binomial cutoff: 160 (m = 5, rho = 0.05), 180 (m = 10, rho = 0.05), 175 (m = 5, rho = 0.10), 200 (m = 10, rho = 0.10). These are less than the design-effect rule 147 x (1 + (m-1) rho) would suggest (176, 213, 206, 279) because only the variance under the alternative is inflated.

### 4.5 Optional stopping

Script: `work/s3d_stopping.py`.

Probability of ever reaching nominal significance:

| Looking scheme | at chance | at 1/5 |
|---|---|---|
| fixed n = 109, one look | 0.0432 | 0.9009 |
| two looks: 55 and 109 | 0.0697 | 0.9147 |
| three looks: 36, 73, 109 | 0.0654 | 0.9132 |
| every 10 trials up to 109 | 0.1192 | 0.9331 |
| after every trial from 10 to 109 | 0.1559 | 0.9445 |
| fixed 109 then 10 more at a time up to 149 | 0.0706 | 0.9703 |
| fixed 109 then one at a time up to 218 | 0.1112 | 0.9966 |
| after every trial from 10 to 218 | 0.1979 | 0.9973 |
| after every trial from 10 to 545 | 0.2525 | 1.0000 |
| fixed n = 147, one look | 0.0363 | 0.9525 |
| two looks: 74 and 147 | 0.0544 | 0.9581 |
| every 10 trials up to 147 | 0.1333 | 0.9736 |
| after every trial from 10 to 147 | 0.1735 | 0.9797 |
| fixed 147 then 10 more at a time up to 187 | 0.0651 | 0.9879 |
| after every trial from 10 to 735 | 0.2699 | 1.0000 |

Even one extra look breaks the 0.05. If both sites peek after every trial the recommended rule's false-replication probability with one site at chance rises from 0.0363 to 0.1735.

A legitimate way to save trials is a two-stage design that stops only for futility. Exact designs found by search and then confirmed exactly:

| Requirement | Design | size | power | P(stop early) at chance | E[n] at chance | E[n] at 1/5 |
|---|---|---|---|---|---|---|
| 0.05 / 0.90, smallest maximum n | 70 trials, stop if <= 6 hits, else 109 and pass at >= 17 | 0.04298 | 0.90001 | 0.4418 | 91.8 | 108.7 |
| 0.05 / 0.90, smallest expected n at chance | 47 trials, stop if <= 5, else 130 and pass at >= 19 | 0.04822 | 0.90181 | 0.6714 | 74.3 | 124.2 |
| 0.05 / 0.95, smallest maximum n | 93 trials, stop if <= 9, else 135 and pass at >= 20 | 0.04794 | 0.95008 | 0.5459 | 112.1 | 134.8 |
| 0.05 / 0.95, smallest expected n at chance | 71 trials, stop if <= 8, else 164 and pass at >= 23 | 0.04947 | 0.95009 | 0.7225 | 96.8 | 160.4 |

In the two "smallest expected n" designs the futility stop is binding: if it is ignored and all trials are always run the size becomes 0.0596 and 0.0612. In the two "smallest maximum n" designs ignoring the stop leaves the size at 0.0432 and 0.0484. These designs sit on the edge of the power requirement and inherit the saw-tooth, so the stage sizes must be hit exactly.

### 4.6 Enrollment when only a fraction f of participants yields an eligible trial

Script: `work/s3e_enrollment.py`.

Recommended rule: **enrol until exactly n eligible trials are in hand, then stop.** This is not optional stopping in the harmful sense as long as eligibility is settled without knowledge of the outcome. Enrollment is then negative binomial with

- mean **n / f**,
- standard deviation sqrt(n(1-f)) / f.

If enrollment E has to be fixed in advance so that at least n eligible trials arrive with a given assurance, the smallest E is approximately

E(f) = [ ( z sqrt(1-f) + sqrt(z^2 (1-f) + 4n) ) / 2 ]^2 / f, with z = 1.2816 for 90% and 1.6449 for 95%.

Exact values per site (double them for two sites):

| f | n = 109: mean, E for 90%, E for 95% | n = 121 | n = 135 | n = 147 |
|---|---|---|---|---|
| 1.00 | 109, 109, 109 | 121, 121, 121 | 135, 135, 135 | 147, 147, 147 |
| 0.80 | 136.2, 144, 146 | 151.2, 159, 162 | 168.8, 177, 180 | 183.8, 193, 195 |
| 0.50 | 218, 237, 243 | 242, 262, 268 | 270, 291, 298 | 294, 316, 323 |
| 0.30 | 363.3, 401, 413 | 403.3, 443, 455 | 450, 492, 505 | 490, 534, 547 |
| 0.20 | 545, 606, 624 | 605, 669, 688 | 675, 742, 763 | 735, 805, 827 |
| 0.10 | 1090, 1219, 1258 | 1210, 1346, 1387 | 1350, 1493, 1537 | 1470, 1619, 1664 |
| 0.05 | 2180, 2445, 2525 | 2420, 2699, 2783 | 2700, 2994, 3083 | 2940, 3247, 3340 |
| 0.02 | 5450, 6122, 6327 | 6050, 6758, 6973 | 6750, 7497, 7723 | 7350, 8129, 8364 |

The closed form is within 0.66% of the exact values in every cell computed (for example 1625.0 against 1619 for n = 147, f = 0.10, 90%).

If instead enrollment is fixed at n / f and whatever number of eligible trials arrives is analysed with the exact cutoff for that number, the size stays below 0.05 (0.037 to 0.039) but power becomes an average over the saw-tooth: 0.884 to 0.885 for a target of 109 (below the requirement) and 0.953 for a target of 147. The probability of ending with fewer than the target is 0.47 to 0.49.

If eligibility is decided with knowledge of the outcome the design fails. Dropping a fraction g of misses as "not eligible" turns the no-effect rate into 0.1 / (0.1 + 0.9(1-g)): g = 0.10 gives 0.1099 and a false-pass probability of 0.0875 (109 / 17) or 0.0834 (147 / 22); g = 0.20 gives 0.1220 and 0.17 to 0.18; g = 5/9 reproduces 1/5 exactly.

## 5. Evidence, separately from power

Script: `work/s4_evidence.py`. No prior probabilities are used.

The likelihood ratio of 1/5 against 1/10 at x hits in n trials is LR = 2^x (8/9)^(n-x). It exceeds 1 exactly when x/n > ln(9/8) / ln(9/4) = 0.145244. Each further hit multiplies it by 2.25.

**n = 109, pass at 17; the lower-tail test rejects 1/5 at 14 or fewer.**

| x | x/n | P(X >= x) at 1/10 | P(X <= x) at 1/5 | LR | 95% interval | one-sided 95% lower / upper | reading |
|---|---|---|---|---|---|---|---|
| 14 | 0.1284 | 0.1992 | 0.0353 | 0.226 | 0.0720 to 0.2061 | 0.0793 / 0.1935 | fails; favours chance; rejects 1/5 |
| 15 | 0.1376 | 0.1271 | 0.0611 | 0.509 | 0.0791 to 0.2168 | 0.0868 / 0.2040 | fails; favours chance; inconclusive |
| 16 | 0.1468 | 0.0763 | 0.0991 | 1.146 | 0.0863 to 0.2274 | 0.0943 / 0.2144 | **fails but favours 1/5**; inconclusive |
| 17 | 0.1560 | 0.0432 | 0.1510 | 2.579 | 0.0936 to 0.2379 | 0.1019 / 0.2247 | passes |
| 18 | 0.1651 | 0.0231 | 0.2174 | 5.803 | 0.1009 to 0.2484 | 0.1095 / 0.2350 | passes |
| 19 | 0.1743 | 0.0116 | 0.2968 | 13.06 | 0.1083 to 0.2587 | 0.1173 / 0.2452 | passes |
| 20 | 0.1835 | 0.0056 | 0.3862 | 29.38 | 0.1158 to 0.2691 | 0.1250 / 0.2553 | passes |

**n = 147, pass at 22; the lower-tail test rejects 1/5 at 21 or fewer.**

| x | x/n | P(X >= x) at 1/10 | P(X <= x) at 1/5 | LR | 95% interval | one-sided 95% lower / upper | reading |
|---|---|---|---|---|---|---|---|
| 20 | 0.1361 | 0.0971 | 0.0291 | 0.334 | 0.0851 to 0.2023 | 0.0920 / 0.1915 | fails; favours chance; rejects 1/5 |
| 21 | 0.1429 | 0.0607 | 0.0475 | 0.752 | 0.0907 to 0.2100 | 0.0978 / 0.1992 | fails; favours chance; rejects 1/5 |
| 22 | 0.1497 | 0.0363 | 0.0739 | 1.693 | 0.0962 to 0.2178 | 0.1035 / 0.2068 | passes |
| 23 | 0.1565 | 0.0207 | 0.1097 | 3.809 | 0.1018 to 0.2255 | 0.1094 / 0.2143 | passes |
| 24 | 0.1633 | 0.0113 | 0.1559 | 8.570 | 0.1075 to 0.2331 | 0.1152 / 0.2219 | passes |
| 25 | 0.1701 | 0.0059 | 0.2128 | 19.28 | 0.1132 to 0.2407 | 0.1211 / 0.2294 | passes |
| 26 | 0.1769 | 0.0030 | 0.2795 | 43.38 | 0.1189 to 0.2483 | 0.1270 / 0.2368 | passes |

The same tables for n = 121 and n = 135 are in the output file. At n = 121 the cutoff 19 has LR 3.18 and count 18 fails with LR 1.41. At n = 135 the cutoff 20 has LR 1.37 and count 19 fails with LR 0.61.

**What a passing result says about the hit rate.** By construction a pass means the one-sided 95% lower limit is above 1/10 (0.1019 at 17 of 109, 0.1035 at 22 of 147). It says little more. At the cutoff the two-sided 95% interval runs from below 1/10 to above 1/5 (0.0936 to 0.2379 and 0.0962 to 0.2178), so a bare pass is compatible with almost any rate from chance to somewhat above the alternative, and the likelihood ratio is 2.6 or 1.7. A pass by a margin is different: four hits above the cutoff multiply the LR by 25.63.

**Counts that pass while favouring chance, or the reverse.**

- In the four per-site designs no passing count favours chance. Counts that **fail while favouring 1/5** are 16 of 109 (LR 1.15) and 18 of 121 (LR 1.41). There are none at 135 or 147.
- A bare pass favours chance over 1/5 for the first time at n = 152 and for every n from 180 on. For n >= 800 this is guaranteed by a bound and below 800 it was checked exactly. This is the usual conflict between a fixed-level test and a likelihood comparison in large samples and it bites here at quite small samples.
- So pooled analyses of larger totals pass on data that favour chance. Pooling the two recommended sites (294 trials, cutoff 39): totals 39 to 42 pass while LR < 1 (LR = 0.0497 at 39), and totals 39 to 47 reject both chance and 1/5. Such a result says the rate is between the two.
- Weakest passing outcome of each two-site rule (LR for both sites at 1/5 against both at 1/10):

| Rule | weakest passing outcome | joint LR |
|---|---|---|
| A1 both pass, 109 / 17 | (17, 17) | 6.65 |
| K both pass, 135 / 20 | (20, 20) | 1.89 |
| K' both pass, 147 / 22 | (22, 22) | 2.87 |
| E pooled, 55 per site | total 17 of 110 | 2.29 |
| E2 pooled at 0.0025 | total 34 of 204 | 34.6 |
| G Stouffer | (7, 12) | 2.82 |
| H pooled plus direction | (6, 11) | 1.81 |
| **B both pass, 75 / 10** | (10, 10) | **0.235** |
| **D either passes, 71 / 13** | (0, 13) | **0.0021** |
| **A2 either passes, 109 / 17** | (0, 17) | **0.0000069** |
| **F Fisher** | (0, 13) | **0.0172** |
| **Fx Fisher, calibrated** | (0, 12) | **0.0248** |
| **J compatibility, 109** | (17, 8) | **0.0045** |

The rules in bold can declare replication on data that favour "both sites at chance" over "both sites at 1/5". For D, A2 and F the outcome is one strong site and one empty site, which is evidence of a difference between sites and not of a common effect.

**Sample for a null result to count against the alternative.** Lower-tail test: reject "rate at least 1/5" when X <= d, with P(X <= d) at most 0.05 at 1/5, and require this to happen with given probability when the rate is 1/10.

| Requirement | smallest n (d), size, power | stable n (d), size, power | n above the smallest that fail |
|---|---|---|---|
| power 0.90 | 112 (15), 0.0467, 0.9078 | 124 (17), 0.0460, 0.9311 | 114 to 117, 122, 123 |
| power 0.95 | 135 (19), 0.0490, 0.9516 | 147 (21), 0.0475, 0.9637 | 136 to 140, 144 to 146 |

**Three zones at a single site.**

| n | pass at | rejects 1/5 at | inconclusive counts | at 1/10: pass, inconclusive, reject 1/5 | at 1/5: pass, inconclusive, reject 1/5 |
|---|---|---|---|---|---|
| 109 | >= 17 | <= 14 | 15, 16 | 0.0432, 0.0839, 0.8729 | 0.9009, 0.0638, 0.0352 |
| 121 | >= 19 | <= 16 | 17, 18 | 0.0321, 0.0632, 0.9047 | 0.9056, 0.0591, 0.0354 |
| 135 | >= 20 | <= 19 | none | 0.0484, 0, 0.9516 | 0.9510, 0, 0.0490 |
| 147 | >= 22 | <= 21 | none | 0.0363, 0, 0.9637 | 0.9525, 0, 0.0475 |

**Separating the two rates in both directions.**

- Both one-sided tests with size at most 0.05 and power at least 0.90 at the same n: smallest n = 118, always from n = 124 (120, 122 and 123 fail).
- One cutoff with no inconclusive zone (size at most 0.05 and type II error at most 0.05): smallest n = **135**, always from n = **147**. This is the same design as reading K, which is why I recommend it.

**Likelihood-based planning.** Probability that the data give strong evidence in the right direction (LR >= k for 1/5, LR <= 1/k for chance):

| n | k = 8: at 1/5 | k = 8: at 1/10 | k = 32: at 1/5 | k = 32: at 1/10 |
|---|---|---|---|---|
| 109 | 0.7826 | 0.8008 | 0.6138 | 0.5920 |
| 121 | 0.7979 | 0.8486 | 0.7254 | 0.6762 |
| 135 | 0.8333 | 0.8727 | 0.7714 | 0.7255 |
| 147 | 0.8903 | 0.8517 | 0.7872 | 0.7838 |
| 220 | 0.9486 | 0.9494 | 0.8990 | 0.8894 |
| 294 | 0.9764 | 0.9811 | 0.9664 | 0.9574 |

The probability of strong evidence in the wrong direction is at most 0.020 for k = 8 and at most 0.005 for k = 32 in every row. A sample that gives LR of at least 8 in the right direction with probability 0.90 under both rates is n = 171 (always from 177). For LR of at least 32 it is n = 216 (always from 230). If the rate is common to both sites, the two recommended sites together (294 trials) give 0.976 to 0.981 for k = 8 and 0.957 to 0.966 for k = 32.

## 6. Worst cases

Script: `work/s5_worst_cases.py`.

**Exactly one site at chance, the other at 1/5.** See the column "one at chance" in section 3.2. In short: both-pass rules at 0.05 per site give 0.035 to 0.046; reading B gives 0.2035; pooled and combination rules give 0.28 to 0.58; either-passes rules give 0.69 to 0.91.

Full outcome table for the recommended rule (147 / 22):

| Site rates | both pass | exactly one passes | neither passes |
|---|---|---|---|
| (0.10, 0.10) | 0.00132 | 0.06990 | 0.92878 |
| (0.10, 0.20) | 0.03454 | 0.91966 | 0.04580 |
| (0.15, 0.15) | 0.29150 | 0.49681 | 0.21169 |
| (0.20, 0.20) | 0.90721 | 0.09053 | 0.00226 |
| (0.25, 0.25) | 0.99777 | 0.00223 | 0.00000 |

A split result is the most likely outcome by far when one site has the effect and the other does not, and it occurs with probability 0.09 when both have it. The protocol should say in advance that a split counts as "not replicated".

**No real effect, an artifact inflates the hit rate at one site to q.**

| Rule | q = 0.15 | 0.20 | 0.25 | 0.30 | 0.50 | q = 1 (worst case) | q at which P = 0.5 |
|---|---|---|---|---|---|---|---|
| A1 both pass, 109 / 17 | 0.0204 | 0.0389 | 0.0429 | 0.0432 | 0.0432 | 0.0432 | never |
| K both pass, 135 / 20 | 0.0271 | 0.0460 | 0.0483 | 0.0484 | 0.0484 | 0.0484 | never |
| **K' both pass, 147 / 22** | 0.0196 | 0.0345 | 0.0362 | 0.0363 | 0.0363 | **0.0363** | never |
| B both pass, 75 / 10 | 0.1511 | 0.2035 | 0.2133 | 0.2142 | 0.2142 | 0.2142 | never |
| A2 either passes, 109 / 17 | 0.4943 | 0.9052 | 0.9939 | 0.9998 | 1.0000 | 1.0000 | 0.1505 |
| D either passes, 71 / 13 | 0.2783 | 0.6920 | 0.9307 | 0.9915 | 1.0000 | 1.0000 | 0.1763 |
| E pooled, 55 per site | 0.2093 | 0.4879 | 0.7551 | 0.9155 | 1.0000 | 1.0000 | 0.2020 |
| E2 pooled at 0.0025 | 0.0488 | 0.2779 | 0.6546 | 0.9087 | 1.0000 | 1.0000 | 0.2295 |
| F Fisher, 62 per site | 0.2060 | 0.5616 | 0.8525 | 0.9698 | 1.0000 | 1.0000 | 0.1917 |
| G Stouffer, 61 per site | 0.1660 | 0.4097 | 0.6732 | 0.8611 | 0.9982 | 0.9984 | 0.2165 |
| H pooled plus direction | 0.1936 | 0.3600 | 0.4552 | 0.4863 | 0.4935 | 0.4935 | never |
| I2 two-stage, artifact at site 2 | 0.1957 | 0.4110 | 0.5683 | 0.6344 | 0.6549 | 0.6549 | 0.2244 |
| I2 two-stage, artifact at site 1 | 0.2092 | 0.4878 | 0.7551 | 0.9155 | 1.0000 | 1.0000 | |
| J compatibility 109, artifact at site 1 | 0.3362 | 0.4296 | 0.1944 | 0.0460 | 0.0000 | 0.0000 | |

Only the both-pass rules with per-site size at most 0.05 keep a one-site artifact under 0.05 however large it is. For the pooled, Fisher and Stouffer rules a one-site artifact about the size of the hypothesised effect (0.19 to 0.23) is enough to produce "replicated" half the time. Adding the direction condition (H) caps the damage at 0.4935 and no lower. The pooled test at the stricter level 0.0025 does not help: it is as exposed as the others once q reaches 0.25 to 0.30.

**An artifact at both sites** is not a worst case that any two-site rule handles (section 4.3).

## 7. Transfer: assumptions needed to carry these numbers to a real study

Numbers in this section are from `work/s3b_chance_rate.py`, `work/s3c_dependence.py`, `work/s3d_stopping.py`, `work/s3e_enrollment.py`, `work/s6_transfer.py` and `work/s7_next_test.py`.

| # | Assumption | If violated | How to detect |
|---|---|---|---|
| 1 | Each target is drawn uniformly from the ten images | No-effect rate rises toward the largest target probability when responses favour the over-used image (0.122 for a = 0.20, b = 0.30). Size 0.16 at a rate of 0.12 | Audit the generator offline. Detecting one image used at 0.12 instead of 0.10 takes about 2,100 to 2,200 draws; at 0.105 about 31,500 to 31,900. The study's own 294 targets cannot show it. Log the seed and the draw |
| 2 | Targets are independent across participants (no shared target, no balancing that can be tracked) | Hits become correlated if participants respond alike: per-site size 0.05 to 0.13 (147 / 22) for clusters of 5 to 10 with rho 0.05 to 0.20 | Inspect the assignment log for repeats and patterns; compare hit-rate variance between sessions with binomial variance |
| 3 | No normal route from target to response (no leakage, no cueing, blind staff, blind interviewer) | One leaked trial in nine equals the alternative. A leak on 1.3% of trials doubles the false-pass probability | Control arm or leak audit (section 8). About 2,100 control trials detect a rate of 0.12; 370 to 400 detect 0.15; the eligible trials alone cannot |
| 4 | All ten options are equally plausible before the fact (ten effective options) | Rate becomes 1/k: 0.125 for k = 8, 0.2 for k = 5 | Pre-test the image sets on people with no access to the target; in the study, check that controls choose the target at 1/10 and spread their choices |
| 5 | One forced choice per participant, recorded and locked before the target is revealed; no second guess, no abstention | A second guess doubles the no-effect rate to 0.2, which the design passes with probability 0.90 to 0.95 per site. Outcome-dependent abstention acts like item 6 | Time-stamped response commitment; audit trail |
| 6 | Eligibility is settled without knowledge of the outcome and every eligible trial is analysed | Dropping 10% of misses gives a rate of 0.110 and a false-pass probability of 0.083 to 0.088; 20% gives 0.17 to 0.18 | Eligibility decision time-stamped before unblinding; full flow of participants reported; hit rate among excluded trials |
| 7 | n is fixed in advance and there are no interim looks | Size 0.054 to 0.070 with one extra look, 0.156 to 0.173 with a look after every trial | Pre-registration of n and cutoff; custody of the data by someone who does not run sessions |
| 8 | The realised n equals the planned n | Power moves along the saw-tooth. With the cutoff re-derived for the realised n, per-site power is below 0.95 at 144 to 146 and joint power is 0.883 to 0.8997 there. With the cutoff kept at 22, size exceeds 0.05 from n = 153 (0.0528) | Register a table of cutoffs by n; plan for 147 to 152, where either policy gives size at most 0.05 and joint power at least 0.9072 |
| 9 | Hits are scored and recorded without error | Recording 1% of misses as hits gives a rate of 0.109 and a false-pass probability of 0.078 to 0.083; 5% gives 0.41 to 0.47 | Automated scoring; independent logging of target and response; double entry; cryptographic commitment of both before comparison |
| 10 | The analysis is the registered one | Reporting whichever of "either site passes" or "pooled total passes" succeeds gives 0.0845 at chance (147 per site) against 0.0013 for the registered rule. Counting a significant deficit as a success adds 0.033 to 0.036 per site | Pre-registration of the rule, the cutoffs and the handling of a split result |
| 11 | The two sites are independent in everything that could go wrong (staff, materials, generator, software, data handling) | A shared flaw replicates: P(replicated) is 0.29 at a shared no-effect rate of 0.15 and 0.91 at 0.20 | Cannot be seen in the hit counts. Requires a deliberately different implementation at each site and a cross-site audit |
| 12 | The true rate under the alternative is 1/5 at both sites | At 0.15 the recommended rule has power 0.29; at (0.15, 0.25) 0.54. The alternative 0.15 would need 504 per site | Not detectable in advance. Choose the alternative as the smallest rate worth detecting and report the interval |
| 13 | A real effect does not vary by session, experimenter or day | Power loss, not size: 0.94 to 0.89 per site for clusters of 5 to 10 with rho 0.05 to 0.10 | Record session and experimenter; examine between-cluster variance; inflate n (160 to 200 per site) if this is expected |
| 14 | Participants are distinct people | Size is unaffected if each trial has its own independent target. Power and generality are affected | Identity checks at enrollment |
| 15 | The eligibility fraction f is as assumed | Enrollment scales as 1/f: 1,470 expected per site at f = 0.10, 2,940 at f = 0.05 | Monitor f during enrollment; this is allowed because it does not involve outcomes |
| 16 | One-sided question | A two-sided reading needs a different cutoff | State it in the registration |

Items 3, 4, 6 and 9 all act by raising the no-effect hit rate and all are invisible in the eligible trials themselves. Item 11 is the limit of what two sites can add.

## 8. Next test

**The single most informative addition is a concurrent control response on the same procedure from people who cannot have the claimed access: the enrolled participants who do not become eligible.** Each makes the same ten-way choice, with the same image sets, staff, interviewer and recording, against a target drawn in the same way, and the control hit rate is compared with 1/10 and with the eligible hit rate.

This measures the one quantity that the whole design takes on trust, the no-effect hit rate under the real procedure, and the controls are nearly free: with eligibility fraction f each eligible trial comes with (1-f)/f non-eligible participants (9 at f = 0.10, so 1,323 per site and 2,646 in all for 147 eligible per site).

What each explanation of a passing result predicts:

| Explanation of a pass | Control hit rate | Eligible minus control |
|---|---|---|
| Real effect tied to eligibility | 1/10 | about 0.10 |
| Chance (a false pass) | 1/10 | positive in this sample, not at the other site |
| Leakage or cueing in the procedure | above 1/10, near the eligible rate | about 0 |
| Non-uniform targets with response preferences | above 1/10 by the same amount | about 0 |
| Fewer effective options | about 1/k | about 0 |
| Scoring or recording errors that favour hits | above 1/10 | about 0 |
| Selection confined to eligible trials (late eligibility decisions, optional stopping, cueing of eligible participants only) | 1/10 | positive: **not separated from a real effect** |

How well it works (`work/s7_next_test.py`):

- Probability that the control arm alone exposes an inflated no-effect rate (same one-sided 0.05 test against 1/10):

| control no-effect rate | m = 147 | 294 | 735 | 1,323 | 2,646 |
|---|---|---|---|---|---|
| 0.10 | 0.0363 | 0.0426 | 0.0453 | 0.0497 | 0.0481 |
| 0.12 | 0.1630 | 0.2766 | 0.5260 | 0.7559 | 0.9484 |
| 0.15 | 0.5399 | 0.8191 | 0.9920 | 0.9999 | 1.0000 |
| 0.20 | 0.9525 | 0.9990 | 1.0000 | 1.0000 | 1.0000 |

- Probability that a one-sided comparison of the two arms declares the eligible rate higher: with 147 eligible and 1,323 controls it is 0.9521 for a real effect (0.20 against 0.10) and 0.05 for leakage or bias that affects both arms (0.0535 at 0.20 in both). With 294 and 2,646 it is 0.9985 and 0.0521. This test is approximate and its size is 0.050 to 0.055.

Limits. The control separates a real effect from every procedure-wide artifact, and those are the artifacts that survive replication at a second site. It does not separate a real effect from selection that acts only on eligible trials, so it has to be combined with locked eligibility and fixed n (items 5 to 7 of section 7). It also assumes that non-eligible participants can give a response under the same conditions. If they cannot, the nearest substitute is a leak audit before the study in which people with every normal advantage try to find the target, and that needs about 2,100 trials to exclude a rate of 0.12.

## 9. Where another reasonable choice changes the answer

| Choice | Option taken | Alternative | Effect |
|---|---|---|---|
| Which n to report | smallest, and stable | only one of them | 109 or 121 single site; 135 or 147 per site for the recommended rule |
| Randomised boundary | not allowed | allowed (size exactly 0.05) | n = 106 instead of 109, with a coin toss at 16 hits with probability 0.559; power is then monotone in n |
| What the 0.90 applies to | the joint two-site rule | each site | 135 to 147 per site instead of 109 to 121 under both-pass |
| Which null the joint size refers to | given both ways | global null only | both-pass needs 75 per site (cutoff 10) instead of 135 (cutoff 20), at the cost of a 0.20 false-replication probability when one site is at chance |
| Meaning of "replicated" | effect shown at each site | effect shown overall | 135 to 147 per site against 55 to 61 pooled |
| Level of a pooled test | 0.05 and 0.0025 both shown | one of them | 55 or 102 per site |
| Fisher threshold | chi-square value and exact calibration | one of them | 62 or 57 per site |
| Power of the lower-tail test | 0.90 and 0.95 | one of them | 112 (stable 124) or 135 (stable 147) |
| Alternative of interest | 1/5 as stated | 0.15 or 0.25 | 368 to 405 or 55 to 59 single site |
| Enrollment rule | enrol until n eligible | fixed enrollment n/f | power 0.885 instead of 0.901 for a target of 109 |
| Compatibility test in reading J | one-sided exact conditional test at 0.025 | other compatibility criteria | numbers change, the defect does not |
| Dependence model | beta-binomial clusters | other structures | not examined |

## 10. Not verified

- Nothing empirical. The eligibility fraction, the intraclass correlations, the leak fractions and the artifact sizes are hypothetical inputs. There are no pilot data.
- I worked from the description of the protocol given to me and have not seen the proposal itself, so I cannot confirm how it randomises, blinds, defines eligibility or defines replication.
- "Always met from n" is proven (exact scan plus a Hoeffding bound) for readings A, B, C, K, D, E and E2, for the single-site and lower-tail designs and for the other alternatives in section 4.1. For Fisher (scan to 400 per site), calibrated Fisher (to 130), Stouffer (to 90), pooled plus direction (to 90), reading J (to 160) and the likelihood-based sample sizes (to 500) it is only observed within the scan.
- The Hoeffding inequality itself is used as a standard result and was not re-derived.
- The two-stage designs were found by a floating-point search over maximum n of 90 to 170 (power 0.90) and 115 to 215 (power 0.95). The four reported designs were then confirmed exactly, but that no better design exists rests on the float search and its range.
- Control-arm sizes for small shifts (rates 0.105 and 0.11) are floating point only, checked by two float methods. The exact second method was too slow at those n.
- Clopper-Pearson limits are not rational numbers. Two numerical methods agree to 1e-8.
- Values found by root-finding (the no-effect rate at which the size reaches 0.10, 0.25 or 0.50; the artifact size q for 0.5 and 0.9) are floating point.
- The two-arm comparison in section 8 uses an approximate z-test evaluated by float enumeration, with one exact cross-check.
- The Stouffer region is defined with floating-point normal quantiles and the Fisher chi-square critical value is irrational (a 45-digit rational was used). The probabilities of the regions so defined are exact, but an outcome sitting exactly on a boundary could in principle be misclassified. None was looked for.
- For the dependence results only one cell has a Monte Carlo check; the others have exact-against-float agreement. The per-site n that restores power under clustering comes from a float scan over the next 60 multiples of the cluster size and is exact only at the reported n.
- Whether non-eligible participants can serve as controls in the real study (section 8) depends on facts about the study that I do not have.
- Unequal sample sizes at the two sites were not optimised. Only a few unequal pairs were evaluated for the recommended rule, and the search with unequal cutoffs in reading B kept n equal.
- `work/audit_report_numbers.py` checks that each decimal number in this report is a rounded copy of some number in the saved outputs. It is a loose check: it cannot tell whether the number is attached to the right statement. That was checked by reading.
- I did not compare any of this with earlier work on the same question.

## 11. Scripts, outputs and which methods agree

All scripts are in `work/`, take no arguments and print their results. `work/run_all.sh` runs them all (about five minutes) and writes `work/out/*.txt`. The scripts stop with an assertion error if two methods disagree.

Shared code: `lib_a.py` (method A: exact rationals from integer binomial coefficients), `lib_b.py` (method B: exact rationals from trial-by-trial convolution, no binomial coefficients), `rules.py` (two-site decision regions and two exact evaluators: evaluator A sums row weights times a closed-form tail, evaluator B sums every accepted cell of the grid by brute force), `scanlib.py` (sample-size scans run to the Hoeffding bound).

| Headline numbers | Script and output | Two methods that agree | Further check |
|---|---|---|---|
| Single site: 109 / 17, 121 / 19, failing n, saw-tooth (sections 0, 2) | `s1_single_site.py` | lib_a and lib_b, exact equality at every n from 1 to 700 | scipy incomplete beta to 1e-9; Monte Carlo in `verify_headlines.py` |
| Normal approximations (section 2) | `s1_single_site.py` | normal quantiles from scipy and mpmath; exact size and power from lib_a and lib_b | |
| Two-site summary table (section 3.2) | `s2_two_site.py` | closed form on lib_a and `rules.prob`, which requires evaluator A = evaluator B exactly | scipy and Monte Carlo for the main rows in `verify_headlines.py` |
| Sequence readings, winner's curse (section 3.3) | `s2_two_site.py` | lib_a and lib_b | |
| Other rates, unequal rates, other alternatives (4.1, 4.2) | `s3a_rates.py` | lib_a and lib_b; evaluator A and evaluator B | float scan with margin check for the n search, exact at the reported n |
| Chance-rate tables (4.3) | `s3b_chance_rate.py` | lib_a and lib_b; evaluator A and evaluator B; closed formula against direct sum for the hit-rate formulas | brute-force enumeration for the randomisation claim |
| Dependence (4.4) | `s3c_dependence.py` | exact rational beta-binomial convolution and scipy float convolution | Monte Carlo for one cell |
| Optional stopping (4.5) | `s3d_stopping.py` | exact trial-by-trial path counting and a separately written float look-to-look recursion | Monte Carlo for one scheme |
| Two-stage designs (4.5, reading I2) | `s3d_stopping.py`, `s2_two_site.py` | evaluator A and evaluator B, exact | float search values to 1e-9 |
| Enrollment (4.6) | `s3e_enrollment.py` | exact binomial tail and exact negative-binomial waiting-time sum | normal-approximation formula shown beside |
| Evidence tables, LR, zones, lower-tail test (5) | `s4_evidence.py` | lib_a and lib_b for tails; LR as closed form and as ratio of exact probabilities; Clopper-Pearson by scipy beta quantile and by bisection on the exact rational tail | interval and test duality asserted |
| Worst cases (6) | `s5_worst_cases.py` | evaluator A and evaluator B; closed forms for both-pass, either-passes and pooled | float evaluator for the root-finding column |
| Transfer numbers (7) | `s6_transfer.py` | lib_a and lib_b; evaluator A and evaluator B | |
| Control arm (8) | `s7_next_test.py` | lib_a and lib_b for rates of 0.12 and above; two float methods below that; float enumeration with one exact cross-check for the two-arm test | |
| All headline numbers again | `verify_headlines.py` | lib_a, lib_b, scipy and seeded Monte Carlo (2,000,000 simulated sites per rate) | |
| Figure | `fig_sawtooth.py` writes `fig_sawtooth.svg` | lib_a and lib_b | |
| Report against outputs | `audit_report_numbers.py` | every decimal number in this report matched to a number in `work/out/` after rounding | percentages and section numbers are the only non-matches |
