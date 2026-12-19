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
---

Run `python3 calc/ellis_detuning.py`. With K = +1, radiation and Λ = 3/(2aᵢ²) the Friedmann equation is a²(da/dt)² = C − a² + a⁴/2 in units of aᵢ. The [exact example](r-ellis-curvature-formulas.md) has C = 1/2. Then the right side is a perfect square and the scale factor needs infinite time to come away from a = 1. Take C = (1 + δ)/2 instead. With u = a² the time from a = 0 to a = 2 is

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

The script also integrates numerically in a variable taken from the closed form, for two of the five rows. That tests the algebra and is not an independent integration. A fresh checker integrated three other ways and got the same numbers. A fresh reviewer obtained the same five numbers by direct numerical integration before this item existed ([report](../../docs/replications/20261218-617bfc/two/report.md), section 4.2).

**What it shows.** The unlimited static past belongs to one exactly tuned value. A history with any excess of radiation begins at zero size a finite time ago, and the near-static phase lengthens only with the logarithm of the tuning. The reviewer also found that those detuned histories satisfy the hypothesis of the [amended theorem](r-garcia-saenz-floor.md) and that a deficit gives a third outcome, a contraction from unlimited size followed by a bounce. Those two parts are not recomputed here. Λ is held at its tuned value and only the expanding branch is followed.

**What it does not show.** This is classical and homogeneous. It does not say which value nature has, whether a quantum treatment allows the tuned state to persist, or what inhomogeneous disturbances do. The scalar-field version of the model is not covered. It gives no observational test.
