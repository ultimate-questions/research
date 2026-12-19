#!/usr/bin/env python3
"""Part A: independent symbolic checks of every curvature / expansion-history
equation of arXiv:gr-qc/0211082v4 (equation numbers as in the v4 PDF).
Units: c = 1.  G kept explicit.  K is the FRW curvature index.
Run: python3 -I partA_symbolic.py
"""
import sympy as sp

t = sp.symbols('t', real=True)
G, K, w = sp.symbols('G K w', real=True)
ai = sp.symbols('a_i', positive=True)
a = sp.Function('a')(t)
phi = sp.Function('phi')(t)
rho = sp.Function('rho')(t)
V = sp.Function('V')
Vp = sp.diff(V(phi), phi)  # V'(phi)

def ok(name, expr):
    e = sp.simplify(expr)
    print(f"  [{'OK' if e == 0 else 'FAIL'}] {name}" + ("" if e == 0 else f"   residual = {e}"))
    return e == 0

print("=== 0. Field equations from the stated assumptions =====================")
# FRW metric ds^2 = -dt^2 + a^2 [dr^2/(1-K r^2) + r^2 dOmega^2]; perfect fluid(s).
# Einstein tensor computed directly from the metric (no formula from memory).
r, th, ph = sp.symbols('r theta varphi', positive=True)
x = [t, r, th, ph]
g = sp.diag(-1, a**2/(1-K*r**2), a**2*r**2, a**2*r**2*sp.sin(th)**2)
ginv = g.inv()
def christoffel(g, ginv, x):
    n = len(x)
    Gam = [[[0]*n for _ in range(n)] for _ in range(n)]
    for l in range(n):
        for m in range(n):
            for nn in range(n):
                Gam[l][m][nn] = sp.simplify(sum(ginv[l, s]*(sp.diff(g[s, m], x[nn]) + sp.diff(g[s, nn], x[m]) - sp.diff(g[m, nn], x[s])) for s in range(n))/2)
    return Gam
Gam = christoffel(g, ginv, x)
def riemann(Gam, x):
    n = len(x)
    R = [[[[0]*n for _ in range(n)] for _ in range(n)] for _ in range(n)]
    for l in range(n):
        for m in range(n):
            for nn in range(n):
                for s in range(n):
                    R[l][m][nn][s] = sp.simplify(sp.diff(Gam[l][m][s], x[nn]) - sp.diff(Gam[l][m][nn], x[s])
                        + sum(Gam[l][nn][k]*Gam[k][m][s] - Gam[l][s][k]*Gam[k][m][nn] for k in range(n)))
    return R
Riem = riemann(Gam, x)
Ric = sp.Matrix(4, 4, lambda m, n: sp.simplify(sum(Riem[l][m][l][n] for l in range(4))))
Rs = sp.simplify(sum(ginv[m, n]*Ric[m, n] for m in range(4) for n in range(4)))
Ein = sp.simplify(Ric - Rs*g/2)
adot, addot = sp.diff(a, t), sp.diff(a, t, 2)
H = adot/a
G_tt = sp.simplify(Ein[0, 0])                       # = 3 (adot^2 + K)/a^2
G_rr_mixed = sp.simplify(Ein[1, 1]*ginv[1, 1])      # = -(2 a addot + adot^2 + K)/a^2
print("  G_tt       =", G_tt)
print("  G^r_r      =", G_rr_mixed)
phid = sp.diff(phi, t)
rho_tot = rho + phid**2/2 + V(phi)
p_tot = w*rho + phid**2/2 - V(phi)
# Einstein equations G_tt = 8 pi G rho_tot,  G^r_r = 8 pi G p_tot
friedmann_from_metric = sp.Eq(G_tt, 8*sp.pi*G*rho_tot)
Hsq_derived = sp.solve(sp.Eq(3*(sp.Symbol('H2') + K/a**2), 8*sp.pi*G*rho_tot), sp.Symbol('H2'))[0]
print("  derived Friedmann: H^2 =", sp.simplify(Hsq_derived))
ok("G_tt equals 3(H^2 + K/a^2)", G_tt - 3*(H**2 + K/a**2))
# printed Eq.(6)
Hsq_printed = sp.Rational(8, 3)*sp.pi*G*(rho + phid**2/2 + V(phi)) - K/a**2
ok("Eq.(6) Friedmann  H^2 = (8piG/3)[rho + phidot^2/2 + V] - K/a^2", Hsq_derived - Hsq_printed)
# Raychaudhuri: from G^r_r = 8piG p and G_tt: addot/a = -(4piG/3)(rho_tot + 3 p_tot)
acc_derived = sp.solve(sp.Eq(G_rr_mixed, 8*sp.pi*G*p_tot).subs(sp.diff(a, t, 2), sp.Symbol('A2')), sp.Symbol('A2'))[0]
acc_derived = sp.simplify((acc_derived/a).subs(adot**2, a**2*Hsq_printed))
acc_printed = -sp.Rational(8, 3)*sp.pi*G*((1+3*w)*rho/2 + phid**2 - V(phi))
ok("Eq.(5) Raychaudhuri  addot/a = -(8piG/3)[(1+3w)rho/2 + phidot^2 - V]", acc_derived - acc_printed)

