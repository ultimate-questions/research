#!/usr/bin/env python3
"""Part A numerical checks for arXiv:gr-qc/0211082v4.
(i)   radiation+Lambda closed model, Eq.(10): direct ODE integration vs printed solution; N_e, Omega-1.
(ii)  the scalar-field 'simple Emergent potential' Eq.(20) with the Einstein-static asymptotic
      conditions (16),(17): existence of the past-asymptotic solution, signs of H, addot, phiddot,
      e-folds, curvature parameter versus N, affine-averaged expansion.
(iii) neighbours of the emergent solution (what generic perturbations of the past state do).
Units: 8 pi G = 1, a_i = 1  =>  V_i = Lambda_i = 2 (Eq.18), phidot_i^2 = V_i = 2 (Eq.17).
Run: python3 -I partA_numeric.py
"""
import numpy as np
from scipy.integrate import solve_ivp, quad, cumulative_trapezoid
from scipy.optimize import brentq

np.set_printoptions(linewidth=160)
print("=== (i) Eq.(10): radiation + Lambda, K=+1, a_i = 1 =====================")
Lam, C = 1.5, 0.5                                  # Lambda = 3/(2 a_i^2), C = a_i^2/2 (derived in partA_symbolic)
def rhs_rad(t, y):
    a, ad = y
    return [ad, Lam*a/3 - C/a**3]                  # Raychaudhuri for radiation + Lambda
a10 = lambda t: np.sqrt(1 + np.exp(np.sqrt(2)*t))
ad10 = lambda t: np.exp(np.sqrt(2)*t)/np.sqrt(2)/np.sqrt(1 + np.exp(np.sqrt(2)*t))
t0, t1 = -12.0, 30.0
sol = solve_ivp(rhs_rad, [t0, t1], [a10(t0), ad10(t0)], method='DOP853', rtol=1e-13, atol=1e-15, dense_output=True)
ts = np.linspace(t0, t1, 15)
err = np.max(np.abs(sol.sol(ts)[0]/a10(ts) - 1))
print(f"  max relative deviation of ODE solution from printed Eq.(10) on [{t0},{t1}]: {err:.2e}")
print("  t_e     N_e=ln(a_e/a_i)   t_e/(sqrt2 a_i)   Omega_e-1 (=1/adot^2)   2e^(-2N_e)     2e^(-N_e) [printed (12)]")
for te in [2, 5, 10, 20, 30]:
    a_e, ad_e = sol.sol(te)
    Ne = np.log(a_e)
    print(f"  {te:<5.0f}   {Ne:<15.6f}   {te/np.sqrt(2):<15.6f}   {1/ad_e**2:<21.6e}   {2*np.exp(-2*Ne):.6e}   {2*np.exp(-Ne):.6e}")
# affine-averaged expansion along null geodesics, comoving congruence: H0 = (a_f - a_0)/int_{t0}^{tf} a dt
tf = 5.0
print("  null-geodesic affine-averaged H_0^C(t_0; t_f=5) -> 0 as t_0 -> -inf  (Theorem-3 hypothesis fails):")
for t_0 in [0, -10, -1e2, -1e3, -1e4, -1e6]:
    I = quad(a10, t_0, tf, limit=500, points=[0.0])[0] if t_0 > -50 else (quad(a10, -50, tf, limit=500)[0] + quad(lambda s: a10(s)-1, t_0, -50)[0] + (-50 - t_0))
    print(f"     t_0 = {t_0:<10.0f}  affine length = {I:<14.6e}  H_0^C = {(a10(tf)-a10(t_0))/I:.6e}")

