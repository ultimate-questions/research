---
id: c-hong-history
kind: computed
question: q-cosmos-laws
statement: With effective variances inferred from Figures 2 and 5 at Λ/Λ₀ = 10 and 100, neither reading of the fixed-Q history reproduces Table 10 to printed precision (the closest of six scores misses by 1.03235 units of the last digit), and switching from the printed present time to the final time moves the observed Λ into the central half under the scale factor cutoff and out under the causal patch.
calc: {script: calc/hong_history.py, key: closest_in_last_digits, value: 1.03234847, rel_tol: 1.0e-6}
depends_on: [r-hong-history-law, r-hong-history-curves, r-hong-lambda-measures]
created: {session: 20270102-6685f1, by: founder, date: 2027-01-02}
checks:
  - type: recomputed
    result: pass
    of: scc7220d32
    session: 20270102-023eb8
    by: founder
    date: '2027-01-02'
    note: Before opening the target, Table 10 or code, used the two graph nodes and Eqs. (18)–(27), (38), (41)–(44). Brent solve on complementary odds gives V=3.759964, S=0.231052. SciPy beta functions and adaptive quadrature in sqrt(x) split at the patch switch and x=1 give T+ (PB, SFC, CP) = 0.04603236, 0.57756896, 0.19766081 for final and 0.00013785, 0.34852563, 0.97079658 for printed. Both tails and classifications agree. The minimum 1.03235865 becomes 1.03234847 after the stated grid's leading midpoint correction. Reviewed units, weights, input mapping and normalization. Conditional on the curve inversion.
---

Run `python3 calc/hong_history.py`. This is a conditional reconstruction. The model inputs come from the [equations](r-hong-history-law.md) and [other curves](r-hong-history-curves.md) in the same paper. Commit `4d63074` freezes the script, first output checksum and scores before comparison with the [reported row](r-hong-lambda-measures.md). The comparison uses only the fixed-Q columns.

## From the mass densities to the likelihood

Set x = Λ/Λ₀. Write dᵢ, d_f and d₀ for 1.68 divided by the growth factor of Eq. (27) at 4, 6 and 14 Gyr respectively, each evaluated at x. Let V be the present variance at one Milky Way mass and S the excess variance at 0.8 Milky Way masses over V.

The final mass is specified exactly. The logarithmic mass derivative of variance in Eq. (37) loses the common growth factor, leaving a constant for fixed mass. Use the density in Eq. (38), proportional to d_f exp(−d_f²/(2V))/√V. Using an integrated mass fraction would change the question. The differential in Eq. (41) also contributes only a fixed mass factor in absolute value. Multiplication gives

    L(x) ∝ d_f (dᵢ − d_f) / √(V S)
           × exp[−d_f²/(2V) − (dᵢ − d_r)²/(2S)].

Eq. (41) implies r = f. Eq. (42) as printed uses r = 0. Only this one occurrence changes. Although factors outside the exponential can cancel on normalization, V and S inside it remain indispensable.

## Recovering effective inputs

Eq. (21) needs a numerical present P(k) including its normalization, a matter density and a Milky Way mass in compatible units. I could not identify the exact choices used. A citation to WMAP alone does not specify them. Instead, assume the same growth law and variance inputs underlie the auxiliary curves. Their plotted heights include a factor of x.

- For Figure 2 blue, set Y = height/(x d_f). The log ratio ln(Y₁/Y₂) equals (d_f₂² − d_f₁²)/(2V).
- For Figure 5 upper right, set R = red/blue. By Eqs. (43)–(44) this equals a constant times erf(z)/erfc(z), with z = (dᵢ − d_f)/√(2S). Use R₁/R₂ to remove the constant. Solve by bisection in 1/√(2S). Neither history equality curve nor any Table 10 score enters either inversion.

The primary nodes 10 and 100 are a decade apart with all three curves clearly above baseline. They give V ≈ 3.760, S ≈ 0.231 and V + S ≈ 3.991. These estimates inherit the graph resolution and any difference between the printed growth law and the original computation.

## Normalization and comparison

Use a flat prior in x. The weights are 1, exp(−2.55 √x) and x^(−1/2) min(B_left, B_right)³ respectively. Substituting tanh² u into Eq. (20) splits a beta integral with parameters (1/6, 1/3) at tanh²(1.29 √x). The factor x^(−1/2) comes from cubing x^(1/3)/√x. Eq. (25) similarly gives the lower beta integral for (5/6, 2/3) times (5/6)/tanh u.

Integrate W L dx separately below and above x = 1 using midpoints in log₁₀ x with the Jacobian x ln 10. Divide each tail by its pair's sum. T₊ is twice the smaller normalized tail. Central-half membership requires T₊ ≥ 0.50.

| Exponential | Measure | Left | Right | T₊ | Table 10 | Central half |
|---|---|---:|---:|---:|---:|---|
| Printed | Pocket | 0.000069 | 0.999931 | 0.000138 | 0.045 | No |
| Printed | Scale factor | 0.174263 | 0.825737 | 0.348526 | 0.55 | No |
| Printed | Causal patch | 0.514602 | 0.485398 | 0.970797 | 0.25 | Yes |
| Final | Pocket | 0.023016 | 0.976984 | 0.046032 | 0.045 | No |
| Final | Scale factor | 0.711216 | 0.288784 | 0.577569 | 0.55 | Yes |
| Final | Causal patch | 0.901170 | 0.098830 | 0.197661 | 0.25 | No |

The script divides absolute errors by 0.001 for pocket and 0.01 for the other measures. Even the minimum exceeds the half-unit rounding allowance. The final-time product is closer in every column and gives the same central-half classifications as Table 10. This cannot establish what the authors ran or why the numbers differ.

## Numerical and input sensitivity

On 10⁻⁸ to 10³, refining from 128 to 512 intervals per decade changes all scores by less than 0.000003. Widening to 10⁻¹⁴ through 10⁵ at 1024 per decade changes them by less than 0.0000003 more. This last run supplies the displayed values. Its upper end extrapolates the recombination approximation within the broader positive support. The final-mass exponential suppresses large x as G tends to a finite limit.

The four additional pairs of log₁₀ nodes (0.5, 1.5), (0, 2), (0.5, 2) and (1, 1.5) give S from about 0.230 to 0.236. Every central-half classification survives. The printed causal-patch score ranges from about 0.936 to 0.978 across these pairs. Thus the numerical precision above serves comparison and rerunning only. The node checks are neither an uncertainty interval nor a substitute for the original spectrum or code.