print("=== 1. Conservation laws, Eqs.(3),(4), and 'first integral' claim ======")
# d/dt of Friedmann (6), using (3) and (4), must reproduce (5)
rhodot = -3*(1+w)*H*rho                       # Eq.(3)
phidd = -3*H*phid - Vp                        # Eq.(4)
F6 = adot**2 - a**2*sp.Rational(8, 3)*sp.pi*G*(rho + phid**2/2 + V(phi)) + K     # (6) * a^2
dF6 = sp.diff(F6, t).subs({sp.diff(rho, t): rhodot, sp.diff(phi, t, 2): phidd})
# solve dF6 = 0 for addot
A2 = sp.Symbol('A2')
sol = sp.solve(dF6.subs(sp.diff(a, t, 2), A2), A2)[0]
ok("d/dt[(6)] with (3),(4) gives (5)  [Friedmann is a first integral]", sp.simplify(sol/a - acc_printed))

print("=== 2. Eq.(7): Hdot ====================================================")
Hdot_derived = sp.simplify(acc_printed - Hsq_printed)       # Hdot = addot/a - H^2
Hdot_printed = -4*sp.pi*G*(phid**2 + (1+w)*rho) + K/a**2
ok("Eq.(7)  Hdot = -4piG[phidot^2 + (1+w)rho] + K/a^2", Hdot_derived - Hdot_printed)

print("=== 3. Eq.(8) inflation condition, Eq.(9) minimum condition ============")
# (8): addot > 0  <=>  phidot^2 + (1+3w)rho/2 < V.   addot/a = (8piG/3)[V - phidot^2 - (1+3w)rho/2]
ok("Eq.(8)  addot/a = (8piG/3)*(V - phidot^2 - (1+3w)rho/2)", acc_printed - sp.Rational(8, 3)*sp.pi*G*(V(phi) - phid**2 - (1+3*w)*rho/2))
# (9): H=0  <=>  phidot^2/2 + V + rho = 3K/(8 pi G a^2)
lhs9 = sp.solve(sp.Eq(Hsq_printed, 0), V(phi))[0] + phid**2/2 + rho
ok("Eq.(9)  H=0 <=> phidot^2/2 + V + rho = 3K/(8piG a^2)", lhs9 - 3*K/(8*sp.pi*G*a**2))

print("=== 4. Eq.(1): curvature parameter =====================================")
# Omega := 8 pi G rho_tot /(3 H^2);  Omega - 1 = K/(a^2 H^2)
Om = sp.Rational(8, 3)*sp.pi*G*rho_tot/sp.Symbol('Hs')
Om_minus_1 = sp.simplify((Om - 1).subs(rho, sp.solve(sp.Eq(sp.Symbol('Hs'), Hsq_printed), rho)[0]))
ok("Eq.(1)  Omega - 1 = K/(a^2 H^2)", Om_minus_1 - K/(a**2*sp.Symbol('Hs')))