print("=== (ii) scalar field with the potential of Eq.(20) =====================")
Vi, Vf = 2.0, 0.0
print("  Linearisation about the Einstein static state (a = 1 + eps, phidot = sqrt(V_i) + psi, e^x = e^{x0 + kappa t}):")
print("    eps'' - omega^2 eps = dV(t),  omega = 2/a_i,  dV = -2 (V_i - V_f) e^{x0 + kappa t},  kappa = phidot_i/alpha")
print("    => eps = B e^{kappa t} + A e^{+omega t} (+ a decaying mode e^{-omega t}, which must vanish for a -> a_i as t -> -inf)")
print("       B = 2 (V_i - V_f) e^{x0}/(omega^2 - kappa^2)")
def run_scalar(alpha, x_start, Amode, t_max=3000.0):
    phif = 0.0
    V = lambda p: Vf + (Vi - Vf)*(np.exp((p - phif)/alpha) - 1)**2
    dV = lambda p: 2*(Vi - Vf)*(np.exp((p - phif)/alpha) - 1)*np.exp((p - phif)/alpha)/alpha
    pdi = np.sqrt(Vi)                      # Eq.(17): phidot_i^2 = V_i
    kap, om = pdi/alpha, 2.0
    B = 2*(Vi - Vf)*np.exp(x_start)/(om**2 - kap**2)
    eps, epsd = B + Amode, B*kap + Amode*om
    a0, ad0, p0 = 1 + eps, epsd, phif + alpha*x_start
    pd0 = np.sqrt(2*(3*(ad0**2 + 1)/a0**2 - V(p0)))      # Friedmann constraint (6), K=+1
    def rhs(t, y):
        a, ad, p, pd = y
        return [ad, -a*(pd**2 - V(p))/3, pd, -3*(ad/a)*pd - dV(p)]
    def ev_end(t, y):                      # end of inflation: V = phidot^2 (Eq.(8), rho=0); gated to a > 1.3 a_i
        return (V(y[2]) - y[3]**2) if y[0] > 1.3 else 1.0
    ev_end.direction = -1; ev_end.terminal = False
    def ev_crunch(t, y): return y[0] - 0.6
    ev_crunch.direction = -1; ev_crunch.terminal = True
    def ev_big(t, y): return np.log(y[0]) - 600.0
    ev_big.terminal = True
    sol = solve_ivp(rhs, [0.0, t_max], [a0, ad0, p0, pd0], method='DOP853', rtol=1e-12, atol=1e-14, dense_output=True,
                    events=[ev_end, ev_crunch, ev_big], max_step=0.25)
    T = sol.t; a, ad, p, pd = sol.y
    out = dict(sol=sol, V=V, dV=dV, kap=kap, B=B, alpha=alpha, crunch=len(sol.t_events[1]) > 0)
    out['cons'] = np.max(np.abs(ad**2 + 1 - a**2*(pd**2/2 + V(p))/3)/(1 + ad**2))
    if a.max() >= np.sqrt(2):
        i_em = np.argmax(a >= np.sqrt(2)); out['t_em'] = brentq(lambda tt: sol.sol(tt)[0] - np.sqrt(2), T[max(i_em-1, 0)], T[i_em])
    if len(sol.t_events[0]):
        te = sol.t_events[0][0]; ae, ade, pe, pde = sol.sol(te)
        out.update(te=te, Ne=np.log(ae), Om1=1/ade**2, He=ade/ae)
        m = T <= te
        pdd = (-3*(ad/a)*pd - dV(p))
        out['minH'] = np.min((ad/a)[m]); out['minadd'] = np.min((-a*(pd**2 - V(p))/3)[m]); out['maxpdd'] = np.max(pdd[m])
        pos = np.where(m & (pdd > 0))[0]
        out['N_first_pdd_pos'] = np.log(a[pos[0]]) if len(pos) else np.nan
    return out

