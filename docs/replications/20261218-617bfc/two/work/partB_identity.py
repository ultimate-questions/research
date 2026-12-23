#!/usr/bin/env python3
"""Part B, step 1: independent verification of the identity behind Theorem 3 of arXiv:2405.04062v2
    H(lambda) = v_mu v^nu nabla_nu u^mu / (v^2 + gamma^2) = dF/dlambda ,   gamma = -v.u ,
    F = 1/gamma (null),  F = (1/2) log((gamma+1)/(gamma-1)) (timelike),
by direct numerical integration of the geodesic equations in several spacetimes, with H evaluated from the
covariant definition (Christoffel symbols computed symbolically here).  Signature (-,+,+,+).
Run: python3 -I partB_identity.py
"""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp

def build(coords, gmat, u_up):
    """Return numerical functions for the geodesic RHS and for the scalar S = v_mu v^nu nabla_nu u^mu, and g, u."""
    n = len(coords)
    g = sp.Matrix(gmat); ginv = g.inv()
    Gam = [[[sp.simplify(sum(ginv[l, s]*(sp.diff(g[s, m], coords[k]) + sp.diff(g[s, k], coords[m]) - sp.diff(g[m, k], coords[s])) for s in range(n))/2)
             for k in range(n)] for m in range(n)] for l in range(n)]
    v = sp.symbols('v0:%d' % n)
    acc = [-sum(Gam[l][m][k]*v[m]*v[k] for m in range(n) for k in range(n)) for l in range(n)]
    # nabla_nu u^mu = d_nu u^mu + Gamma^mu_{nu k} u^k
    Du = [[sp.diff(u_up[m], coords[nu]) + sum(Gam[m][nu][k]*u_up[k] for k in range(n)) for nu in range(n)] for m in range(n)]
    v_low = [sum(g[m, k]*v[k] for k in range(n)) for m in range(n)]
    S = sum(v_low[m]*v[nu]*Du[m][nu] for m in range(n) for nu in range(n))
    gam = -sum(g[m, k]*v[m]*u_up[k] for m in range(n) for k in range(n))
    v2 = sum(g[m, k]*v[m]*v[k] for m in range(n) for k in range(n))
    uu = sp.simplify(sum(g[m, k]*u_up[m]*u_up[k] for m in range(n) for k in range(n)))
    # acceleration of the congruence: a^mu = u^nu nabla_nu u^mu
    a_u = [sp.simplify(sum(u_up[nu]*Du[m][nu] for nu in range(n))) for m in range(n)]
    args = list(coords) + list(v)
    f_acc = sp.lambdify(args, acc, 'numpy'); f_S = sp.lambdify(args, S, 'numpy'); f_gam = sp.lambdify(args, gam, 'numpy'); f_v2 = sp.lambdify(args, v2, 'numpy')
    return dict(n=n, f_acc=f_acc, f_S=f_S, f_gam=f_gam, f_v2=f_v2, uu=uu, a_u=a_u)

def F_of(gam, kind):
    return 1/gam if kind == 'null' else 0.5*np.log((gam + 1)/(gam - 1))

def test(name, sysd, x0, v0, kind, lam_span, note=""):
    n = sysd['n']
    def rhs(lam, y):
        x, v = y[:n], y[n:2*n]
        S = sysd['f_S'](*x, *v); gam = sysd['f_gam'](*x, *v); v2 = sysd['f_v2'](*x, *v)
        H = S/(v2 + gam**2)
        return list(v) + list(sysd['f_acc'](*x, *v)) + [H]
    y0 = list(x0) + list(v0) + [0.0]
    sol = solve_ivp(rhs, lam_span, y0, method='DOP853', rtol=1e-12, atol=1e-14, dense_output=True)
    yf = sol.y[:, -1]
    g0 = sysd['f_gam'](*x0, *v0); g1 = sysd['f_gam'](*yf[:n], *yf[n:2*n])
    v2_0 = sysd['f_v2'](*x0, *v0); v2_1 = sysd['f_v2'](*yf[:n], *yf[n:2*n])
    lhs = yf[-1]                                   # int_{lam0}^{lam1} H dlam   (lam1 < lam0: past-directed integration)
    rhs_val = F_of(g1, kind) - F_of(g0, kind)
    gmin = min(sysd['f_gam'](*sol.y[:n, i], *sol.y[n:2*n, i]) for i in range(sol.y.shape[1]))
    print(f"  {name:<62s} v^2: {v2_0:+.2e} -> {v2_1:+.2e}  gamma: {g0:.4f} -> {g1:.4f} (min {gmin:.4f})  int H dlam = {lhs:+.10f}  F1-F0 = {rhs_val:+.10f}  diff = {abs(lhs-rhs_val):.1e}  {note}")
    return sol

print("Identity  int_{l0}^{l1} H dlam = F(l1) - F(l0)  checked by integrating geodesics from l0 = 0 towards the past (l1 < 0).")