print("=== 5. Einstein static conditions, Eqs.(13),(14),(17),(18),(23) ========")
r_i, V_i, pd2, w_i = sp.symbols('rho_i V_i phidot2_i w_i', real=True)
fr = sp.Eq(sp.Rational(8, 3)*sp.pi*G*(r_i + pd2/2 + V_i) - 1/ai**2, 0)       # (6) with H=0, K=+1
ra = sp.Eq((1+3*w_i)*r_i/2 + pd2 - V_i, 0)                                   # (5) with addot=0
s = sp.solve([fr, ra], [V_i, pd2], dict=True)[0]
ok("Eq.(13)  (1-w_i)rho_i/2 + V_i = 1/(4piG a_i^2)", (1-w_i)*r_i/2 + s[V_i] - 1/(4*sp.pi*G*ai**2))
ok("Eq.(14)  (1+w_i)rho_i + phidot_i^2 = 1/(4piG a_i^2)", (1+w_i)*r_i + s[pd2] - 1/(4*sp.pi*G*ai**2))
s0 = {k: v.subs(r_i, 0) for k, v in s.items()}
ok("Eq.(17)  rho_i=0: phidot_i^2/2 = V_i/2 = 1/(8piG a_i^2)", s0[pd2]/2 - s0[V_i]/2)
ok("Eq.(17)  ... = 1/(8piG a_i^2)", s0[pd2]/2 - 1/(8*sp.pi*G*ai**2))
ok("Eq.(18)  Lambda_i = 8piG V_i = 2/a_i^2", 8*sp.pi*G*s0[V_i] - 2/ai**2)
# (23): phidot_i = 0 -> V(phi_i) = (1+3w_i)rho_i/2
s23 = sp.solve([fr, ra.subs(pd2, 0), sp.Eq(pd2, 0)], [V_i, r_i, pd2], dict=True)[0]
ok("Eq.(23)  phidot_i=0: V_i = (1+3w_i) rho_i/2", s23[V_i] - (1+3*w_i)*s23[r_i]/2)
print("     with phidot_i=0:  rho_i =", sp.simplify(s23[r_i]), "  V_i =", sp.simplify(s23[V_i]))

print("=== 6. Eq.(10): closed radiation + Lambda model ========================")
# rho = C_r/a^4 (from (3) with w=1/3), V = const = Lambda/(8 pi G), phidot = 0, K = +1
aa = sp.symbols('a', positive=True)
Lam, Cr = sp.symbols('Lambda C', positive=True)       # C := (8 pi G/3) rho a^4
f = Lam*aa**2/3 + Cr/aa**2 - 1                        # adot^2 = f(a)
# static double root at a_i: f(a_i)=0 and f'(a_i)=0
sol_es = sp.solve([f.subs(aa, ai), sp.diff(f, aa).subs(aa, ai)], [Lam, Cr], dict=True)[0]
print("  Einstein-static tuning:  Lambda =", sol_es[Lam], "   C = (8piG/3) rho a^4 =", sol_es[Cr])
f_es = sp.factor(sp.simplify(f.subs(sol_es)))
print("  adot^2 =", f_es)
a10 = ai*sp.sqrt(1 + sp.exp(sp.sqrt(2)*t/ai))
ok("Eq.(10) satisfies Friedmann: adot^2 = Lambda a^2/3 + C/a^2 - 1", sp.diff(a10, t)**2 - f.subs(sol_es).subs(aa, a10))
ok("Eq.(10) satisfies Raychaudhuri: addot = Lambda a/3 - C/a^3", sp.diff(a10, t, 2) - (sol_es[Lam]*a10/3 - sol_es[Cr]/a10**3))
print("  limit t->-inf of a/a_i      :", sp.limit(a10/ai, t, -sp.oo))
print("  limit t->-inf of adot       :", sp.limit(sp.diff(a10, t), t, -sp.oo))
X = sp.symbols('X', positive=True)     # X = exp(sqrt2 t/a_i) > 0
adot10 = sp.simplify(sp.diff(a10, t).subs(sp.exp(sp.sqrt(2)*t/ai), X))
addot10 = sp.simplify(sp.diff(a10, t, 2).subs(sp.exp(sp.sqrt(2)*t/ai), X))
print("  adot  (X=e^{sqrt2 t/a_i})   :", adot10, "  > 0 for all t")
print("  addot                        :", sp.factor(addot10), "  > 0 for all t")
# consistency of the radiation model with (13),(14) for w=1/3, phidot=0
s_rad = sp.solve([fr.subs({pd2: 0, w_i: sp.Rational(1, 3)}), ra.subs({pd2: 0, w_i: sp.Rational(1, 3)})], [V_i, r_i], dict=True)[0]
ok("radiation ES: 8piG V_i = 3/(2 a_i^2) = Lambda", 8*sp.pi*G*s_rad[V_i] - sol_es[Lam])
ok("radiation ES: (8piG/3) rho_i a_i^4 = a_i^2/2 = C", sp.Rational(8, 3)*sp.pi*G*s_rad[r_i]*ai**4 - sol_es[Cr])