print("  alpha   x_start   A        fate         t_em     x_em     t_e-t_em   N_e       N_e/(t_e-t_em)  Omega_e-1     (Om_e-1)e^{2N}  1/(H_e a_i)^2  min H     min addot  max phiddot  cons")
rows = []
for alpha, xs, A in [(1.0, -12.0, 0.0), (1.0, -12.0, 1e-5), (1.0, -8.0, 1e-3), (3.0, -12.0, 1e-5), (3.0, -12.0, 1e-7), (3.0, -6.0, 1e-4), (3.0, -6.0, 0.0),
                     (6.0, -12.0, 1e-5), (6.0, -6.0, 1e-4), (6.0, -4.0, 0.0), (10.0, -4.0, 0.0), (3.0, -12.0, -1e-5), (6.0, -12.0, -1e-5), (0.5, -12.0, 1e-5), (0.5, -12.0, 0.0)]:
    o = run_scalar(alpha, xs, A)
    if 'te' in o:
        x_em = o['sol'].sol(o['t_em'])[2]/alpha
        print(f"  {alpha:<6}  {xs:<8}  {A:<+8.0e} {'expands' if not o['crunch'] else 'infl+crunch':<11}  {o['t_em']:<7.2f}  {x_em:<7.3f}  {o['te']-o['t_em']:<9.3f}  {o['Ne']:<8.3f}  {o['Ne']/(o['te']-o['t_em']):<14.4f}  {o['Om1']:<12.4e}  {o['Om1']*np.exp(2*o['Ne']):<14.4f}  {1/o['He']**2:<13.4f}  {o['minH']:<8.1e}  {o['minadd']:<9.1e}  {o['maxpdd']:<+10.2e}  {o['cons']:.1e}")
    else:
        if o['crunch']:
            print(f"  {alpha:<6}  {xs:<8}  {A:<+8.0e} COLLAPSES without inflating: max a/a_i = {o['sol'].y[0].max():.6f}")
        else:
            print(f"  {alpha:<6}  {xs:<8}  {A:<+8.0e} expands; still inflating when the run was stopped at ln(a/a_i) = 600  (N_e > 600);  t_em = {o['t_em']:.2f}, x_em = {o['sol'].sol(o['t_em'])[2]/alpha:.3f}")
    rows.append((alpha, xs, A, o))
for (alpha, xs, A, o) in rows:
    if 'te' in o and not np.isnan(o['N_first_pdd_pos']):
        print(f"     (alpha={alpha}, x_start={xs}, A={A:+.0e}): phiddot first becomes positive at N = {o['N_first_pdd_pos']:.3f} of N_e = {o['Ne']:.3f}, i.e. before the end of inflation")
print("  Notes: x_em = (phi-phi_f)/alpha when a = sqrt2 a_i;  N_e = ln(a_e/a_i) at V = phidot^2;  'cons' = max relative Friedmann-constraint residual.")

print("  Threshold between expansion and collapse within the Einstein-static-asymptotic family (bisection on A at x_start = -12):")
for alpha in [1.0, 3.0, 6.0]:
    def fate(A):
        o_ = run_scalar(alpha, -12.0, A, t_max=400.0)
        return -1 if o_['crunch'] and 'te' not in o_ else +1
    lo, hi = -1e-4, 1e-4
    assert fate(lo) == -1 and fate(hi) == +1
    for _ in range(40):
        mid = 0.5*(lo + hi)
        if fate(mid) > 0: hi = mid
        else: lo = mid
    Bv = 2*(Vi - Vf)*np.exp(-12.0)/(4 - (np.sqrt(Vi)/alpha)**2)
    print(f"     alpha = {alpha}: collapse for A < A_c, expansion for A > A_c, with A_c in [{lo:+.3e}, {hi:+.3e}]   (B = {Bv:.3e}; double-precision resolution of A is ~1e-15)")
print("  -> past-asymptotically static solutions form a one-parameter family; only part of it expands.")

