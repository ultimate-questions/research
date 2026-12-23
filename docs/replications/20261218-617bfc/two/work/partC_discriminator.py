#!/usr/bin/env python3
"""Part C: the discriminating calculation, done at the classical homogeneous level.

Closed (K=+1) radiation + Lambda model of Eq.(10) of gr-qc/0211082v4, units a_i = 1:
    adot^2 = -W(a),   W(a) = 1 - a^2/2 - C/a^2,   C = (1/2)(1+delta)
delta = 0 is the tuned (emergent) case.  For each delta we report
  * the nature of the past of the expanding solution that passes through a_f = 3,
  * the cosmic time spent between a = 1.05 and a = 2 (exit from the quasi-static phase; delta-independent
    to leading order) and the whole time available before a = 2,
  * the total past affine length L of a null geodesic from a_f,
  * inf over the past of the affine-averaged expansion rate H_0^C = (a_f - a_0)/L(a_0)  (comoving congruence).
Also: the minisuperspace 'potential' picture.
"""
import numpy as np, sympy as sp
from scipy.integrate import quad

# ---- minisuperspace potential ------------------------------------------------------------
a, Lam, C, ai = sp.symbols('a Lambda C a_i', positive=True)
U = a**2 - Lam*a**4/3                      # a^2 adot^2 + U(a) = C   (Friedmann constraint times a^2)
acrit = sp.solve(sp.diff(U, a), a)
Utop = sp.simplify(U.subs(a, acrit[0]))
print("=== minisuperspace form of the constraint:  a^2 adot^2 + U(a) = C,  U = a^2 - Lambda a^4/3 ===")
print("  barrier top at a =", acrit[0], "  height U_top =", Utop)
print("  with Lambda = 3/(2 a_i^2): a_top =", sp.simplify(acrit[0].subs(Lam, 3/(2*ai**2))),
      "  U_top =", sp.simplify(Utop.subs(Lam, 3/(2*ai**2))), " = C_crit of Eq.(10)")
print("  U''(a_top) =", sp.simplify(sp.diff(U, a, 2).subs(a, acrit[0])), " (< 0: maximum)")
print("  => the emergent solution is the trajectory with 'energy' C exactly at the top of the barrier:")
print("     C < C_crit: two disjoint allowed regions (bang->recollapse inside, contraction->bounce outside);")
print("     C > C_crit: no turning point (bang -> loiter -> expansion);  C = C_crit: infinite time to reach the top.")

# ---- classical persistence of the quasi-static phase --------------------------------------
def adot2(x, d):
    # adot^2 = x^2/2 + (1+d)/(2x^2) - 1 = [(x^2-1)^2 + d]/(2 x^2)   (exact; avoids cancellation near x = 1)
    return ((x*x - 1.0)**2 + d)/(2*x*x)

af = 3.0
print()
print("=== past of the expanding solution through a_f = 3 a_i, as a function of the detuning delta ===")
print("  delta    past                                  cosmic time before a=2   null affine length L   H_0^C over the past            Theorem-3 hypothesis")
for d in [1e-2, 1e-4, 1e-6, 1e-8, 1e-10, 0.0, -1e-10, -1e-8, -1e-6, -1e-4, -1e-2]:
    if d > 0:
        # big bang at a = 0
        T = quad(lambda x: 1/np.sqrt(adot2(x, d)), 0, 2.0, points=[1.0], limit=800)[0]
        Ltot = quad(lambda x: x/np.sqrt(adot2(x, d)), 0, af, points=[1.0], limit=800)[0]
        # H_0^C(a_0) = (a_f - a_0)/L(a_0), scan a_0 from a_f down to 0
        a0s = np.concatenate([np.linspace(af - 1e-3, 1.2, 200), 1 + np.logspace(-0.7, -9, 120),
                              1 - np.logspace(-9, -0.5, 120), np.linspace(0.6, 1e-6, 60)])
        vals = []
        for a0 in a0s:
            L = quad(lambda x: x/np.sqrt(adot2(x, d)), a0, af, points=[1.0] if a0 < 1 < af else None, limit=800)[0]
            vals.append((af - a0)/L)
        print(f"  {d:+.0e}   big bang at finite time (singular)     {T:10.3f}               {Ltot:12.3f}           inf = {min(vals):+.4f}                 met; incomplete")
    elif d == 0.0:
        print(f"  {d:+.0e}   asymptotically Einstein static         {'infinite':>10}               {'infinite':>12}           inf = +0.0000 (not attained)   NOT met; complete")
    else:
        # bounce at a_min > 1:  (x^2-1)^2 = |d|  ->  a_min^2 = 1 + sqrt|d|.  Put x = a_min + s^2; then
        # x^2 - a_min^2 = s^2 (2 a_min + s^2) exactly, which removes the end-point singularity analytically.
        r = np.sqrt(-d); amin = np.sqrt(1 + r)
        def inv_adot_ds(s):          # dx/adot = 2 s ds / adot
            x = amin + s*s
            return 2.0/np.sqrt((2*amin + s*s)*(x*x - 1 + r)/(2*x*x))
        T = quad(inv_adot_ds, 0, np.sqrt(2.0 - amin), limit=800)[0]
        Lb = quad(lambda s: (amin + s*s)*inv_adot_ds(s), 0, np.sqrt(af - amin), limit=800)[0]
        out = []
        for mult in (10, 1000):
            Lc = quad(lambda s: (amin + s*s)*inv_adot_ds(s), 0, np.sqrt(mult*af - amin), limit=800)[0]
            out.append((af - mult*af)/(Lb + Lc))
        print(f"  {d:+.0e}   contraction from infinity, then bounce {T:10.3f} (since bounce)  {'infinite':>12}           {out[0]:+.4f}, {out[1]:+.4f} at a_0 = 10, 1000 a_f   NOT met; complete")
print("  (on the bounce side H_0^C -> -1/sqrt2 = -0.7071 as a_0 -> infinity on the contracting branch)")
print()
print("  time before a=2 grows like (1/sqrt2) ln(1/|delta|) on the singular side and (1/(2 sqrt2)) ln(1/|delta|) from the bounce:")
for d in [1e-4, 1e-8]:
    print(f"     (1/sqrt2) ln(1/{d:.0e}) = {np.log(1/d)/np.sqrt(2):.3f};   (1/(2 sqrt2)) ln(1/{d:.0e}) = {np.log(1/d)/(2*np.sqrt(2)):.3f}")
print("  => an infinitely long static past requires delta = 0 exactly; any delta > 0 gives a past singularity with the")
print("     hypothesis of Theorem 3 satisfied; any delta < 0 gives a bounce preceded by contraction from infinite size.")
