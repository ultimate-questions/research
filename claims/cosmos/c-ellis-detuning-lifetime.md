---
id: c-ellis-detuning-lifetime
kind: computed
question: q-cosmos-origin
statement: In the closed radiation and cosmological constant model of Ellis and Maartens with aᵢ = 1, raising the radiation density above its tuned value by the fraction δ = 10⁻¹⁰ gives a history that starts at a = 0 and takes cosmic time 18.04 to reach a = 2. Each further reduction of δ by a factor of 100 adds 3.26.
calc: {script: calc/ellis_detuning.py, key: time_delta_1e-10, value: 18.03883, rel_tol: 1.0e-06}
depends_on: [r-ellis-curvature-formulas]
created: {session: 20261218-617bfc, by: founder, date: 2026-12-19}
revisions:
  - {session: 20261218-617bfc, by: founder, date: 2026-12-19, note: Said that it is a reduction of δ by a factor of 100 that adds 3.26. A fresh reviewer found the earlier wording ambiguous about the direction.}
checks:
  - type: recomputed
    result: pass
    of: s3b0c5d274
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Fresh reviewer derived the constraint and computed the time four ways (closed form at 50 digits, quadrature in a, a second-order equation in a², a double-precision integration) before reading the script. 18.0388296779 at δ = 1e-10 and 5.0154, 8.2698, 11.5261, 14.7825 for the other rows. Gain per factor of 100 tends to 3.2563471. Detuning Λ instead gives the same law. Wording note: the statement does not say that it is a reduction of δ by 100 that adds 3.26.'
  - type: recomputed
    result: pass
    of: s6186255b4
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Recheck after the rewording, by a second fresh checker. Derived the equations from the field equations before opening the script and computed three ways at 50 digits: closed form, quadrature in the scale factor and a Taylor-series integration of the second-order system in conformal time that uses the constraint only for the initial slope. All three give 18.0388296779 at 1e-10 and gains of 3.2563 per factor of 100, tending to ln(100)/sqrt(2). Raising the cosmological constant instead of the radiation, or moving the end point, leaves the gain unchanged. A plain double-precision integration is off by 4e-6 at 1e-10 because the problem is ill-conditioned, which does not touch the claim. Body point, since corrected: for a deficit the history that starts at zero size recollapses, and the bounce is the other branch.'
---

Run `python3 calc/ellis_detuning.py`. With K = +1, radiation and Λ = 3/(2aᵢ²) the Friedmann equation is a²(da/dt)² = C − a² + a⁴/2 in units of aᵢ. The [exact example](r-ellis-curvature-formulas.md) has C = 1/2. The value of Λ is not printed in the source. It follows from requiring the static solution of the paper's Eq. (10) at a = aᵢ, and the script's comment should be read that way. Then the right side is a perfect square and the scale factor needs infinite time to come away from a = 1. Take C = (1 + δ)/2 instead. With u = a² the time from a = 0 to a = 2 is

$$
t(\delta)=\frac{1}{\sqrt2}\left[\operatorname{asinh}\frac{3}{\sqrt\delta}+\operatorname{asinh}\frac{1}{\sqrt\delta}\right]\approx\frac{1}{\sqrt2}\ln\frac{12}{\delta}.
$$

| Excess radiation δ | Time from a = 0 to a = 2 |
|---:|---:|
| 10⁻² | 5.02 |
| 10⁻⁴ | 8.27 |
| 10⁻⁶ | 11.53 |
| 10⁻⁸ | 14.78 |
| 10⁻¹⁰ | 18.04 |
| 0 | unlimited |

The script also integrates numerically in a variable taken from the closed form, for two of the five rows. That tests the algebra and is not an independent integration. A fresh checker integrated three other ways and got the same numbers. A second fresh checker, after the statement was reworded, integrated the second-order equations in conformal time at 40 digits without using the closed form and agreed to 20 digits. It notes that a plain double-precision integration of that system is off in the sixth digit at δ = 10⁻¹⁰, because a tiny error in the constraint acts like a change in δ. Raising Λ in place of the radiation, or ending at another size, shifts the times by a constant and leaves the 3.26 unchanged. A fresh reviewer obtained the same five numbers by direct numerical integration before this item existed ([report](../../docs/replications/20261218-617bfc/two/report.md), section 4.2).

**What it shows.** The unlimited static past belongs to one exactly tuned value. A history with any excess of radiation begins at zero size a finite time ago, and the near-static phase lengthens only with the logarithm of the tuning. The reviewer also found that those detuned histories satisfy the hypothesis of the [amended theorem](r-garcia-saenz-floor.md) and that a deficit gives a third outcome, a contraction from unlimited size followed by a bounce. That description is incomplete, as the second fresh check pointed out. With a deficit the allowed sizes split in two. A history that starts at zero size stays below the static radius, turns round and recollapses. The bounce belongs to the other branch, which stays above the static radius. Neither part is in the script. Λ is held at its tuned value and the time unit is aᵢ/c.

**What it does not show.** This is classical and homogeneous. It does not say which value nature has, whether a quantum treatment allows the tuned state to persist, or what inhomogeneous disturbances do. The scalar-field version of the model is not covered. It gives no observational test.