print("  Scaling of Omega-1 with N during the inflating phase (alpha = 1, x_start = -8, A = 1e-3):")
o = [r for r in rows if r[0] == 1.0 and r[1] == -8.0 and r[2] == 1e-3][0][3]
s = o['sol']
for frac in [0.1, 0.3, 0.5, 0.7, 0.9, 1.0]:
    tt = o['t_em'] + frac*(o['te'] - o['t_em'])
    a_, ad_, p_, pd_ = s.sol(tt)
    N_ = np.log(a_)
    print(f"     t = {tt:9.3f}:  N = {N_:9.4f}   Omega-1 = {1/ad_**2:.6e}   (Omega-1) e^(2N) = {np.exp(2*N_)/ad_**2:.5f}   (Omega-1) e^(N)/2 = {np.exp(N_)/ad_**2/2:.3e}")
print("  -> (Omega-1) e^{2N} stays O(1) (it equals 1/(H a_i)^2); (Omega-1)/(2 e^{-N}) -> 0: suppression is e^{-2N}, not e^{-N}.")

print("  After the end of inflation (same run; the paper's equations contain no decay term): oscillating field, curvature parameter regrows:")
for dt in [0, 20, 60, 120, 200]:
    tt = min(o['te'] + dt, s.t[-1]); a_, ad_, p_, pd_ = s.sol(tt)
    print(f"     t - t_e = {tt-o['te']:7.2f}:  ln(a/a_i) = {np.log(a_):9.4f}   Omega-1 = {1/ad_**2:.6e}   (Omega-1)/a = {1/ad_**2/a_:.4e}   H = {ad_/a_:.4e}")

# affine-averaged expansion over the infinite past for the scalar model (null geodesics, comoving congruence)
tf_ = o['t_em'] + 3.0; af = s.sol(tf_)[0]
I_num = quad(lambda tt: s.sol(tt)[0], 0.0, tf_, limit=400)[0]
print(f"  null affine-averaged H_0^C for this run, extending the past analytically (a -> a_i): a_f = {af:.4f}")
for back in [0, 1e2, 1e4, 1e6]:
    I = I_num + back*1.0                       # a ~ a_i = 1 before the start of the numerical run (error < 1e-5 relative)
    print(f"     past cosmic time before start = {back:<8.0f}  affine length = {I:.4e}   H_0^C <= (a_f - a_i)/I = {(af-1)/I:.4e}")

print("=== (iii) neighbours of the emergent solution (radiation + Lambda) ======")
# adot^2 = Lam a^2/3 + C/a^2 - 1 with Lam fixed = 3/2 and C = C_crit (1 + delta).
def classify(delta):
    Cq = 0.5*(1 + delta)
    disc = 1 - 4*Lam*Cq/3                           # roots of Lam u^2/3 - u + C = 0  (u = a^2)
    if disc < 0:
        return "adot^2 > 0 for all a>0: expands monotonically from a=0 (big bang at finite past time), loiters near a_i"
    u1, u2 = (1 - np.sqrt(disc))/(2*Lam/3), (1 + np.sqrt(disc))/(2*Lam/3)
    return f"turning points a = {np.sqrt(u1):.6f}, {np.sqrt(u2):.6f}: either bang->recollapse (a <= {np.sqrt(u1):.4f}) or contraction from infinity -> bounce at {np.sqrt(u2):.4f}"
for d in [1e-6, 1e-3, -1e-6, -1e-3]:
    print(f"  delta = {d:+.0e}: {classify(d)}")
# time spent by the delta>0 (bang) neighbour: finite age
for d in [1e-2, 1e-4, 1e-6, 1e-8]:
    Cq = 0.5*(1 + d)
    age = quad(lambda a: 1/np.sqrt(Lam*a*a/3 + Cq/a/a - 1), 0, 2.0, limit=400, points=[1.0])[0]
    print(f"  delta = {d:.0e}: cosmic time from a=0 to a=2 a_i = {age:.4f} a_i   (grows like -(1/sqrt2) ln(delta) = {-np.log(d)/np.sqrt(2):.3f} + const)")
print("  -> the emergent solution Eq.(10) is the separatrix (delta = 0) between past-singular and bouncing solutions.")