print("=== 7. Eq.(11): e-folds ================================================")
N = sp.symbols('N', positive=True)
N_exact = sp.log(sp.sqrt(1+X))               # ln(a_e/a_i)
print("  N_e exact = (1/2) ln(1 + e^{sqrt2 t_e/a_i});  large-t expansion: N_e = t_e/(sqrt2 a_i) + (1/2)e^{-sqrt2 t_e/a_i} + ...")
x = sp.symbols('x', real=True)
ser = sp.series(sp.log(1+sp.exp(-x))/2, x, sp.oo, 3)   # N - x/2 where x = sqrt2 t/a_i
print("  N_e - t_e/(sqrt2 a_i) =", sp.simplify(sp.log(1+sp.exp(x))/2 - x/2 - sp.log(1+sp.exp(-x))/2), "+ (1/2)ln(1+e^{-x})  -> 0   (x = sqrt2 t_e/a_i)")

print("=== 8. Eq.(12): curvature parameter at t_e =============================")
Om1 = sp.simplify(1/adot10**2)               # Omega-1 = K/(a^2H^2) = 1/adot^2 for K=+1
print("  Omega - 1 = 1/adot^2 =", sp.factor(Om1), "    (X = e^{sqrt2 t/a_i})")
Om1_N = sp.simplify(Om1.subs(X, sp.exp(2*N) - 1))     # since e^{2N} = 1 + X
print("  in terms of N = ln(a/a_i):  Omega - 1 =", sp.simplify(Om1_N))
ok("Omega_e - 1 = 2 e^{2N}/(e^{2N}-1)^2 = 1/(2 sinh^2 N)  (exact)", Om1_N - 2*sp.exp(2*N)/(sp.exp(2*N)-1)**2)
print("  limit N->inf of (Omega-1)/(2 e^{-2N}) =", sp.limit(Om1_N/(2*sp.exp(-2*N)), N, sp.oo), "   <-- derived leading form: 2 e^{-2N}")
print("  limit N->inf of (Omega-1)/(2 e^{-N})  =", sp.limit(Om1_N/(2*sp.exp(-N)), N, sp.oo), "   <-- printed Eq.(12) form 2 e^{-N} is NOT the asymptote")
print("  in terms of t_e:  Omega_e - 1 -> 2 exp(-sqrt2 t_e/a_i) = 2 exp(-2 N_e)")
print("  N     exact(Omega-1)     2e^{-2N}        2e^{-N} (printed)   printed/exact")
for Nv in [1, 2, 5, 10, 30, 60]:
    ex = float(Om1_N.subs(N, Nv)); c2 = float(2*sp.exp(-2*Nv)); c1 = float(2*sp.exp(-Nv))
    print(f"  {Nv:<4d}  {ex:.6e}     {c2:.6e}    {c1:.6e}       {c1/ex:.3e}")
print("  e-folds needed to reach a target Omega_e-1 (inflating model (10) only):")
for target in [1e-2, 1e-10, 1e-50]:
    N_corr = float(sp.asinh(1/sp.sqrt(2*sp.Float(target))))   # exact: Omega-1 = 1/(2 sinh^2 N)
    N_print = float(sp.log(2/target))
    print(f"    target {target:.0e}:  exact N = {N_corr:.3f};  from printed (12): N = ln(2/target) = {N_print:.3f}  (ratio {N_print/N_corr:.3f})")

