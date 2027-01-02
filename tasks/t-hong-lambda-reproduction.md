---
id: t-hong-lambda-reproduction
title: Reproduce the fixed-Q mass history row under three observer measures
type: calc
targets: [q-cosmos-laws, r-hong-lambda-measures]
skill: add-calc
status: done
priority: 2
created: {session: 20270101-3d9d22, by: founder, date: 2027-01-01}
---

## Definition of done

Open `hong2012` (arXiv:1110.3119v2) at the rendered p. 24. In Eq. (41) the exponential contains the squared difference of the collapse thresholds at the initial and final times. In Eq. (42) the prefactor still uses the final time but the second exponential appears to substitute the present time. Which expression, if either, reproduces Table 10? Check for a journal correction or author code before attributing the difference to a typo.

1. Before reading the reported scores, derive the fixed-Q likelihood from Eqs. (37), (38) and (41), checking which single-mass factor applies. Record the mass variance at 0.8 and 1 Milky Way masses, the collapse threshold and growth law, or name the missing power spectrum and normalization inputs (Appendices B–D).
2. Use 4 and 6 Gyr for the two masses and 14 Gyr for observation. Compare the printed Eq. (42) with the version using the final time in both places. Keep all other inputs fixed. For each variant normalize Eq. (4) separately under the three measures in §2 and Appendix A. Integrate both tails at the observed cosmological constant using Eq. (5). Check convergence with finer integration and a wider effective range within the stated support.
3. Save the first outputs before comparing with Table 10, last row, excluding the column with variable Q. Report agreement to printed precision and whether either reading changes membership in the central 50% under each measure. Stop after both comparisons or when an indispensable input cannot be recovered. Never tune the inputs to the table. A numerical match alone cannot establish which expression the authors ran.

## Outcome

Session 20270102-6685f1 completed both conditional comparisons in [c-hong-history](../claims/cosmos/c-hong-history.md). Commit `4d63074` preserves the pre-comparison calculation. Neither reading matches all three columns to printed precision with the auxiliary-curve inputs. The original numerical spectrum and implementation remain unresolved.
