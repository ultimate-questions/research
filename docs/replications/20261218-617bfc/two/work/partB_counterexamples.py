#!/usr/bin/env python3
"""Part B, step 3: dropping or weakening each assumption of Theorem 3 (arXiv:2405.04062v2) in turn.
Each block either exhibits an explicit counterexample to the conclusion, or shows the assumption is not needed.
Run: python3 -I partB_counterexamples.py
"""
import numpy as np, sympy as sp
from scipy.integrate import quad
from scipy.special import erf

t, x = sp.symbols('t x', real=True)

def cov_tools(g, coords):
    ginv = g.inv(); n = len(coords)
    Gam = [[[sp.simplify(sum(ginv[l, s]*(sp.diff(g[s, m], coords[k]) + sp.diff(g[s, k], coords[m]) - sp.diff(g[m, k], coords[s])) for s in range(n))/2)
             for k in range(n)] for m in range(n)] for l in range(n)]
    return Gam

print("=== (a) drop 'C is a geodesic': accelerated curve of constant gamma in flat-slicing de Sitter (H_dS = 1) ===")
b = sp.symbols('beta', positive=True)                     # physical peculiar speed, 0 < beta < 1
g = sp.diag(-1, sp.exp(2*t)); coords = [t, x]; Gam = cov_tools(g, coords)
gam = 1/sp.sqrt(1 - b**2)
xc = -b*sp.exp(-t)                                        # curve x(t) with a dx/dt = beta
v = [gam, gam*sp.diff(xc, t)]                             # v^mu = dx^mu/dtau, dtau = dt/gamma
v2 = sp.simplify(sum(g[i, i]*v[i]**2 for i in range(2)).subs(x, xc))
print("  v.v =", v2, "  (unit timelike)")
u = [sp.Integer(1), sp.Integer(0)]
Du = [[sp.diff(u[m], coords[nu]) + sum(Gam[m][nu][k]*u[k] for k in range(2)) for nu in range(2)] for m in range(2)]
S = sum(g[m, m]*v[m]*v[nu]*Du[m][nu] for m in range(2) for nu in range(2))
gamma_rel = -sum(g[m, m]*v[m]*u[m] for m in range(2))
Hc = sp.simplify(S/(v2 + gamma_rel**2))
print("  gamma = -v.u =", sp.simplify(gamma_rel), " (constant > 1);   H(lambda) from the paper's definition =", Hc)
# acceleration A^mu = dv^mu/dtau + Gamma v v  (d/dtau = gamma d/dt along the curve)
A = [sp.simplify(gam*sp.diff(v[m], t) + sum(Gam[m][i][j]*v[i]*v[j] for i in range(2) for j in range(2))) for m in range(2)]
A2 = sp.simplify(sum(g[m, m]*A[m]**2 for m in range(2)))
print("  proper acceleration^2 =", A2, " (constant, bounded);   proper time back to t_0: (t_f - t_0)/gamma -> infinity as t_0 -> -infinity")
print("  => H_0^C = 1 for every tau_0 (hypothesis holds with Delta = 1) but the curve has infinite past proper length: conclusion FAILS.")
print("     Reason: d(gamma)/dtau = -v_mu v^nu nabla_nu u^mu - A.u ; the extra term -A.u breaks the identity H = dF/dtau.")
print("     check: -A.u =", sp.simplify(-sum(g[m, m]*A[m]*u[m] for m in range(2))), " = (gamma^2 - 1) H, exactly cancelling the first term (gamma stays constant).")

print("=== (b) drop 'non-comoving' (gamma > 1): members of the congruence =============================")
print("  For a comoving geodesic gamma = 1 identically: H is 0/0 and F = (1/2)log((gamma+1)/(gamma-1)) is infinite: hypothesis undefined.")
print("  With the natural limiting value H = adot/a the conclusion is false: in flat de Sitter (a = e^t) a comoving")
print("  worldline has H = 1 >= Delta and infinite past proper time (tau = t).  The bound of the theorem degenerates continuously:")
print("     c = momentum/mass at a_f = 1      past proper time = asinh(a_f/c) = F(lambda_f)/Delta")
for c in [1.0, 1e-1, 1e-3, 1e-6, 1e-12]:
    tau = quad(lambda s: np.exp(s)/np.sqrt(np.exp(2*s) + c*c), -np.inf, 0)[0] if c > 1e-4 else np.arcsinh(1/c)
    print(f"     c = {c:<8.0e}                        {np.arcsinh(1/c):10.4f}   (numerical integral: {tau:10.4f})")
print("  => every non-comoving timelike geodesic is past-incomplete in the patch, but there is no bound uniform in the geodesic.")

