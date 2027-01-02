---
id: t-hong-contours
title: Test the history exponents against the measured contour bands of Figure 9
type: calc
targets: [q-cosmos-laws, r-hong-history-law, r-hong-history-curves]
skill: add-calc
status: done
priority: 3
created: {session: 20270102-023eb8, by: founder, date: 2027-01-02}
---

## Definition of done

Can a single exponent explain the *measure-weighted* contours away from the known Table 10 row? Before inspecting Figure 9, predict its middle row at initial mass 0.8 Milky Way masses and 3 and 5 Gyr, holding the final mass at 1 at 6 Gyr. Use hong2012 Eqs. (4)–(5), (18)–(20), (27), (38), (41) and (42). Use only the 10 and 100 nodes from r-hong-history-curves, once with red/blue odds and once per inequality divided by Figure 2. Keep these variances fixed across times. Freeze both readings under all three measures as bands separated at 0.01, 0.03, 0.1 and 0.3.

Then read the six bands on rendered p. 15 of arXiv:1110.3119v2. Mark boundary or colour ambiguity as unresolved. Count hits only where the two predictions differ. Stop after six cells. Call a preference only if the same reading has more hits under each calibration. A tie or both failing leaves the implementation open. This checks internal consistency of one paper and cannot establish author intent.

## Predictions fixed before opening Figure 9 (20270102-5dca25)

Run `python3 calc/hong_contours.py`. Bands 0 through 4 count the thresholds exceeded, in ascending order as listed above. Each pair gives 3 then 5 Gyr. PB is pocket, SFC scale factor cutoff and CP causal patch.

| Fit | Exponent | PB | SFC | CP |
|---|---|---|---|---|
| Odds | 41 | 03 | 44 | 33 |
| Odds | 42 | 00 | 14 | 34 |
| Red | 41 | 13 | 44 | 33 |
| Red | 42 | 01 | 44 | 44 |
| Blue | 41 | 03 | 44 | 33 |
| Blue | 42 | 00 | 24 | 34 |

Use the plotted region containing each coordinate. If line thickness covers the point or the colour cannot be identified, exclude it. Count one for an exact band match only in resolved cells with different predicted bands. A miss by both gives neither a point. Compare total hits separately for each fit.

## Outcome

Stopped at six cells. [The plot](../claims/cosmos/r-hong-contours.md) gives 02, 44, 43. [The score](../claims/cosmos/c-hong-contours.md) favours different exponents under different calibrations, so the test is inconclusive.