# ---------- 1. FLRW, K=+1, emergent scale factor of gr-qc/0211082 Eq.(10) (a_i = 1), comoving congruence
t, chi, th, ph = sp.symbols('t chi theta phi', real=True)
a_em = sp.sqrt(1 + sp.exp(sp.sqrt(2)*t))
g_em = sp.diag(-1, a_em**2, a_em**2*sp.sin(chi)**2, a_em**2*sp.sin(chi)**2*sp.sin(th)**2)
S1 = build([t, chi, th, ph], g_em, [1, 0, 0, 0])
print("1. closed FLRW with Eq.(10) scale factor; u = d/dt:  u.u =", S1['uu'], " u-acceleration =", S1['a_u'])
x0 = [1.0, 1.0, 1.2, 0.3]
def norm_v(gdiag, spatial, kind):      # choose v^t so that v^2 = 0 or -1 for a diagonal metric
    s = sum(gdiag[i+1]*spatial[i]**2 for i in range(3))
    return [np.sqrt(s + (0 if kind == 'null' else 1))] + list(spatial)
gd = [float(g_em[i, i].subs({t: x0[0], chi: x0[1], th: x0[2]})) for i in range(4)]
test("  null, non-radial", S1, x0, norm_v(gd, [0.3, 0.2, -0.25], 'null'), 'null', [0, -40])
test("  timelike, non-radial", S1, x0, norm_v(gd, [0.3, 0.2, -0.25], 'tl'), 'tl', [0, -40])

# ---------- 2. FLRW K=-1 (Milne, a = t) and K=0 de Sitter flat slicing
g_mi = sp.diag(-1, t**2, t**2*sp.sinh(chi)**2, t**2*sp.sinh(chi)**2*sp.sin(th)**2)
S2 = build([t, chi, th, ph], g_mi, [1, 0, 0, 0])
x0 = [2.0, 0.7, 1.2, 0.3]
gd = [float(g_mi[i, i].subs({t: x0[0], chi: x0[1], th: x0[2]})) for i in range(4)]
print("2. Milne (K=-1, a=t), u = d/dt")
sol = test("  null, non-radial", S2, x0, norm_v(gd, [0.2, 0.1, -0.15], 'null'), 'null', [0, -1.5])
print(f"     (final t = {sol.y[0, -1]:.4f} > 0: still inside the Milne patch)")
sol = test("  timelike, non-radial", S2, x0, norm_v(gd, [0.2, 0.1, -0.15], 'tl'), 'tl', [0, -1.0])
print(f"     (final t = {sol.y[0, -1]:.4f} > 0: still inside the Milne patch)")

x, y, z = sp.symbols('x y z', real=True)
g_ds = sp.diag(-1, sp.exp(2*t), sp.exp(2*t), sp.exp(2*t))
S3 = build([t, x, y, z], g_ds, [1, 0, 0, 0])
x0 = [0.0, 0.0, 0.0, 0.0]; gd = [-1, 1, 1, 1]
print("3. de Sitter, flat slicing (H=1), u = d/dt")
test("  null", S3, x0, norm_v(gd, [0.6, 0.3, -0.2], 'null'), 'null', [0, -0.6])
test("  timelike", S3, x0, norm_v(gd, [0.6, 0.3, -0.2], 'tl'), 'tl', [0, -0.9])

# ---------- 4. Kasner (anisotropic, vacuum), comoving geodesic congruence
p1, p2, p3 = -sp.Rational(1, 3), sp.Rational(2, 3), sp.Rational(2, 3)
g_ka = sp.diag(-1, t**(2*p1), t**(2*p2), t**(2*p3))
S4 = build([t, x, y, z], g_ka, [1, 0, 0, 0])
x0 = [1.0, 0.0, 0.0, 0.0]; gd = [-1, 1, 1, 1]
print("4. Kasner p = (-1/3, 2/3, 2/3), u = d/dt  (inhomogeneity not needed; anisotropic: H depends on direction)")
test("  null, generic direction", S4, x0, norm_v(gd, [0.5, 0.4, -0.3], 'null'), 'null', [0, -0.5])
test("  timelike, generic direction", S4, x0, norm_v(gd, [0.5, 0.4, -0.3], 'tl'), 'tl', [0, -0.5])
test("  null along the contracting axis x (H = p1/t < 0)", S4, x0, norm_v(gd, [0.5, 0.0, 0.0], 'null'), 'null', [0, -0.5])

