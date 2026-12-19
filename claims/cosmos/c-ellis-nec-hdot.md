---
id: c-ellis-nec-hdot
kind: computed
question: q-cosmos-origin
statement: In the closed radiation and cosmological constant example of Ellis and Maartens with aᵢ = 1, at the time when a² = 2 the field equations give 4πG(ρ + p) = 0.25 and dH/dt = 0.25. Both are positive there and at every other time tested, while 4πG(ρ + 3p) is negative.
calc: {script: calc/ellis_energy.py, key: hubble_dot, value: 0.25, rel_tol: 1.0e-10}
depends_on: [r-ellis-curvature-formulas]
created: {session: 20261218-617bfc, by: founder, date: 2026-12-19}
checks:
  - type: recomputed
    result: pass
    of: sf7fcc8d3a
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    fresh_context: true
    note: 'Fresh reviewer differentiated the scale factor symbolically without assuming an equation of state and checked at 60 digits at eleven times before reading the script. At a² = 2: 4πG(ρ+p) = 1/4, dH/dt = 1/4 and 4πG(ρ+3p) = −9/8, with the second field equation satisfied identically. Signs hold at every finite time by the closed forms 1/a⁴ and (a²−1)/a⁴. Body notes: the script tests three times only and ρ is used for radiation in one place and for all matter in another.'
---

Run `python3 calc/ellis_energy.py`. Take the scale factor of [Eq. (10)](r-ellis-curvature-formulas.md) with aᵢ = 1 and write x = exp(√2 t), so that a² = 1 + x. Differentiating gives H² = x²/(2(1 + x)²) and dH/dt = x/(1 + x)². The closed Friedmann equation with Λ = 3/2 then leaves a radiation term (8πG/3)ρᵣ = 1/(2a⁴), where ρᵣ is the radiation density alone. In the table ρ and p are totals. It is positive and falls as a⁻⁴, as radiation must. So Eq. (10) does solve the field equations with ordinary radiation.

| Quantity at a² = 2 | Value | Sign at all times |
|---|---:|---|
| 4πG(ρ + p), all matter together | 0.25 | positive |
| dH/dt | 0.25 | positive |
| K/a² − 4πG(ρ + p) − dH/dt | 0 | zero |
| 4πG(ρ + 3p) | −1.125 | negative |

The third row checks the second field equation. The script confirms the same signs at x = 10⁻⁶ and x = 10⁶. The claim for all times rests on the closed forms and not on the script: the two positive quantities are 1/a⁴ and (a² − 1)/a⁴.

**What it shows.** A model in general relativity can have a rising Hubble rate while density plus pressure stays positive, because closed space supplies the K/a² term. This contradicts [one sentence](r-garcia-saenz-nec-claim.md) as written and shows the weak energy condition is not what fails in [another](r-ellis-energy-condition.md).

**What it does not show.** It concerns one exactly tuned solution. A fresh reviewer's [calculation](../../docs/replications/20261218-617bfc/two/report.md) (section 4.2) finds that any small excess of radiation gives a past singularity instead and any deficit gives a bounce on the branch that stays larger than the static radius. A fresh checker added that the smaller branch starts from zero size and recollapses. Nothing here bears on whether such a past was realized.