print("=== (c) drop 'affine parameter': null geodesic of flat de Sitter parametrised by cosmic time t ====")
print("  H(t) = 1, so (1/(t_f - t_0)) int H dt = 1 >= Delta for all t_0, while the parameter range is t in (-inf, t_f]: 'conclusion' fails.")
print("  With the affine parameter (dlambda = a dt): lambda_f - lambda_i = int_{-inf}^{t_f} e^t dt =", quad(np.exp, -np.inf, 0)[0], "(t_f = 0): finite.")

print("=== (d) drop 'u future-oriented': contracting de Sitter chart a = e^{-t} with u = -d/dt ==========")
g2 = sp.diag(-1, sp.exp(-2*t)); Gam2 = cov_tools(g2, coords)
kt = sp.exp(t)                                             # null geodesic: k^t = 1/a = e^{t}, k^x = +-1/a^2
k = [kt, sp.exp(2*t)]
k2 = sp.simplify(sum(g2[i, i]*k[i]**2 for i in range(2)))
geo = [sp.simplify(k[0]*sp.diff(k[m], t) + sum(Gam2[m][i][j]*k[i]*k[j] for i in range(2) for j in range(2))) for m in range(2)]
print("  null vector norm:", k2, "  geodesic equation residual:", geo)
for name, uu in [("u = +d/dt (future-oriented)", [sp.Integer(1), sp.Integer(0)]), ("u = -d/dt (past-oriented)", [sp.Integer(-1), sp.Integer(0)])]:
    Du2 = [[sp.diff(uu[m], coords[nu]) + sum(Gam2[m][nu][kk]*uu[kk] for kk in range(2)) for nu in range(2)] for m in range(2)]
    S2 = sum(g2[m, m]*k[m]*k[nu]*Du2[m][nu] for m in range(2) for nu in range(2))
    gm = -sum(g2[m, m]*k[m]*uu[m] for m in range(2))
    print(f"  {name}: gamma = {sp.simplify(gm)},  H(lambda) = {sp.simplify(S2/(k2 + gm**2))}")
print("  past affine length of the null geodesic: int_{-inf}^{t_f} e^{-t} dt = infinity (past-complete).")
print("  => with a past-oriented u the 'hypothesis' holds (H = +1) and the conclusion fails; then F = 1/gamma < 0 and the step F > 0 breaks.")

print("=== (e) weaken 'exists Delta > 0' to pointwise positivity of H_0^C (or of H) ====================")
print("  Counterexamples: the Emergent model A1 and the Easson-Lesnefsky model C8 in partB_models.out:")
print("  H(lambda) > 0 and H_0^C > 0 for every lambda_0, inf = 0, and both spacetimes are geodesically complete.")
print("  Delta = 0 allowed: Einstein static or Minkowski with a static congruence has H = 0 = H_0^C >= 0 and is complete.")

print("=== (f) weaken 'for all lambda_0' to 'for a sequence lambda_n -> lambda_i' (not needed in full) ===")
print("  Proof still works: H_0^C(lambda_n) >= Delta  =>  lambda_f - lambda_n < F(lambda_f)/Delta for all n  =>  lambda_i >= lambda_f - F(lambda_f)/Delta.")
print("  Example where the hypothesis of Theorem 3 FAILS for every lambda_f, yet the geodesic is past-incomplete and the")
print("  sequence version detects it:  a(t) = e^t + sum_n n exp(-((t+n)/w_n)^2),  w_n = e^{-n}/n^2  (smooth, positive).")
Nmax = 60
n_ = np.arange(1, Nmax + 1); w_ = np.exp(-n_)/n_**2
a_sp = lambda tt: np.exp(tt) + np.sum(n_*np.exp(-((tt + n_)/w_)**2))
def L_sp(t0, tf):      # exact integral of a from t0 to tf
    return np.exp(tf) - np.exp(t0) + np.sum(n_*w_*np.sqrt(np.pi)/2*(erf((tf + n_)/w_) - erf((t0 + n_)/w_)))
tf_ = 0.0
print(f"  total past null affine length from t_f = 0: {L_sp(-1e3, tf_):.6f}  (finite: sum_n sqrt(pi) e^(-n)/n converges) -> past-incomplete")
print("     t_0          a(t_0)        H_0^C(t_0; t_f=0)")
for t0 in [-0.5, -1.0, -1.5, -2.0, -2.5, -5.0, -5.5, -20.0, -20.5]:
    print(f"     {t0:<8.2f}     {a_sp(t0):<12.5e}  {(a_sp(tf_) - a_sp(t0))/L_sp(t0, tf_):+.5f}")
print("  On the spikes (t_0 = -n, a = n + ...) H_0^C < 0 once n >= 2, and spike heights are unbounded, so for every t_f there are")
print("  earlier t_0 with H_0^C < 0: no Delta works.  Between spikes H_0^C -> a_f/L_total =", a_sp(tf_)/L_sp(-1e3, tf_), "> 0.")