# ---------- 5. Schwarzschild in Painleve-Gullstrand coordinates, 'rain' congruence (non-cosmological, inhomogeneous)
T, r = sp.symbols('T r', positive=True)
M = 1
beta = sp.sqrt(2*M/r)
g_pg = sp.Matrix([[-(1 - beta**2), beta, 0, 0], [beta, 1, 0, 0], [0, 0, r**2, 0], [0, 0, 0, r**2*sp.sin(th)**2]])
S5 = build([T, r, th, ph], g_pg, [1, -beta, 0, 0])
print("5. Schwarzschild (M=1), Painleve-Gullstrand; u = infalling 'rain' geodesics:  u.u =", S5['uu'], " u-acceleration =", S5['a_u'])
r0 = 6.0; b0 = float(beta.subs(r, r0))
# outgoing radial null: dr/dT = 1 - beta
vT = 1.0/(1 - b0)
sol = test("  outgoing radial null geodesic, traced to the past", S5, [0.0, r0, np.pi/2, 0.0], [vT, 1.0, 0, 0], 'null', [0, -3.99])
print(f"     r at lambda = -3.99: {sol.y[1, -1]:.6f}  (r = r0 + lambda exactly; reaches the horizon r = 2M at lambda = -4: finite affine length in this patch)")
print("     closed form: H(lambda) = (1/2) sqrt(2M) r^(-3/2) > 0;  H_0^C = [sqrt(2M/r_0) - sqrt(2M/r_f)]/(r_f - r_0) >= H(r_f)")
# a non-radial timelike geodesic
vv = [0.0, 0.3, 0.0, 0.05]
gnum = np.array(g_pg.subs({r: r0, th: np.pi/2}).tolist(), dtype=float)
# solve for v^T from g_ab v^a v^b = -1
A_ = gnum[0, 0]; B_ = 2*(gnum[0, 1]*vv[1]); C_ = gnum[1, 1]*vv[1]**2 + gnum[3, 3]*vv[3]**2 + 1
vT = (-B_ - np.sqrt(B_**2 - 4*A_*C_))/(2*A_)
test("  timelike, non-radial", S5, [0.0, r0, np.pi/2, 0.0], [vT, 0.3, 0.0, 0.05], 'tl', [0, -3.0])

# ---------- 6. Is 'u geodesic' needed?  Minkowski 1+1 with a NON-geodesic unit timelike field u = (cosh psi, sinh psi)
tt, xx = sp.symbols('t x', real=True)
psi = sp.Rational(3, 10)*sp.sin(xx) + sp.Rational(1, 5)*tt
g_m = sp.diag(-1, 1)
S6 = build([tt, xx], g_m, [sp.cosh(psi), sp.sinh(psi)])
print("6. Minkowski 1+1 with accelerated unit field u = (cosh psi, sinh psi), psi = 0.3 sin x + 0.2 t:  u.u =", S6['uu'])
print("     u-acceleration (non-zero => u is not geodesic):", [sp.simplify(c) for c in S6['a_u']])
def test2(name, x0, v0, kind, span):
    def rhs(lam, y):
        xq, v = y[:2], y[2:4]
        S = S6['f_S'](*xq, *v); gam = S6['f_gam'](*xq, *v); v2 = S6['f_v2'](*xq, *v)
        return [v[0], v[1], 0.0, 0.0, S/(v2 + gam**2)]
    sol = solve_ivp(rhs, span, list(x0)+list(v0)+[0.0], method='DOP853', rtol=1e-12, atol=1e-14)
    g0 = S6['f_gam'](*x0, *v0); yf = sol.y[:, -1]; g1 = S6['f_gam'](*yf[:2], *yf[2:4])
    gmin = min(S6['f_gam'](*sol.y[:2, i], *sol.y[2:4, i]) for i in range(sol.y.shape[1]))
    print(f"  {name:<62s} gamma: {g0:.4f} -> {g1:.4f} (min {gmin:.4f})  int H dlam = {yf[-1]:+.10f}  F1-F0 = {F_of(g1, kind)-F_of(g0, kind):+.10f}  diff = {abs(yf[-1]-(F_of(g1, kind)-F_of(g0, kind))):.1e}")
test2("  null geodesic v = (1,1)", [0.0, 0.0], [1.0, 1.0], 'null', [0, -6])
th0 = 2.5
test2("  timelike geodesic, rapidity 2.5 (never tangent to u here)", [0.0, 0.0], [np.cosh(th0), np.sinh(th0)], 'tl', [0, -3])
print("  -> the identity uses only that C is an affinely parametrised geodesic; geodesic motion of u is not used.")
print("     For timelike C it does require gamma > 1 all along C; a geodesic congruence guarantees this for any geodesic")
print("     C that is not a member (uniqueness of geodesics), a non-geodesic u does not.")
# show the failure mode: timelike geodesic that becomes tangent to the non-geodesic u (gamma -> 1): F diverges
th1 = 0.1
lam = np.linspace(1, -6, 700001)
gam = np.cosh(th1 - (0.3*np.sin(np.sinh(th1)*lam) + 0.2*np.cosh(th1)*lam))
i = np.argmin(gam)
print(f"     example: the rapidity-0.1 geodesic through the origin: min(gamma - 1) = {gam[i]-1:.1e} at lambda = {lam[i]:.4f} (tangent to u there)")
print("              -> F = (1/2)log((gamma+1)/(gamma-1)) diverges and H ~ -1/(lambda - lambda*) is not integrable across that point.")