print("=== 9. General de Sitter-like check of the exponent ====================")
Hc = sp.symbols('H_c', positive=True)
for nm, asc, Kv in [("flat-like a=e^{Ht} with K=+1 term kept", sp.exp(Hc*t), 1), ("closed de Sitter a=cosh(Ht)/H", sp.cosh(Hc*t)/Hc, 1)]:
    om = sp.simplify(Kv/sp.diff(asc, t)**2)
    print(f"  {nm}:  Omega-1 = K/adot^2 = {om}")
ok("closed de Sitter a = cosh(Ht)/H solves adot^2 = H^2 a^2 - 1 (so 'a_i' = 1/H)", sp.diff(sp.cosh(Hc*t)/Hc, t)**2 - (Hc**2*(sp.cosh(Hc*t)/Hc)**2 - 1))

print("=== 10. Pure scalar field on an exactly flat potential (rho=0, V=V_i) ===")
# phidot ~ a^-3 (from (4) with V'=0): stiff fluid + Lambda_i.  adot^2 = Lam a^2/3 + S/a^4 - 1
S = sp.symbols('S', positive=True)
fs = Lam*aa**2/3 + S/aa**4 - 1
sol_s = sp.solve([fs.subs(aa, ai), sp.diff(fs, aa).subs(aa, ai)], [Lam, S], dict=True)[0]
print("  ES tuning: Lambda_i =", sol_s[Lam], " (matches Eq.(18));  S = (8piG/3)(phidot^2/2) a^6 =", sol_s[S])
print("  adot^2 =", sp.factor(sp.simplify(fs.subs(sol_s))))
rate_s = sp.sqrt(sp.simplify(sp.diff(fs.subs(sol_s), aa, 2).subs(aa, ai)/2))
rate_r = sp.sqrt(sp.simplify(sp.diff(f.subs(sol_es), aa, 2).subs(aa, ai)/2))
print("  homogeneous instability rate of ES (delta a ~ e^{+-omega t}):  scalar/stiff: omega =", rate_s, ";  radiation: omega =", rate_r)
print("  (radiation value sqrt2/a_i agrees with the exponent of Eq.(10))")

print("=== 11. Energy conditions of the stated matter content ==================")
print("  rho_tot + p_tot       =", sp.simplify(rho_tot + p_tot), "  (>= 0 for rho>=0, w>=-1: NEC holds)")
print("  rho_tot + 3 p_tot     =", sp.simplify(rho_tot + 3*p_tot), "  (= -(3/4piG) addot/a: SEC violated iff addot>0)")
ok("addot/a = -(4piG/3)(rho_tot + 3 p_tot)", acc_printed + sp.Rational(4, 3)*sp.pi*G*(rho_tot + 3*p_tot))
print("  -> in this model the weak/null energy conditions hold (rho_tot>=0, rho_tot+p_tot>=0 when V>=0);")
print("     what is violated while addot>0 is the STRONG energy condition; in the Einstein-static limit rho+3p -> 0.")

print("=== 12. Kretschmann scalar of FRW (for extendibility statements) ========")
Kr = 0
glow = g
# lower first index of Riemann
Rl = [[[[sum(glow[l, k]*Riem[k][m][n][s] for k in range(4)) for s in range(4)] for n in range(4)] for m in range(4)] for l in range(4)]
Kr = sp.simplify(sum(Rl[i][j][k][l]*ginv[i, i]*ginv[j, j]*ginv[k, k]*ginv[l, l]*Rl[i][j][k][l] for i in range(4) for j in range(4) for k in range(4) for l in range(4)))
ok("Kretschmann = 12[(addot/a)^2 + ((adot^2+K)/a^2)^2]", Kr - 12*((addot/a)**2 + ((adot**2+K)/a**2)**2))
ok("Ricci scalar = 6[addot/a + (adot^2+K)/a^2]", Rs - 6*(addot/a + (adot**2+K)/a**2))
