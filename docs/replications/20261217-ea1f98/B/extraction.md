# B — A past boundary

Revision `a1adfcc5127b20c13b78aefc91d5a8f5298ab004` supplied by caller. Fresh Codex (GPT-6 family) reviewer in caller’s session, no prior exposure to the project’s results. Only packet B, five version-verified public arXiv PDFs (curl, Poppler, Python calculations) and, second, the supplied Lean file. No repository, ledger or linked argument inspected.

## Paths and averages

**gr-qc/0110012v2**, pp. 2–4 §§II–IV (3)–(6),(8)–(11), notes 18–19. Fix one observer geodesic and a continuous timelike geodesic congruence along it, differentiable as needed. Trace backwards from fixed $f$, integrating futurewards $[s,f]$. With signature +−−−, $γ=u·v$, use null affine parameter ($γ>0$) or noncomoving timelike proper time ($γ>1$). Then $H=-γ'/(γ²-v²)=F'$, respectively $F=1/γ$ or $½\log((γ+1)/(γ-1))$. Thus $L\bar H=F_f-F_s≤F_f$ for $L=f-s$. In flat FLRW, $dλ=C a\,dt$, $C>0$, gives $L\bar H=C(a_f-a_s)≤Ca_f=1/γ_f$. Setting $(dλ/dt)_f=1$ gives $L\bar H=1-a_s/a_f≤1$. Positive affine rescaling multiplies both sides equally. BGV's positive-average conclusion leaves the limiting prescription unclear.

**2405.04062v2**, pp. 1–3 §§II–III, Theorems 1–3 (1)–(14). Future tangents, mostly plus, $γ=-u·v$. Theorem 1 takes the lower infimum literally, undefined at $-∞$ without a limit. Theorem 3 fixes path and endpoint, requires $∃Δ>0\;∀s∈(\inf λ,f),\bar H(s,f)≥Δ$. Then $L<F_f/Δ$ internally, $f-\inf λ≤F_f/Δ$ on the maximal past path. Nonparallelism matters. A positive limiting mean at infinite length would also contradict the bound.

Null controls, $dλ=a\,dt$, $[-T,0]$ in cosmic time. Expanding de Sitter $a=e^t$ gives mean 1, length $1-e^{-T}→1$. For (6),(7),(11), $a=(1+e^{2t})/2$, $L=T/2+(1-e^{-2T})/4→∞$, mean $(1-e^{-2T})/(2L)>0$ for every finite cut yet tending to zero (0.604 at T=1, 0.00995 at 100). Both completeness integrals, of $a$ and $a/\sqrt{1+a²}$, diverge to the past here.

**2207.00955v2**, pp. 6–11 §§IV–V (6)–(17),(19), Theorems 1–2, Figs. 3–4, Table I. One positive compact causal segment (15) fails as a diagnostic above. (16) fixes the future endpoint on a maximal past ray. (17) moves both ends. For Fig. 4’s $a=e^t+27/125$, the infimum ensures completeness with complete spatial slices. Averaging $\dot a/a$ in cosmic time gives past limit zero, two-sided means on $[-b,qb]$ tending to $q/(1+q)$ for $q>0$, iterated limits 0 or 1. Parameter normalization unclear. The spacelike choice pp. 8–9 and unsquared inner product (7) complicate identification with BGV.

A single finite maximal past geodesic suffices for regional incompleteness. Generality across paths requires further coverage (BGV §IV). The flat de Sitter patch extends into complete global de Sitter (2207 §I). Test extensions by continuing metric, fields and geodesics across the boundary. Even classical inextendibility would require independent evidence that this geometry exhausts physical reality to infer an absolute beginning.

## Emergence and observation

**gr-qc/0211082v4**, §§II–IV pp. 2–5. Closed radiation plus Λ (10) gives $a=a_i\sqrt{1+e^{\sqrt2 t/a_i}}$, past $(a,H)→(a_i,0)$, future $H→1/(\sqrt2 a_i)$. Finite e-folds to finite time, unlimited past affine length, no exit. (12) prints $2e^{-N_e}$ where (1),(10),(11) imply asymptotically $2e^{-2N_e}$. Separate scalar proposal (16)–(21) tunes $\dot φ_i²=V_i=1/(4πGa_i²)$ without matter. Kinetic energy falls faster, $V>\dot φ²$ until equality ends acceleration, then oscillations around $φ_f$. Test homogeneous instability, decay couplings and actual thermalization. A hot history remains unverified.

**1807.06209v4**, §7.3 (46a,b),(47a,b) pp. 41–42. One-parameter ΛCDM extension, $Ω_K=1-Ω$ (closed negative, compare Ellis (1)–(2), older $Ω_0=1.02±0.02$). All include lowE. Errors shown as (+,−).

|Data|Plik 68%|Plik 95%, Table 4|CamSpec 95%, Table A.2|
|---|---|---|---|
|TT|−.056(+.028,−.018)|−.056(+.044,−.050)|−.058(+.046,−.051)|
|TT cleaned|—|—|−.057(+.045,−.051)|
|TT,TE,EE|−.044(+.018,−.015)|−.044(+.033,−.034)|−.037(+.032,−.034)|
|preceding spectra + lensing|−.0106±.0065|−.011(+.013,−.012)|−.011(+.012,−.013)|
|also BAO|+.0007±.0019|+.0007±.0037|+.0005(+.0038,−.0040)|

CamSpec TT,TE,EE+lowE gives −.037(+.019,−.014) in §7.3. BAO breaks geometric degeneracy. Flatness and small positive curvature remain compatible. Testing emergence requires fitting its own perturbations.

## Independent Lean translation

Lean 4.37.0 checked the supplied `formal/UQ/AffineBound.lean` via stdin. Printed definitions, theorem and examples with `#print`. `#print axioms UQ.affine_bound` reported none.

Lines 8–31 quantify over any ray type and arbitrary predicates for reaching natural number n and passing test k there. ExpansionBound requires, for every ray and positive n,k, that reaching n and passing k implies n≤k. Sustained supplies one ray, a reached positive s and one positive k passed at every reached n≥s. Hence Bounded holds. Some ray has a natural upper bound on every reached n. The proof uses that same ray and k, applying the budget at s to cover earlier samples.

Lines 35–74 check both premises through any positive finite limit with test 0<n≤k. Unlimited reach with that test admits k=n pointwise, satisfies the budget and remains unbounded. Unlimited reach passing all positive tests at positive lengths drops the budget and defeats boundedness. Reaching only 0,1 and always failing gives boundedness without Sustained.

Additional stdin checks passed. A ray reaching through 2 with constantOne refutes the converse to the budget. Dropping positive k allows an unlimited ray passing only k=0. Dropping positivity and reach of s still permits bound max(s,k). The predicates encode no metric. Applying them requires proving the normalized integral bound and that unlimited past extension would reach arbitrarily high samples.
