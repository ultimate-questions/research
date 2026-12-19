#!/usr/bin/env python3
"""Part B, step 2: Theorem 3 of arXiv:2405.04062v2 tested on explicit (generalised) FLRW spacetimes with the
comoving congruence.  For ds^2 = -dt^2 + a(t)^2 dSigma_K^2 and u = d/dt one has H(lambda) = adot/a for every
non-comoving geodesic (checked covariantly in partB_identity.py), and
   null:      dlambda = a dt,                 F = a            (normalisation gamma = 1/a)
   timelike:  dtau = a dt/sqrt(a^2+c^2),      F = asinh(a/c)   (gamma = sqrt(a^2+c^2)/a)
so   H_0^C(t_0; t_f) = [F(t_f) - F(t_0)] / [lambda(t_f) - lambda(t_0)].
The spatial curvature index K does not enter any of these expressions.
Run: python3 -I partB_models.py
"""
import numpy as np
from scipy.integrate import quad, solve_ivp

def scan(a, t_f, t_past, c=1.0, npts=140, far=1e7):
    """Return arrays over t_0 (descending from t_f towards t_past) of affine lengths and H_0 for null and timelike."""
    if np.isinf(t_past):
        t0s = t_f - np.logspace(-3, np.log10(far), npts)
    else:
        d = t_f - t_past
        t0s = np.concatenate([t_f - d*np.logspace(-3, np.log10(0.5), npts//2), t_past + d*np.logspace(np.log10(0.5), -12, npts//2)[1:]])
    Ln = np.zeros(len(t0s)); Lt = np.zeros(len(t0s))
    prev = t_f; accn = acct = 0.0
    for i, t0 in enumerate(t0s):
        accn += quad(a, t0, prev, limit=200)[0]
        acct += quad(lambda s: a(s)/np.sqrt(a(s)**2 + c*c), t0, prev, limit=200)[0]
        Ln[i], Lt[i] = accn, acct; prev = t0
    a0 = np.array([a(t) for t in t0s]); af = a(t_f)
    Hn = (af - a0)/Ln
    Ht = (np.arcsinh(af/c) - np.arcsinh(a0/c))/Lt
    return t0s, Ln, Lt, Hn, Ht

models = [
 # name, K label, a(t), t_f, t_past, analytic facts (past null length, past timelike length, comoving past proper time), notes
 ("A1 Emergent, Eq.(10) of gr-qc/0211082 (a_i=1)", "+1", lambda t: np.sqrt(1 + np.exp(np.sqrt(2)*t)), 5.0, -np.inf,
     "inf", "inf", "inf", "geodesically complete (a >= a_i > 0 on all of R); inextendible"),
 ("C1 de Sitter, flat slicing a=e^t", "0", lambda t: np.exp(t), 0.0, -np.inf,
     "finite (= a_f)", "finite", "inf", "patch incomplete; extendible (global de Sitter is complete)"),
 ("C2 de Sitter, closed slicing a=cosh t", "+1", lambda t: np.cosh(t), 1.0, -np.inf,
     "inf", "inf", "inf", "geodesically complete; inextendible (bounce at t=0)"),
 ("C3 de Sitter, open slicing a=sinh t, t>0", "-1", lambda t: np.sinh(t), 1.0, 0.0,
     "finite", "finite", "finite (= t_f)", "patch incomplete; extendible (a->0 with adot->1: coordinate horizon)"),
 ("C4 Milne a=t, t>0 (empty)", "-1", lambda t: t, 1.0, 0.0,
     "finite (= t_f^2/2)", "finite", "finite (= t_f)", "patch incomplete; extendible to Minkowski (complete)"),
 ("C5 flat radiation big bang a=sqrt(t)", "0", lambda t: np.sqrt(t), 1.0, 0.0,
     "finite", "finite", "finite", "incomplete; curvature singularity at t=0; inextendible"),
 ("C6 closed radiation a=sqrt(t(2-t))", "+1", lambda t: np.sqrt(t*(2 - t)), 0.5, 0.0,
     "finite", "finite", "finite", "incomplete; curvature singularity at t=0; inextendible"),
 ("C7 flat bounce a=sqrt(1+t^2)", "0", lambda t: np.sqrt(1 + t*t), 2.0, -np.inf,
     "inf", "inf", "inf", "geodesically complete (kinematically; needs NEC violation in GR)"),
 ("C8 Easson-Lesnefsky a=(e^{2t}+1)/2", "any", lambda t: 0.5*(np.exp(2*t) + 1), 1.0, -np.inf,
     "inf", "inf", "inf", "geodesically complete (emergent type: a -> 1/2)"),
 ("C10 cyclic with net growth a=e^t(2+sin 5t), many bounces", "0", lambda t: np.exp(t)*(2 + np.sin(5*t)), (np.pi/2 - 0.3)/5, -np.inf,
     "finite", "finite", "inf", "null/non-comoving timelike incomplete although the model bounces infinitely often"),
 ("C9 a=(-1/t)^3, t<0 (paper's Eq.(12) example)", "0", lambda t: (-1.0/t)**3, -1.0, -np.inf,
     "finite (= 1/(2 t_f^2))", "finite", "inf", "null/non-comoving timelike incomplete; comoving complete; H=3/|t| -> 0"),
]

print("Columns: inf over t_0 of H_0^C (scan), its value at the earliest t_0 scanned, the past affine length reached there.")
print("Theorem 3 hypothesis (exists Delta>0 with H_0^C >= Delta for ALL t_0 in the past of t_f) <=> inf > 0.\n")
for name, K, a, t_f, t_past, ln_, lt_, lc_, note in models:
    t0s, Ln, Lt, Hn, Ht = scan(a, t_f, t_past, far=(300.0 if name.startswith("C2") else 1e7))
    print(f"{name}   [K = {K}],  t_f = {t_f}, past end of the chart: t -> {t_past}")
    print(f"   null     : inf H_0 = {Hn.min():+.4e}   H_0 at earliest t_0 ({t0s[-1]:.3e}) = {Hn[-1]:+.4e}   affine length there = {Ln[-1]:.4e}   [total past length: {ln_}]")
    print(f"   timelike : inf H_0 = {Ht.min():+.4e}   H_0 at earliest t_0 ({t0s[-1]:.3e}) = {Ht[-1]:+.4e}   proper time there   = {Lt[-1]:.4e}   [total past length: {lt_}]   (c = 1)")
    # classification: analytic total length (stated in the model list, derived by hand) + the numerical infimum
    hyp_n = "MET" if (Hn.min() > 1e-3 and (ln_ != "inf")) else "NOT met"
    hyp_t = "MET" if (Ht.min() > 1e-3 and (lt_ != "inf")) else "NOT met"
    if ln_ == "inf":
        k = [len(t0s)//2, 3*len(t0s)//4, len(t0s)-1]
        print("   trend of null H_0 with t_0: " + ";  ".join(f"t_0={t0s[i]:.2e}: {Hn[i]:+.3e}" for i in k))
    print(f"   hypothesis (null / timelike): {hyp_n} / {hyp_t};  comoving-observer past proper time: {lc_};  status: {note}\n")

print("Closed forms used as cross-checks (derived by hand):")
tf = 1.0
print("  C4 Milne, null:  H_0 = 2/(t_f + t_0) >= 1/t_f;  numeric at t_0=0.3:", (1.0-0.3)/quad(lambda s: s, 0.3, 1.0)[0], " formula:", 2/(1.0+0.3))
t0 = -3.0; tf = -1.0
num = ((-1/tf)**3 - (-1/t0)**3)/quad(lambda s: (-1/s)**3, t0, tf)[0]
print("  C9 printed Eq.(12): -2(t0^2+t0 tf+tf^2)/(t0 tf (t0+tf)) =", -2*(t0*t0 + t0*tf + tf*tf)/(t0*tf*(t0 + tf)), " numeric:", num, " bound -2/t_f =", -2/tf)
t0 = -4.0; tf = 1.0
num = (0.5*(np.exp(2*tf)+1) - 0.5*(np.exp(2*t0)+1))/quad(lambda s: 0.5*(np.exp(2*s)+1), t0, tf)[0]
print("  C8 printed Eq.(11): 2(e^{2tf}-e^{2t0})/(e^{2tf}-e^{2t0}+2(tf-t0)) =", 2*(np.exp(2*tf)-np.exp(2*t0))/(np.exp(2*tf)-np.exp(2*t0)+2*(tf-t0)), " numeric:", num)
print("  C1 flat de Sitter, timelike: past proper time from t_f = asinh(a_f/c)  (H=1): c=1 ->", np.arcsinh(1.0), "; bound F(lambda_f)/Delta = asinh(a_f/c) (saturated)")
print("  A1 emergent: H_0^null <= (a_f - a_i)/(a_i (t_f - t_0)) -> 0;  explicit: a_f - a_i =", np.sqrt(1+np.exp(np.sqrt(2)*5.0)) - 1)

print("\nNon-FLRW controls (closed forms derived by hand; identity checked numerically in partB_identity.out):")
print("  Kasner p=(-1/3,2/3,2/3), u = d/dt, null geodesic along an expanding axis (a_y = t^(2/3)):  F = t^(2/3), lambda = (3/5) t^(5/3)")
tf = 1.0
for t0 in [0.9, 0.5, 0.1, 1e-3, 1e-9]:
    print(f"     t_0 = {t0:<7.0e}  H_0^C = {(tf**(2/3) - t0**(2/3))/(0.6*(tf**(5/3) - t0**(5/3))):.5f}")
print("     inf = H(t_f) = 2/(3 t_f) > 0: hypothesis met; geodesic past-incomplete (affine length 3/5); curvature singularity at t=0.")
print("  Kasner, null geodesic along the contracting axis (a_x = t^(-1/3)):  H = -1/(3t) < 0 everywhere: hypothesis NOT met,")
print("     yet affine length to t=0 is int_0^1 t^(-1/3) dt =", quad(lambda s_: s_**(-1/3), 0, 1)[0], "(finite): past-incomplete.  The condition is sufficient, not necessary.")
print("  Schwarzschild (M=1), Painleve-Gullstrand rain congruence, outgoing radial null geodesic (affine parameter = r):")
rf = 6.0
for r0 in [5.9, 4.0, 3.0, 2.1, 2.000001]:
    print(f"     r_0 = {r0:<9}  H_0^C = [sqrt(2/r_0) - sqrt(2/r_f)]/(r_f - r_0) = {(np.sqrt(2/r0) - np.sqrt(2/rf))/(rf - r0):.5f}")
print(f"     inf = H(r_f) = (1/2) sqrt(2) r_f^(-3/2) = {0.5*np.sqrt(2)*rf**-1.5:.5f} > 0: hypothesis met; the geodesic leaves the chart at r = 2M after affine length r_f - 2M = 4.")
print("     The chart is extendible (Kruskal): the 'incompleteness' is that of the region covered by the congruence.")

print("\nNeighbours of the emergent model (radiation + Lambda, K=+1, C = C_crit(1+delta), delta>0: big bang, then loitering):")
Lam = 1.5
for d in [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]:
    Cq = 0.5*(1 + d)
    f = lambda a_: np.sqrt(Lam*a_*a_/3 + Cq/a_/a_ - 1)
    a_f = 3.0
    # null affine length back to the bang: int a dt = int a da/adot ; affine-averaged H over the whole past: a_f / L
    L = quad(lambda a_: a_/f(a_), 0, a_f, limit=400, points=[1.0])[0]
    age = quad(lambda a_: 1/f(a_), 0, a_f, limit=400, points=[1.0])[0]
    a0s = np.concatenate([np.linspace(2.999, 1.2, 60), 1 + np.logspace(-1, -9, 80), 1 - np.logspace(-9, -1, 80), np.linspace(0.85, 1e-6, 40)])
    H0s = []; acc = 0.0; prev = a_f
    for a0 in a0s:
        acc += quad(lambda a_: a_/f(a_), a0, prev, limit=200)[0]; prev = a0
        H0s.append((a_f - a0)/acc)
    print(f"  delta = {d:.0e}:  age at a_f=3a_i = {age:8.3f}   null affine length to the singularity = {L:8.3f}   inf over t_0 of H_0^C = {min(H0s):.4f}   (H_0^C over the whole past = a_f/L = {a_f/L:.4f})   => hypothesis met; incomplete; singular")
print("  delta = 0 (Eq.(10)): affine length infinite, inf H_0^C = 0: hypothesis fails, complete.  The uniform bound Delta -> 0 like 1/ln(1/delta).")

print("\nTheorem 4 of 2405.04062v2 and the Discussion sentence on the NEC, tested on A1 (GR, K=+1, radiation + Lambda):")
import sympy as sp
t = sp.symbols('t', real=True); X = sp.exp(sp.sqrt(2)*t)
a = sp.sqrt(1 + X); H = sp.diff(a, t)/a
Hdot = sp.simplify(sp.diff(H, t))
print("  Hdot =", sp.simplify(Hdot.rewrite(sp.exp)), " ; equals (a^2-a_i^2)/a^4:", sp.simplify(Hdot - (a**2 - 1)/a**4) == 0, " (> 0 for all t)")
print("  4 pi G (rho+p) = a_i^2/a^4 > 0 (NEC satisfied);  Hdot = -4 pi G (rho+p) + K/a^2 with K=+1.")
print("  => a GR model that respects the NEC, is non-singular and geodesically complete, with Hdot>0 supplied by the K/a^2 term.")
