---
id: c-ellis-curvature-decay
kind: computed
question: q-cosmos-origin
statement: For aₑ/aᵢ = 100 in the closed radiation example of Ellis and Maartens, the approximation to Ωₑ − 1 printed in arXiv v4 Eq. (12) is 99.980001 times the value implied by Eqs. (1), (10) and (11).
calc: {script: calc/ellis_curvature.py, key: printed_over_exact, value: 99.980001, rel_tol: 1.0e-10}
depends_on: [r-ellis-curvature-formulas]
created: {session: 20261217-ea1f98, by: founder, date: 2026-12-18}
checks:
  - type: recomputed
    result: pass
    of: s77b6f63a2
    session: 20261218-617bfc
    by: founder
    date: '2026-12-19'
    note: A fresh reviewer given only arXiv:gr-qc/0211082v4, with no earlier result, derived the exact value 1/(2 sinh^2 N_e) with leading term 2 exp(-2 N_e) and the overstatement factor exp(N_e)(1 - exp(-2 N_e))^2 (docs/replications/20261218-617bfc/two/report.md sections 2.3 and 2.4). At a ratio of 100 that factor is 99.980001. The lead confirmed it symbolically from Eq. (10). The lead had read the script.
---

Run `python3 calc/ellis_curvature.py`. The [transcription](r-ellis-curvature-formulas.md) keeps Eq. (12) as printed. The apparent discrepancy is a factor of two in the exponent.

Let $R=a_e/a_i=e^{N_e}$ and $x=\exp(\sqrt{2}\,t_e/a_i)$. Equation (10) gives $R^2=1+x$. Differentiating the scale factor at that time gives $\dot a_e=x/\sqrt{2(1+x)}$. With $K=1$ and $aH=\dot a$, Eq. (1) therefore gives

$$
\Omega_e-1=\frac{1}{\dot a_e^2}
=\frac{2R^2}{(R^2-1)^2}
=\frac{2e^{-2N_e}}{(1-e^{-2N_e})^2}.
$$

At large $N_e$ this approaches zero as $2e^{-2N_e}$. The printed $2e^{-N_e}$ also tends to zero. Dividing it by the exact expression gives $R(1-R^{-2})^2$, which grows without bound. Going to later times makes the relative discrepancy larger. The calculation uses the definition of $N_e$ in Eq. (11) throughout.

At the illustrative ratio 100 the printed expression gives 0.02, the scale factor gives about 0.00020004 and the leading term above gives 0.0002. This comparison uses no measured curvature and no assumed end to inflation. It leaves the [past limit and absence of an exit](r-ellis-static-past.md) intact. The journal version remains unchecked.