print("=== (g) congruence not defined along the whole past of C: global de Sitter + flat-slicing congruence ===")
# dS_2 as the hyperboloid -X0^2 + X1^2 + X2^2 = 1 in Minkowski_3; flat chart: X0 + X2 = e^t > 0.
eta = np.diag([-1.0, 1.0, 1.0])
P = np.array([0.0, 0.0, 1.0])                 # point t = 0, x = 0
K = np.array([1.0, 1.0, 0.0])                 # null, tangent to the hyperboloid at P
print("  null geodesic X(lambda) = P + lambda K:  P.P =", P@eta@P, " K.K =", K@eta@K, " P.K =", P@eta@K)
lam = np.array([0.0, -0.5, -0.9, -0.999, -1.0, -2.0, -10.0, -1e3, -1e6])
for l in lam:
    X = P + l*K
    s = X[0] + X[2]
    T_global = np.arcsinh(X[0])               # closed-slicing time: X0 = sinh T
    inside = s > 0
    desc = f"flat-chart t = {np.log(s):+.4f}, 1/gamma = {s:.4f}" if inside else "outside the flat chart (X0+X2 <= 0)"
    print(f"     lambda = {l:<10.3g}  on hyperboloid: {abs(X@eta@X - 1) < 1e-6}   global time T = {T_global:+10.4f}   {desc}")
print("  Inside the chart 1/gamma = X0+X2 = 1 + lambda, so H = d(1/gamma)/dlambda = 1 and H_0^C = 1 for all lambda_0 in (-1, 0):")
print("  the geodesic leaves the domain of the congruence at lambda = -1 (finite), and continues in global de Sitter to lambda -> -infinity.")
th = 0.7
print(f"  timelike analogue: X0+X2 = cosh(tau) + cosh(theta) sinh(tau) vanishes at tau* = -atanh(1/cosh(theta)) = {-np.arctanh(1/np.cosh(th)):.5f} (theta = {th});")
print(f"  flat-chart formula asinh(a_f/c) with c = sinh(theta): {np.arcsinh(1/np.sinh(th)):.5f}  (same number: the bound of Theorem 3 is the chart-exit time).")

print("=== (h) is 'u geodesic' needed?  is FLRW symmetry needed?  (see partB_identity.out) =============")
print("  The identity holds to ~1e-13 with a non-geodesic unit timelike u in Minkowski space, in Kasner and in Schwarzschild;")
print("  'u geodesic' only guarantees gamma > 1 along a non-member timelike geodesic.  No field equation enters anywhere.")

print("=== (i) spatial curvature and the step from 'region incomplete' to 'no extension' ==============")
tt = sp.symbols('t', real=True)
def kret(a, K): return sp.simplify(12*((sp.diff(a, tt, 2)/a)**2 + ((sp.diff(a, tt)**2 + K)/a**2)**2))
for nm, a, K, lim in [("C1 flat de Sitter a=e^t (K=0), t->-inf", sp.exp(tt), 0, -sp.oo), ("C3 open de Sitter a=sinh t (K=-1), t->0", sp.sinh(tt), -1, 0),
                      ("C4 Milne a=t (K=-1), t->0", tt, -1, 0), ("C5 flat radiation a=sqrt t (K=0), t->0+", sp.sqrt(tt), 0, 0),
                      ("C6 closed radiation a=sqrt(t(2-t)) (K=+1), t->0+", sp.sqrt(tt*(2-tt)), 1, 0), ("C9 a=(-1/t)^3 (K=0), t->-inf", (-1/tt)**3, 0, -sp.oo),
                      ("K=+1 with a=e^t (kinematic), t->-inf", sp.exp(tt), 1, -sp.oo), ("K=+1 with a=t (kinematic), t->0+", tt, 1, 0)]:
    Kr = kret(a, K)
    print(f"  {nm:<52s} Kretschmann = {sp.simplify(Kr)}   limit at past boundary: {sp.limit(Kr, tt, lim, '+' if lim == 0 else '-')}")
a9 = (-1/tt)**3; H9 = sp.diff(a9, tt)/a9
print("  C9: R_{mu nu} k^mu k^nu along an affinely parametrised null geodesic (k^t = 1/a) = -2 Hdot/a^2 =", sp.simplify(-2*sp.diff(H9, tt)/a9**2),
      "-> -infinity at the past boundary although all curvature scalars vanish there.")
print("  K=+1: (adot^2 + 1)^2/a^4 >= 1/a^4, so a -> 0 always gives a scalar curvature singularity; for K = 0, -1 it need not.")
