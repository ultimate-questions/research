# Independent review: spatial curvature and expansion history in arXiv:gr-qc/0211082v4, and Theorem 3 of arXiv:2405.04062v2

Work carried out on 18 and 19 December 2026, from the arXiv files only. All statements about a source carry a locator (arXiv version, TeX line, PDF page, equation number). Three kinds of statement are kept apart and tagged where the distinction matters:

- **[S]** what the source states (quoted or closely paraphrased, with locator);
- **[D]** what follows by derivation (derived by hand here and confirmed by a script; the script is named);
- **[J]** what I judge (interpretation, not derivable from the files).

File paths in this report are relative to the directory that contains it (`work/` holds scripts and their outputs, `src/` the downloads).

Notation in running text: `adot = da/dt`, `addot = d^2a/dt^2`, `Hdot = dH/dt`, `phidot = dphi/dt`; `H = adot/a`; `K` is the curvature index (+1, 0, -1); `N = ln(a/a_i)`.

---

## 0. Findings in brief

1. **Part A, equations.** The v4 paper has 23 numbered equations. Sixteen agree with my independent derivation, one is an observational number that matches its cited source's abstract, five are definitions or assumptions that are internally consistent, and **one does not agree: Eq. (12)**.
2. **Mismatch 1, Eq. (12).** Printed: `Omega_e - 1 ≈ 2 e^{-N_e}`. Derived from the paper's own Eqs. (1), (10), (11): `Omega_e - 1 = 1/(2 sinh^2 N_e) ≈ 2 e^{-2 N_e} = 2 exp(-sqrt2 t_e/a_i)`. The prefactor is right, the exponent is wrong by a factor 2. It is not a convention difference. It is identical in the TeX of v2, v3 and v4 and in the v4 PDF. Nothing later in the paper uses it, and the qualitative statement it supports holds more strongly with the corrected form.
3. **Mismatch 2, text.** v4 states that "the weak energy condition is violated in the past". With the paper's own matter content the weak and null energy conditions hold at all times; the condition that fails while `addot > 0` is the strong one. No equation depends on the sentence.
4. **Infinite past.** The model's Einstein static state is reached only as `t -> -infinity`, never at a finite time. The exact solutions are geodesically complete and singularity-free, with zero affine-averaged expansion over the whole past. They are non-generic: they are the solutions in which the mode that grows toward the past is exactly absent, and the exact radiation solution Eq. (10) is the separatrix between past-singular and bouncing neighbours.
5. **Part B, Theorem 3.** The theorem is correct as a statement about one affinely parametrised geodesic. Its printed statement leaves several needed assumptions implicit (a congruence of unit time-like vectors defined along the whole past of the geodesic; the geodesic not a member of the congruence). Dropping any one of the assumptions about the curve, its parameter, the orientation of the congruence or its domain produces an explicit counterexample. The requirement that the congruence be geodesic is not needed for null geodesics and only serves to keep `gamma > 1` for timelike ones. The hypothesis is sufficient but not necessary for incompleteness.
6. **Theorem 3 applied to the Part A model.** The hypothesis fails (the infimum of the averaged expansion rate is zero), so the theorem is silent, consistently with the completeness of the model.
7. **A statement added in v2 of the Part B paper is false as written.** The Discussion says that any early-universe model respecting the null energy condition in general relativity must be singular or geodesically incomplete. The Part A model (closed, general relativity, null energy condition satisfied, complete, non-singular) is a counterexample, and the same paper cites it. Within FLRW models the statement is correct for `K <= 0`.
8. **Four statements kept apart.** Theorem 3 proves that one path is incomplete. Incompleteness of a region, absence of any extension, and a beginning of all physical reality each need further premises, listed in section 3.8. Controls where the first holds and the later ones fail: de Sitter in flat or open slicing, the Milne universe, the Painlevé-Gullstrand chart of Schwarzschild.
9. **Part C.** The most informative single calculation is the persistence of the quasi-static past of the Part A model once exact tuning is relaxed (classically and in a quantum treatment of the scale factor), measured by the infimum of the affine-averaged expansion rate over the realised past. Section 4 says what each reading predicts.

---

## 1. Sources and identification

### 1.1 Part A source

arXiv:gr-qc/0211082, version 4. From the arXiv listing page for v4 (saved as `src/meta/abs_grqc0211082v4.html`): title "The Emergent Universe: inflationary cosmology with no singularity"; authors George Ellis and Roy Maartens; v4 submitted "Sat, 25 Oct 2003 10:15:41 UTC"; comment "minor changes; version to appear in Class Q Grav"; journal reference "Class.Quant.Grav.21:223-232,2004"; DOI 10.1088/0264-9381/21/1/015. The PDF carries the stamp "arXiv:gr-qc/0211082v4 25 Oct 2003".

| File (under `src/grqc0211082/`) | SHA-256 |
|---|---|
| `v4.pdf` (from `https://arxiv.org/pdf/gr-qc/0211082v4`) | `63b6904d124bafdd90a01e8f3d8c27db41fb20c5ad88a84cee41c42c5aee02cd` |
| `v4.src` (gzip tar from `https://arxiv.org/e-print/gr-qc/0211082v4`) | `04dc068270165a8876a36ca761fb6929ebbfb6d824ae87228490eed9e82f886e` |
| `v4_x/EMERGfin.tex` (the TeX file inside `v4.src`) | `3535e65fa9ca4e55b712f7ab63e412631009c9547f1fccc969ba0c41cab4e421` |
| `v4_x/emerge2.ps` (Fig. 1) | `cb97b1b52f765b17eecaafc5157995af979457a2ad5000ea3e7a0d4bfabb1185` |
| `v1.pdf` / `v1.src` (stamp 25 Nov 2002) | `ddcc6d13552ff346335206f65e3c30e9b21256e343fb49da26b4e7c9ca78586f` / `c716a488c93ec870d931092ebb6a3d949693a87e67f4794ac81a4c6048124c5d` |
| `v2.pdf` / `v2.src` (12 Jun 2003) | `757eb68fcc40aeaad64473148d91e7acf70a7cf5379ee15342d63aa098b36ac6` / `617200be79cd463dfb322357ef46e0d9c4136982fa66a8d6ed4bdcf5254dc612` |
| `v3.pdf` / `v3.src` (stamp 11 Aug 2003) | `827e13ea754c4fe4a97d793c6c47b2e8cde154d96578ee18cca00902bf841640` / `14a7a45fa8a8aac6714da3328a2d94a27ca6162e6aa225971f82764f9951e615` |

TeX line numbers below refer to `v4_x/EMERGfin.tex`. PDF page numbers refer to `v4.pdf` (6 pages).

### 1.2 Part B source

arXiv:2405.04062, version 2. From the arXiv listing page for v2 (saved as `src/meta/abs_2405.04062v2.html`): title "Geodesic completeness, cosmological bounces and inflation"; authors Sebastian Garcia-Saenz, Junjie Hua, Yunke Zhao; v2 submitted "Thu, 19 Sep 2024 03:21:46 UTC"; comment "5 pages; v2: references added"; journal reference "Phys. Rev. D 110 (2024), L061304"; DOI 10.1103/PhysRevD.110.L061304. The PDF carries the stamp "arXiv:2405.04062v2 [gr-qc] 19 Sep 2024". A request for a version 3 returned HTTP 404, so v2 is the latest arXiv version at the time of access.

| File (under `src/a2405/`) | SHA-256 |
|---|---|
| `v2.pdf` (from `https://arxiv.org/pdf/2405.04062v2`) | `e44cbfbee159bff9fdbdd96329c8cc8e7c733afbf87d515a8a1b3c2378a992a5` |
| `v2.src` (from `https://arxiv.org/e-print/2405.04062v2`) | `d563a022478f0cbea6bc2b9a13e595c3a1884eec093423a36e1accb5a1c654d5` |
| `v2_x/AmendedBGV_arxiv2.tex` | `22d96c30015d19fff1625504f4bd122c2b43c5914bd8394b4a44fc02769de3ce` |
| `v1.pdf` / `v1.src` (stamp 7 May 2024) | `6de6ac9c53314ff97000506993668ab8892a4d1136e296ded66304f190fe95d2` / `553a316fce81a54f20fc05de18c66f00c8635e2a55ffc77f744b11024d74dfb6` |
| `v1_x/AmendedBGV.tex` | `17d7ddaf7566059e11fde22cd1728071f9b5c99953148d3b51b5ea5dbfef70ab` |

TeX line numbers in Part B refer to `v2_x/AmendedBGV_arxiv2.tex`; PDF pages to `v2.pdf` (5 pages).

### 1.3 Auxiliary sources opened (PDFs under `src/aux/`, checksums in `work/source_checks.out`)

| Source | Version read (stamp in the PDF) | Used for |
|---|---|---|
| Borde, Guth, Vilenkin, arXiv:gr-qc/0110012 | v2, 14 Jan 2003 | the original theorem, its stated assumption and its own interpretation |
| Easson, Lesnefsky, arXiv:2402.13031 | v1 (20 Feb 2024) and v3 (24 Mar 2026) | the example and the objection that Theorem 3 answers |
| Pavlović, Sossich, arXiv:2305.06719 | v4, 29 Feb 2024 | the earlier statement of the amended form, credited in the v2 footnote |
| Ellis, Murugan, Tsagas, arXiv:gr-qc/0307112 | v2, 6 Nov 2003 | companion paper of Part A, cited there for the potential |
| Mithani, Vilenkin, arXiv:1204.4658 | v1, 20 Apr 2012 | the quantum-stability argument relevant to Part C |
| arXiv listing pages of astro-ph/0302209 and gr-qc/0304039 | abstract pages only | check of Eq. (2) and of reference [13] of Part A |

Only the passages quoted in this report were read closely in these auxiliary papers. Three further PDFs were downloaded and **not read**: arXiv:2404.03016, arXiv:2207.00955, arXiv:1803.07085.

---

## 2. Part A: arXiv:gr-qc/0211082v4

### 2.1 What the paper assumes [S]

- Geometry: Friedmann-Robertson-Walker with scale factor `a(t)` and curvature index `K`; the curvature parameter is defined by Eq. (1), `Omega(t) - 1 = K/(a^2 H^2)` (TeX l.46-48, PDF p.1).
- Theory and matter (l.166-174, p.2): "We do not require exotic physics or matter. The early universe contains a standard scalar field $\phi $ with energy density $\rho _{\phi }= \frac{1}{2}\dot{\phi}^{2}+V(\phi )$ and pressure $p_{\phi }= \frac{1}{2}\dot{\phi}^{2}-V(\phi )$, and possibly also ordinary matter with energy density $\rho $ and pressure $p=w\rho $, where $-{\frac{1 }{3}}\leq w\leq 1$. The cosmological constant is absorbed into the potential $V$. There are no interactions between matter and the scalar field". The models "obey general relativity" (l.120-122).
- Curvature: "Here we consider closed models in which $K=+1$ and $H$ can become zero" (l.118-119, p.1).
- Asymptotic past of the scalar-field model: Eq. (16), `V(phi) -> V_i as phi -> -infinity, t -> -infinity` (l.298-301, p.3); Eq. (17), `(1/2) phidot^2 -> (1/2) V_i = 1/(8 pi G a_i^2)` in the same limit (l.305-309), obtained "with $\rho_{\mathrm{i}}=0$" (l.310-311).
- Initial radius: Eq. (15), `a_i > M_p^{-1}` (l.283-285).
- Late times: Eq. (19), `Lambda = 8 pi G V_f << Lambda_i` (l.345-347); observational input Eq. (2), `Omega_0 = 1.02 ± 0.02` (l.60-62, p.1).

### 2.2 Derivations [D]

All of the following were done by hand from the assumptions in 2.1 and then confirmed by `work/partA_symbolic.py` (output `work/partA_symbolic.out`: 23 checks marked `[OK]`, none failed) and `work/partA_numeric.py` (output `work/partA_numeric.out`). The symbolic script computes the Einstein tensor from the metric rather than starting from the Friedmann equations.

**D1. Field equations with curvature.** For `ds^2 = -dt^2 + a^2(t) [d chi^2 + f_K^2(chi) d Omega^2]` the Einstein tensor has `G_tt = 3 (adot^2 + K)/a^2` and `G^r_r = -(2 a addot + adot^2 + K)/a^2`. With `rho_tot = rho + phidot^2/2 + V` and `p_tot = w rho + phidot^2/2 - V`:

- `H^2 = (8 pi G/3) [rho + phidot^2/2 + V] - K/a^2` (this is Eq. (6));
- `addot/a = -(4 pi G/3)(rho_tot + 3 p_tot) = -(8 pi G/3) [(1+3w) rho/2 + phidot^2 - V]` (Eq. (5));
- subtracting, `Hdot = addot/a - H^2 = -4 pi G [phidot^2 + (1+w) rho] + K/a^2` (Eq. (7));
- separate conservation gives `rhodot + 3(1+w) H rho = 0` and `phiddot + 3 H phidot + V' = 0` (Eqs. (3), (4)); differentiating Eq. (6) and using (3), (4) returns Eq. (5), so the "first integral" statement (l.185) holds;
- `addot > 0` iff `phidot^2 + (1+3w) rho/2 < V` (Eq. (8));
- `H = 0` iff `phidot^2/2 + V + rho = 3K/(8 pi G a^2)` (Eq. (9)); the left side is a total energy density, so with non-negative energy densities and at least one of them positive this needs `K = +1`.

**D2. Curvature parameter.** With `Omega = 8 pi G rho_tot/(3 H^2)`, Eq. (6) gives `Omega - 1 = K/(a^2 H^2) = K/adot^2` (Eq. (1)). For `K = +1` and any model, writing `a = a_i e^N`:

`Omega - 1 = e^{-2N}/(a_i H)^2`.

The suppression with e-folds is therefore `e^{-2N}` whenever `H` is slowly varying; the exponent 2 comes from the definition and does not depend on the matter content.

**D3. Einstein static state.** Setting `a = a_i`, `H = 0`, `addot = 0`, `K = +1` in Eqs. (5) to (7): Eq. (7) gives `(1+w_i) rho_i + phidot_i^2 = 1/(4 pi G a_i^2)` (Eq. (14)); Eq. (5) gives `V_i = (1+3w_i) rho_i/2 + phidot_i^2`, and eliminating `phidot_i^2` gives `(1-w_i) rho_i/2 + V_i = 1/(4 pi G a_i^2)` (Eq. (13)). Special cases: `rho_i = 0` gives `phidot_i^2 = V_i = 1/(4 pi G a_i^2)`, hence Eq. (17) and `Lambda_i = 8 pi G V_i = 2/a_i^2` (Eq. (18)); `phidot_i = 0` gives `V_i = (1+3w_i) rho_i/2` (Eq. (23)).

**D4. The exact solution, Eq. (10).** Closed model with radiation and `Lambda`: `adot^2 = Lambda a^2/3 + C/a^2 - 1`, `C = (8 pi G/3) rho a^4 = const`. A static solution at `a_i` needs a double root of the right side: `Lambda = 3/(2 a_i^2)`, `C = a_i^2/2` (these agree with D3 for `w = 1/3`, `phidot = 0`). Then

`adot^2 = (a^2 - a_i^2)^2/(2 a_i^2 a^2)`.

On the expanding branch, with `y = a^2`: `dy/dt = sqrt2 (y - a_i^2)/a_i`, so `y = a_i^2 [1 + exp(sqrt2 (t - t*)/a_i)]`. Choosing `t* = 0` gives exactly Eq. (10), `a = a_i [1 + exp(sqrt2 t/a_i)]^{1/2}`. Properties: `a -> a_i`, `adot -> 0` as `t -> -infinity`; with `X = exp(sqrt2 t/a_i)`, `adot = X/(sqrt2 sqrt(1+X)) > 0` and `addot = X (X+2)/(2 a_i (1+X)^{3/2}) > 0` for every finite `t`; `Hdot = (a^2 - a_i^2)/a^4 > 0` for every finite `t`. The same double-root equation has four other solutions: the static one, the time reverse of Eq. (10), the inner branch `a = a_i [1 - exp(sqrt2 t/a_i)]^{1/2}`, which is also asymptotically static in the past but collapses to `a = 0` at `t = 0`, and the time reverse of that branch.

**D5. E-folds and curvature for Eq. (10).** `N_e = ln(a_e/a_i) = (1/2) ln(1 + exp(sqrt2 t_e/a_i)) = t_e/(sqrt2 a_i) + (1/2) exp(-sqrt2 t_e/a_i) + ...`, which is Eq. (11) for `t_e >> a_i`. From D2 and D4,

`Omega - 1 = 1/adot^2 = 2 a_i^2 a^2/(a^2 - a_i^2)^2 = 2 e^{2N}/(e^{2N} - 1)^2 = 1/(2 sinh^2 N)`,

exact for all `t`. For `N_e >> 1`: `Omega_e - 1 ≈ 2 e^{-2 N_e} = 2 exp(-sqrt2 t_e/a_i)`. The paper prints `2 e^{-N_e}` (Eq. (12)). The limit of (exact)/(2 e^{-2N}) is 1; the limit of (exact)/(2 e^{-N}) is 0 (`work/partA_symbolic.out`, section 8). Direct numerical integration of the field equations reproduces Eq. (10) to a relative deviation of 4.5e-9 and gives, for example at `t_e = 10 a_i`: `N_e = 7.0711`, `Omega_e - 1 = 1.4427e-6 = 2 e^{-2 N_e}`, whereas `2 e^{-N_e} = 1.70e-3` (`work/partA_numeric.out`, part (i)).

**D6. The scalar-field model with the potential of Eq. (20).** Units `8 pi G = 1`, `a_i = 1`, so `V_i = phidot_i^2 = 2`; `x = (phi - phi_f)/alpha`.

- The potential has the properties the text uses: `V -> V_i` as `phi -> -infinity`; `V(phi_f) = V_f`, `V'(phi_f) = 0`, `V''(phi_f) = 2 (V_i - V_f)/alpha^2 > 0`; `V' < 0` for `phi < phi_f`. The curve in the PostScript figure agrees with `(e^x - 1)^2` on `x` in [-7, 0.70] to a maximum residual of 0.0041 in normalised units (`work/partA_fig1_check.out`).
- Linearising about the static state (`a = 1 + eps`): `eps'' - omega^2 eps = -2 (V_i - V_f) e^{x0 + kappa t}`, with `omega = 2/a_i` and `kappa = phidot_i/alpha`. The solutions that tend to the static state in the past are `eps = B e^{kappa t} + A e^{omega t}`, `B = 2 (V_i - V_f) e^{x0}/(omega^2 - kappa^2)`; the third mode `e^{-omega t}` must be absent. On the constraint surface the static state therefore has two growing directions and one decaying direction, so the past-asymptotically static solutions form a **one-parameter family of trajectories** (after removing time translation), a set of codimension one in the two-parameter family of all trajectories. For a static state with radiation the rate is `omega = sqrt2/a_i`, the exponent of Eq. (10).
- Numerical integration of the full equations (`work/partA_numeric.out`, part (ii)), starting on that family: the sign and size of the growing-mode amplitude `A` decide the outcome. Examples for `alpha = 1`: `A = 0` gives 0.92 e-folds and then recollapse; `A = 1e-5` gives `N_e = 54.5`; with a later start, `A = 1e-3` gives `N_e = 25.9`. For `alpha = 3`, `A = 1e-4` gives `N_e = 248.3`; several runs were still inflating when stopped at `N = 600`. Negative `A` (beyond a threshold of the size of second-order terms) gives collapse to a singularity in the future without inflation. Runs with `alpha = 0.5`, for which `kappa > omega` and `B < 0`, collapsed. The number of e-folds is thus a free parameter of the family, fixed by how far up the plateau the field is when the homogeneous instability takes over.
- During inflation `(Omega - 1) e^{2N} = 1/(H a_i)^2` stays of order one (1.57 rising to 5.3 at the end of inflation in the `alpha = 1`, `A = 1e-3` run), while `(Omega - 1)/(2 e^{-N})` falls from 4.9e-2 to 1.6e-11. The scalar model therefore confirms the `e^{-2N}` law of D2 and D5.
- E-fold count against time: with `V ≈ V_i`, `H -> sqrt(Lambda_i/3) = sqrt(2/3)/a_i`, so `N_e ≈ 0.816 (t_e - t_em)/a_i`, with `t_em` the time of emergence. The runs give 0.76 to 0.79. This is consistent with Eq. (21), `N_e = O(t_e/a_i)`, provided `t_e` is counted from emergence (the scalar model has no preferred origin of `t`).

**D7. Later history and present-day curvature.** For `K = +1`, `Omega - 1 = 1/adot^2` at all times, so `Omega_0 - 1 = (Omega_e - 1) (adot_e/adot_0)^2`: the curvature parameter falls as `e^{-2N}` during inflation, grows again while the expansion decelerates (as `a^2` in a radiation era, as `a` in a matter era), and falls again under late `Lambda` domination. The numerical run continued past the end of inflation shows the regrowth proportional to `a` for the oscillating field. This relation is mine. **The paper derives no bound on the present-day curvature**: it quotes Eq. (2) as an observation, says that "the value of $\ \Omega _{0}-1$ is set by choosing one parameter" (l.81-82, p.1), and otherwise makes qualitative statements (l.158-162; l.583-589, quoted in 2.7).

**D8. Energy conditions.** `rho_tot + p_tot = (1+w) rho + phidot^2 >= 0`, and `rho_tot >= 0` for `V >= 0`: the null and weak energy conditions hold throughout. `rho_tot + 3 p_tot = -(3/(4 pi G)) addot/a`: the strong energy condition fails exactly when `addot > 0`, and is marginal in the static limit. For Eq. (10), `4 pi G (rho + p) = a_i^2/a^4 > 0` at all times.

**D9. Global properties of the exact solution.** In Eq. (10), `a >= a_i > 0` for all `t` in the whole real line and the spatial sections are complete (three-spheres). A geodesic with conserved spatial momentum `P` has `(dt/d lambda)^2 = epsilon + P^2/a^2` (`epsilon` = 1 timelike, 0 null). Null: `lambda = (1/P) ∫ a dt`, which diverges toward the past because `a >= a_i` and toward the future because `a` grows. Timelike: `d tau = dt/sqrt(1 + P^2/a^2) >= dt/sqrt(1 + P^2/a_i^2)`, divergent both ways. The spacetime is null and timelike geodesically complete. The curvature invariants are bounded (Kretschmann scalar `12 [(addot/a)^2 + ((adot^2 + K)/a^2)^2]`). The conformal time `∫ dt/a` diverges toward the past, so there is no particle horizon.

### 2.3 Equation-by-equation comparison

"Check" names the section of `work/partA_symbolic.out` (S) or `work/partA_numeric.out` (N).

| Eq. | TeX line; PDF page | Printed form (v4) | Derived form | Verdict | Check |
|---|---|---|---|---|---|
| (1) | l.46-48; p.1 | `Omega - 1 = K/(a^2 H^2)` | same, from Eq. (6) and `Omega = 8 pi G rho_tot/(3H^2)` | match | S 4 |
| (2) | l.60-62; p.1 | `Omega_0 = 1.02 ± 0.02` | not derivable (observation). The arXiv abstract of astro-ph/0302209, one of the two papers in reference [1], gives "Omega_tot = 1.02 +- 0.02" | match with cited source | listing page |
| (3) | l.176; p.2 | `rhodot + 3(1+w) H rho = 0` | same | match | S 1 |
| (4) | l.177; p.2 | `phiddot + 3 H phidot + V' = 0` | same | match | S 1 |
| (5) | l.180-184; p.2 | `addot/a = -(8 pi G/3)[(1+3w) rho/2 + phidot^2 - V]` | same | match | S 0 |
| (6) | l.186-190; p.2 | `H^2 = (8 pi G/3)[rho + phidot^2/2 + V] - K/a^2` | same; it is a first integral of (5) given (3), (4) | match | S 0, 1 |
| (7) | l.192-195; p.2 | `Hdot = -4 pi G [phidot^2 + (1+w) rho] + K/a^2` | same | match | S 2 |
| (8) | l.197-200; p.2 | `addot > 0 <=> phidot^2 + (1+3w) rho/2 < V` | same | match | S 3 |
| (9) | l.204-207; p.2 | `H_i = 0 <=> phidot_i^2/2 + V_i + rho_i = 3K/(8 pi G a_i^2)` | same | match | S 3 |
| (10) | l.225-228; p.2 | `a = a_i [1 + exp(sqrt2 t/a_i)]^{1/2}` | same: the expanding, past-asymptotically static solution for `Lambda = 3/(2 a_i^2)`, `(8 pi G/3) rho a^4 = a_i^2/2`, unique up to time translation | match | S 6; N (i) |
| (11) | l.233-236; p.2 | `N_e = ln(a_e/a_i) ≈ t_e/(sqrt2 a_i)` | exact `(1/2) ln(1 + exp(sqrt2 t_e/a_i))`; printed form is its leading term for `t_e >> a_i` | match | S 7; N (i) |
| **(12)** | l.240-242; p.2 | `Omega_e - 1 ≈ 2 e^{-N_e}` | exact `1/(2 sinh^2 N_e)`; leading term `2 e^{-2 N_e} = 2 exp(-sqrt2 t_e/a_i)` | **mismatch** (exponent) | S 8; N (i), (ii) |
| (13) | l.262-265; p.3 | `(1-w_i) rho_i/2 + V_i = 1/(4 pi G a_i^2)` | same | match | S 5 |
| (14) | l.266-267; p.3 | `(1+w_i) rho_i + phidot_i^2 = 1/(4 pi G a_i^2)` | same | match | S 5 |
| (15) | l.283-285; p.3 | `a_i > M_p^{-1}` | a choice, not a derived relation. By (14) it is equivalent to `(1+w_i) rho_i + phidot_i^2 < M_p^4/(4 pi)`, compatible with the text's "all of them `<< M_p^4`" (l.287-288) | consistent | by hand |
| (16) | l.298-301; p.3 | `V -> V_i as phi -> -infinity, t -> -infinity` | assumption defining the class of potentials; satisfied by (20) | assumption | S, N (ii) |
| (17) | l.305-309; p.3 | `phidot^2/2 -> V_i/2 = 1/(8 pi G a_i^2)` | same, from (13), (14) with `rho_i = 0` | match | S 5 |
| (18) | l.339-341; p.3 | `Lambda_i = 2/a_i^2` | same | match | S 5 |
| (19) | l.345-347; p.3 | `Lambda = 8 pi G V_f << Lambda_i` | definition plus an assumed hierarchy | definition | none |
| (20) | l.350-353; p.3 | `V - V_f = (V_i - V_f)[exp((phi - phi_f)/alpha) - 1]^2` | a choice; it has the limit (16), a minimum at `phi_f`, and matches Fig. 1 | consistent | N (ii); fig. check |
| (21) | l.363-366; p.3 | `N_e = O(t_e/a_i)` | `N_e ≈ sqrt(2/3) (t_e - t_em)/a_i` on the plateau; numerically 0.76 to 0.79 | match (order statement) | N (ii) |
| (22) | l.502-506; p.5 | `V(phi_f) < V(phi_i), V'(phi_f) = 0 < V''(phi_f)` | defining conditions for the alternative potentials | definition | none |
| (23) | l.512-515; p.5 | `V(phi_i) = (1+3w_i) rho_i/2` | same, from (13), (14) with `phidot_i = 0` | match | S 5 |
| unnumbered | l.129-130; p.2 | closed de Sitter `a = a_i cosh Ht` | solves `adot^2 = H^2 a^2 - 1` iff `a_i = 1/H` (relation not printed) | match | S 9 |

The numbering (1) to (23) in the PDF follows the order of the numbered displays in the TeX (`work/source_checks.out`).

### 2.4 The mismatches

**Mismatch 1: Eq. (12), exponent.**

- *Printed* (TeX l.238-242, PDF p.2): "The curvature parameter at $t_{\mathrm{e}}$ is strongly suppressed by the de Sitter-like expansion: `\Omega_{\mathrm{e}}-1\approx 2e^{-N_{\mathrm{e}}}`". The PDF text layer reads "Ωe − 1 ≈ 2e−Ne . (12)".
- *Derived* [D]: `Omega_e - 1 = 1/(2 sinh^2 N_e) ≈ 2 e^{-2 N_e}` (D5), and in general `Omega - 1 = e^{-2N}/(a_i H)^2` (D2).
- *Convention?* No. `N_e` is defined on the preceding display, Eq. (11), as `ln(a_e/a_i)`, and `Omega - 1` by Eq. (1). No other definition of either appears in the paper. With these definitions the exponent is forced to be `2 N_e`.
- *Typographical slip or algebra slip?* [J] The prefactor 2 is the correct one for this solution, which indicates that the limit `1/adot^2 -> 2 exp(-sqrt2 t_e/a_i)` was obtained correctly and the error entered when the exponent was expressed through `N_e ≈ t_e/(sqrt2 a_i)`: `sqrt2 t_e/a_i` equals `2 N_e`, not `N_e`. Whether that was a slip of algebra or of typing cannot be decided from the files. It is not a rendering artefact: the same expression is in the TeX of v2 (`Emergegq.tex` l.202), v3 (`emerg_gq3.tex` l.235) and v4 (l.241). v1 has no corresponding equation.
- *Size.* The printed form overstates the residual curvature by the factor `e^{N_e} (1 - e^{-2N_e})^2`: 2.2e4 at `N_e = 10`, 1.1e26 at `N_e = 60`. Read as a requirement on e-folds, it doubles the number needed: a target of 1e-50 needs `N = 57.9` by the exact formula and 115.8 by the printed one.
- *Downstream.* The display carries no `\label` in the TeX and is not referred to again. Eq. (21) is said to follow Eq. (11) (l.361-362), not Eq. (12). The paper contains no number computed from Eq. (12). The sentence it supports ("strongly suppressed") is true, and more strongly so, with the corrected exponent. So no number or conclusion in v4 follows the printed form; the conclusions stand with the corrected form. I searched the extracted text of the companion paper gr-qc/0307112v2 for a relation between the curvature parameter and the number of e-folds and found none (search terms: "e-fold", "Ω", "curvature param", "flatness"); I did not read that paper in full.

**Mismatch 2: the energy condition named in the text.**

- *Printed* (l.253-257, PDF p.3): "These universes are singularity-free, without particle horizons, and ever-expanding ($H\geq 0$). Even though Emergent Universes admit closed trapped surfaces, these do not lead to a singularity, since $K=+1$ and the weak energy condition is violated in the past~\cite{ects}."
- *Derived* [D]: with the matter of 2.1 the weak energy condition holds at all times (D8). In the static past `rho_tot + p_tot = 1/(4 pi G a_i^2) > 0`. The condition that fails is the strong one, `rho_tot + 3 p_tot >= 0`, whenever `addot > 0`.
- *Classification* [J]: a wrong name ("weak" where "strong" fits the model), not a convention. Supporting observations: v1 argued with the strong-energy combination ("a singularity occurs at a finite time in the past of an expanding model if $\rho+\rho_{\phi} +3(p+p_{\phi})>0$", `etinf7.tex` l.95-97); the arXiv abstract of the cited reference (gr-qc/0304039) says that closed trapped surfaces "need not imply a cosmological singularity when the spatial hypersurfaces are compact" and that de Sitter spacetime "obeys the null convergence condition but is non-singular in the k=+1 frame". The body of that reference was not opened. The sentence is present in v2 (l.221), v3 (l.250) and v4 (l.256).
- *Downstream.* None for the equations. The conclusion of the sentence (no singularity) is correct for the exact solutions by D9. The sentence does matter for how the model is compared with theorems that assume the null or weak energy condition: the model satisfies those conditions, and it avoids such theorems through `K = +1`, not through an energy-condition violation (see 3.9).

### 2.5 Other statements in the text that were checked

| Statement (v4 locator) | Result |
|---|---|
| "The only way to satisfy Eq. (9) with non-negative energy densities is if $K=+1$." (l.208-210) | [D] correct (D1), excluding the empty case where all densities vanish |
| "In the infinite past, $t\to-\infty$, the model is asymptotically Einstein static, $a\to a_{\rm i}$. Inflation occurs for an infinite time to the past, but at any finite time $t_{\mathrm{e}}$, there is a finite number of e-folds" (l.229-232) | [D] correct (D4, D5) |
| "singularity-free, without particle horizons, and ever-expanding ($H\geq 0$)" (l.253-254) | [D] correct for Eq. (10) and for the expanding members of the scalar family (D9, D6); `H > 0` at every finite time, with infimum 0 not attained. Not every past-asymptotically static solution expands (D4, D6) |
| "Dynamically, this case is equivalent to a stiff fluid, $w_{\mathrm{i}}=1$, plus cosmological constant" (l.277-279) | [D] correct on an exactly flat potential; then `adot^2 = (a^2 - a_i^2)^2 (2a^2 + a_i^2)/(3 a^4 a_i^2)` (S 10) |
| "Since $\ddot\phi<0$ and $V^{\prime}<0$, while $\dot\phi>0$, the Klein-Gordon equation~(\ref{kg}) shows that the universe is expanding ($H>0$ )." (l.317-319) | [D] the implication is valid. The premise `phiddot < 0` holds in the emergence phase (linearised solution) but not later: in the runs `phiddot` first becomes positive after 2.8 to 4.2 e-folds, long before the end of inflation. `H > 0` continues to hold there for a different reason (`adot > 0` and `addot > 0`). Minor |
| "The infinite time of inflation ... produces a finite amount of inflation (and a finite redshift to the initial Einstein static state)." (l.356-359) | [D] correct: `N` and `1 + z = a_0/a_i` are bounded because `a >= a_i` |
| "It is of course unstable to \emph{homogeneous} perturbations ... This instability is crucial for producing an inflationary era." (l.473-476) | [D] correct: growth rates `2/a_i` (scalar field) and `sqrt2/a_i` (radiation); the runs of D6 show that the instability mode sets the number of e-folds |
| "It is neutrally stable against inhomogeneous linear perturbations when $\rho _{ \mathrm{i}}=0$ ..." (l.468-473) | not checked |
| "It is possible to find other realizations of the scenario in which the universe starts expanding from an Einstein static state at a finite time in the past." (l.494-497) | [D] not possible within the classical equations alone: an exact equilibrium of a smooth autonomous system cannot be left in finite time (uniqueness of solutions). It needs an external trigger; the paper itself invokes tunnelling (l.519-520) and "a perturbation" (l.524-526) |
| "If one requires, within classical and semi-classical general relativity theory, a non-singular universe with standard fields and matter, then this is only possible if $K=+1$." (l.552-554) | [D] correct in this sense: for `K <= 0` and `rho + p >= 0`, Eq. (7) gives `Hdot <= 0`, and an expanding model is then past-incomplete (see 3.6). The incomplete models are either singular or are charts of a larger spacetime (flat or open de Sitter, Milne); the complete form of de Sitter is its `K = +1` slicing |
| Reference [13] is printed as "Gen. Rel. Grav. {\bf 35}, 1307 (2003)" (l.655-656) | the arXiv listing of gr-qc/0304039 gives "Gen.Rel.Grav. 35 (2003) 1309-1319". Journal not reachable, so the first page was not confirmed |

### 2.6 PDF, TeX, earlier versions, journal version

- **PDF against TeX (v4).** The sequence of words of the TeX body was compared with the PDF text layer: 2193 of 2270 words match in order, and every unmatched run is found elsewhere in the PDF text once column order and hyphenation are allowed for (`work/pdf_vs_tex.out`). Equation numbering and the rendering of Eq. (12) were checked directly. The other displayed equations were read in the TeX; their rendering in the PDF was not compared symbol by symbol.
- **v3 to v4.** All 21 display blocks (23 numbered equations) are identical after whitespace removal (`work/source_checks.out`). The text differs in five places (`work/tex_diff_grqc_v3_v4.out`), three of which concern curvature: v3's statement that the data "marginally prefer $K=+1$" became "include the possibility that $K=+1$" (v4 l.58-59); a parenthesis was added, "(Note that the true global value of $\Omega_0$ and its observed value in the local Hubble volume may differ due to cosmological perturbations seeded by inflation.)" (l.67-69); and the two closing sentences on non-falsifiability (l.583-589) were added. A sentence on fine-tuned initial conditions (l.79-80) was also added.
- **v2 to v3.** A substantial rewrite and expansion (about 2970 words to about 4410; `work/tex_diff_grqc_v2_v3.out`), including the section headings and the fine-tuning discussion.
- **v2 to v4, equations.** Display equations differ only in notation (`a_*` becomes `a_i`, `V(phi)` becomes `V_i` in Eqs. (9) and (13), `\over` becomes `\frac`, punctuation). Eq. (12) and the "weak energy condition" sentence are already in v2. The v2 title was "The Emergent Universe: Inflationary cosmology with no singularity and no quantum gravity era".
- **v1.** A different, shorter paper in content and title ("Eternal inflation without quantum gravity"), with 12 numbered equations; it has the field equations but no analogue of Eqs. (10) to (12).
- **Journal version.** Class. Quantum Grav. 21 (2004) 223 was **not reachable** (section 6). Whether Eq. (12) or the energy-condition sentence was changed in print is not known to me.

### 2.7 The infinite past: what is assumed, what is claimed, what follows

**Assumed [S].** `K = +1`; general relativity with a minimally coupled scalar field and optional ordinary matter (2.1); a potential that becomes flat, Eq. (16); kinetic energy tending to the static value, Eq. (17), with `rho_i = 0` in the simple model. The paper says these are tuned: "The specific geometrical fine-tuning problem in the Emergent models is the requirement of a particular choice of the initial radius $a_{\mathrm{i}}$, or equivalently a specific unique choice of the primordial cosmological constant, Eq.~(\ref{pcc}). This choice must then be supplemented by a further fine-tuning -- a choice of initial kinetic energy such that Eq.~(\ref{aes}) holds." (l.379-384, p.4).

**Claimed [S].**

- Abstract (l.26-30, p.1): "positive curvature allows for cosmologies that originate as Einstein static universes, and then inflate and later reheat to a hot big bang era. These cosmologies have no singularity, no ``beginning of time", and no horizon problem."
- l.145-153 (p.2): "The universe has a finite initial size, with a finite amount of inflation occurring over an infinite time in the past ... There is {\em no} horizon problem, since the initial state is Einstein static. Since they start as Einstein static, they avoid a singularity."
- On the singularity theorems (l.106-111, p.1): "the models we present escape this conclusion, because they do not satisfy the geometrical assumptions of these theorems. Specifically, the theorems assume either (a)~that the universe has open space sections, implying $K=0$ or $-1$, or (b)~that the Hubble expansion rate $H=\dot{a}/a$ is bounded away from zero in the past, $H>0$."
- A concession (l.492-494, p.5): "the fact that the initial Einstein static state is only achieved asymptotically in the infinite past could be seen as a disadvantage."
- Conclusions (l.538-540, p.5): "giving past-infinite inflation from an asymptotically initial Einstein static state, with a bounded number of e-folds and redshift".
- On testability (l.158-162, p.2): "Therefore they are not vulnerable to future reductions in the observed value of $\Omega_0-1$ below 0.02 (provided that it remains positive)"; and (l.583-589, p.5 to 6): "if the Universe is in fact exactly flat, observations will not be able to rule out a very tiny positive curvature ... the Emergent Universe with perturbatively small curvature cannot be falsified by observations".

**What follows from the equations [D].**

1. The static state is a limit, not a state at any time. `a - a_i`, `H` and `addot` are strictly positive at every finite `t` in Eq. (10); the static values are approached like `exp(sqrt2 t/a_i)`. There is no first moment and no "initial state" in the sense of data at a time.
2. For the exact solution the past is complete: cosmic time runs over the whole real line and every timelike and null geodesic has infinite affine length to the past (D9). In that sense "no beginning of time" and "no singularity" are correct statements about Eq. (10), and "no horizon problem" follows from the divergence of conformal time.
3. `H > 0` at all finite times but its infimum is zero. So the literal condition "`H > 0`" in (b) of the paper's description of the theorems is satisfied by the model; what the model violates is a uniform lower bound, and more precisely the positivity of the affine average. For a null geodesic and the comoving congruence, the average of `H` over affine parameter from `t_0` to `t_f` is `(a_f - a_0)/∫ a dt <= (a_f - a_i)/(a_i (t_f - t_0))`, which tends to zero: 0.689 for `t_0 = 0`, 3.3e-5 for `t_0 = -1e6` with `t_f = 5` (`work/partA_numeric.out`). The assumption actually stated in gr-qc/0110012v2 is this averaged one: "requiring only that a congruence with Hav > 0 can be continuously defined along some past-directed timelike or null geodesic" (p.2), with "Hav" defined as "an average over the affine parameter" (p.2). That theorem does not assume open sections. The paper's item (a) may describe the earlier theorems in its reference [6], which I did not open.
4. What makes the average vanish is that `∫ a dt` diverges because `a` is bounded below. A Hubble rate that merely tends to zero is not enough: for `a = (-1/t)^3`, `H = 3/abs(t) -> 0`, yet null geodesics are past-incomplete (control C9 in 3.7).
5. Curvature is not small in the past: `Omega - 1 = 1/adot^2 -> infinity` as `t -> -infinity`.
6. The solutions with an infinite static past are non-generic. For radiation plus `Lambda`: writing `C = C_crit (1 + delta)`, `delta > 0` gives a big bang at finite time followed by a loitering phase whose length grows like `(1/sqrt2) ln(1/delta)` (cosmic time from `a = 0` to `a = 2 a_i`: 5.02, 8.27, 11.53, 14.78 for `delta` = 1e-2, 1e-4, 1e-6, 1e-8); `delta < 0` gives, for the solutions that reach large `a`, contraction from infinite size and a bounce; `delta = 0` is the separatrix (`work/partA_numeric.out` part (iii), `work/partC_discriminator.out`). For the scalar model the decaying mode must vanish exactly (D6). A disturbance of relative size `d` in the unstable direction applied at time `t_p` changes the growing-mode amplitude by `d exp(-omega t_p)`, which is unbounded as `t_p -> -infinity`: the solution is arbitrarily sensitive to the remote past.
7. Even inside the tuned family the outcome is not fixed: the sign of the growing mode decides between expansion and collapse, and its size decides the number of e-folds (D4, D6).

**Judgment [J].** The paper's mathematical claims about its exact solutions (no singularity, no particle horizon, finite e-folds over an infinite time, unbounded past proper time) are correct. The phrases "originate as", "start as" and "initial state" are loose: the equations give an asymptote, which the paper concedes in its section V. The escape from the incompleteness theorem is real for the exact solutions and rests on the vanishing affine-averaged expansion, which in turn rests on exact tuning that the paper acknowledges. Whether such a tuned, infinitely long quasi-static past is physically admissible is not settled by the paper's equations; it is the open question taken up in section 4.

---

## 3. Part B: Theorem 3 of arXiv:2405.04062v2

### 3.1 The statement and everything it depends on [S]

All quotations are from `AmendedBGV_arxiv2.tex` (v2). The paper's displayed equations are numbered (1) to (15) in the PDF; Theorem 3 is on PDF p.3. In the quotations below a displayed equation is given inline in a code span, and `\label` commands are omitted; nothing else is changed.

**Spacetime, congruence, curve** (l.48, p.1 to 2): "Consider a spacetime $(\mathcal{M},g)$ and let $u^{\mu}$ be a time-like vector field such that the integral curves of this field define a future-oriented time-like geodesic congruence. Let $\mathcal{C}(\lambda)$ be a time-like or light-like geodesic curve (the `observer') with tangent $v^{\mu}$ and affine parameter $\lambda$."

**The quantity that is averaged** (l.48-52, the paper's Eq. (1)): "We define the expansion rate of the congruence, or `generalized Hubble parameter', with respect to the geodesic $\mathcal{C}$ as `H(\lambda)\equiv\frac{v_{\mu}v^{\nu}\nabla_{\nu}u^{\mu}}{v^2+\gamma^2}` where $v^2\equiv v^{\mu}v_{\mu}=-1$ or 0 respectively for the time-like and null cases (we use the mostly plus metric signature), $\gamma\equiv -v^{\mu}u_{\mu}$, and $u^{\mu}$ in this definition is taken to be evaluated on $\mathcal{C}(\lambda)$".

**Average, end points, completeness** (l.54-58, Eq. (2)): "`H^{\mathcal{C}}_{\rm av}\equiv \frac{1}{\lambda_f-\lambda_i}\int^{\lambda_f}_{\lambda_i}\d\lambda \, H(\lambda)` where $\lambda_f$ is a reference value of the affine parameter, and $\lambda_i$ is taken as the infimum of the parameter for the geodesic under consideration. The geodesic is past-incomplete if $\lambda_i>-\infty$; otherwise it is past-complete." Footnote (l.41, p.1): "We say that a (null or time-like) geodesic is past- or future-complete if it may be extended indefinitely into the past or future, respectively. ... We say that a spacetime is past- or future-complete if all (null and time-like) geodesics are past- or future-complete, respectively."

**The function F and its sign** (l.60-72, Eqs. (3), (4)): the identity `H_av = (F(\lambda_f)-F(\lambda_i))/(\lambda_f-\lambda_i)` with `F = 1/\gamma` if C is light-like and `F = \frac{1}{2}\log\frac{\gamma+1}{\gamma-1}` if C is time-like, followed by: "Notice that $\gamma>0$ for null geodesics and $\gamma>1$ for time-like geodesics (since both $u^{\mu}$ and $v^{\mu}$ are future-oriented and not parallel), hence $F(\lambda)>0$ for all $\lambda\in(\lambda_i,\lambda_f)$."

**Theorem 3** (l.106-110, Eq. (8), p.3), verbatim from the TeX:

> \textbf{Theorem 3 (amended BGV).} Assume there exists $\Delta>0$ such that
> \beq H^{\mathcal{C}}_0\equiv \frac{1}{\lambda_f-\lambda_0}\int^{\lambda_f}_{\lambda_0}\d\lambda \, H(\lambda) \geq \Delta \,, \eeq
> for all $\lambda_0\in(\lambda_i,\lambda_f)$. Then the geodesic $\mathcal{C}$ is past-incomplete. Note that $\Delta$ may in general depend on the reference parameter $\lambda_f$.

A footnote attached to the last sentence (new in v2) reads: "After the submission of the first version of this work to the arXiv we became aware of Ref.\ \cite{Pavlovic:2023mke}, where the amended version of the BGV theorem was also given. We thank Petar Pavlovic for bringing his work to our attention."

**Its proof** (l.112-120, Eqs. (9), (10)), verbatim:

> \textit{Proof.} As in the original proof, we have here the identity
> \beq H^{\mathcal{C}}_0=\frac{F(\lambda_f)-F(\lambda_0)}{\lambda_f-\lambda_0} \,. \eeq
> From the hypothesis and the fact that $F(\lambda)>0$ we then obtain
> \beq \Delta\leq H^{\mathcal{C}}_0<\frac{F(\lambda_f)}{\lambda_f-\lambda_0} \quad\Rightarrow\quad \lambda_0>\lambda_f-\frac{F(\lambda_f)}{\Delta} \,. \eeq
> Since this holds for any $\lambda_0\in(\lambda_i,\lambda_f)$, it follows that $\lambda_i\geq \lambda_f-\frac{F(\lambda_f)}{\Delta}$.$\qed$

**Stated domain of validity.** Introduction (l.43, p.1): "We propose here a simple amendment to the BGV theorem which we claim closes all such loopholes. Our proposal maintains essentially all the simplicity (including its rather direct proof) and generality of the original, being still applicable to generic spacetimes and to any metric theory of gravity." Discussion (l.185, p.5): "Since our proposal, Theorem 3, is applicable to any spacetime, we expect it to be useful in addressing this problem." Abstract: "Our results are purely kinematic and do not assume general relativity or energy conditions." The framing assumption (l.37, p.1) is "a sufficiently low-energy regime such that a metric description of spacetime is applicable".

**Structure of the statement, item by item.**

| Item | Content |
|---|---|
| Class of curves | one time-like or light-like geodesic C; by the parenthetical remark at l.72, not parallel to `u` (so not a member of the congruence) |
| Parametrisation, normalisation | affine parameter; `v^2 = -1` (proper time) or `v^2 = 0`. For a null geodesic the affine parameter is fixed only up to `lambda -> c lambda + d` with `c > 0`; then `H`, `F` and `Delta` all scale by `1/c`, so the hypothesis and the bound are unaffected [D] |
| Averaged quantity | `H(lambda)` of the paper's Eq. (1), averaged with respect to affine parameter |
| Interval and end points | `[lambda_0, lambda_f]`; `lambda_f` is a fixed reference value; `lambda_0` ranges over all of `(lambda_i, lambda_f)`; `lambda_i` is the infimum of the parameter of the geodesic |
| Limits | none is taken. The hypothesis is the uniform bound `inf over lambda_0 of H_0^C > 0` |
| Order of quantifiers | given the spacetime, the congruence `u`, the geodesic C and `lambda_f`: there exists `Delta > 0` such that for all `lambda_0` in `(lambda_i, lambda_f)`, `H_0^C(lambda_0) >= Delta`. `Delta` may depend on `lambda_f` (and on C and `u`) |
| Spacetime assumptions | a Lorentzian manifold with a time-like vector field whose integral curves are future-oriented time-like geodesics. No symmetry, field equation or energy condition |
| Conclusion | `lambda_i >= lambda_f - F(lambda_f)/Delta`: the one geodesic C is past-incomplete |

### 3.2 Reconstruction of the proof [D]

1. Along an affinely parametrised geodesic (`v^nu nabla_nu v^mu = 0`), `d gamma/d lambda = -v^nu nabla_nu (u_mu v^mu) = -v^mu v^nu nabla_nu u_mu`. Only the geodesic equation for C and metric compatibility are used.
2. Hence `H = -(d gamma/d lambda)/(gamma^2 + v^2)`. Null case: `H = d(1/gamma)/d lambda`. Time-like case: `d/d gamma [(1/2) log((gamma+1)/(gamma-1))] = -1/(gamma^2 - 1)`, so `H = dF/d lambda` with the paper's `F`.
3. Integrating over `[lambda_0, lambda_f]` gives the paper's Eq. (9). This needs `u` to be continuously differentiable along that segment of C and, in the time-like case, `gamma > 1` on it.
4. `F > 0`. Null: `gamma = -u.v > 0` because `u` is future-directed time-like and `v` future-directed null. Time-like: for unit future-directed time-like vectors `gamma >= 1` with equality only if `u = v`; if `u` is a geodesic field and `u = v` at one point of C, then C is the integral curve of `u` through that point, so a non-member has `gamma > 1` everywhere.
5. `Delta <= H_0^C = (F(lambda_f) - F(lambda_0))/(lambda_f - lambda_0) < F(lambda_f)/(lambda_f - lambda_0)`, so `lambda_f - lambda_0 < F(lambda_f)/Delta` for every admissible `lambda_0`.
6. Taking the infimum over `lambda_0`: `lambda_f - lambda_i <= F(lambda_f)/Delta`, finite.

Every step is valid. The identity of step 3 was checked numerically by integrating geodesics and the quantity `v_mu v^nu nabla_nu u^mu` in six geometries (closed FLRW with the scale factor of Part A, Milne, flat de Sitter, Kasner, Schwarzschild in Painlevé-Gullstrand coordinates, and Minkowski space with an accelerated unit field): the two sides agree to between 5e-15 and 1.5e-13 (`work/partB_identity.out`).

Further facts that follow from the same steps [D]:

- The hypothesis forces `H(lambda_f) >= Delta > 0` (let `lambda_0 -> lambda_f`).
- The bound is attained: in flat de Sitter (`a = e^{Ht}`) the past affine length of a null geodesic is `a_f/H` and the past proper time of a time-like geodesic with comoving momentum `c` is `asinh(a_f/c)/H`, both equal to `F(lambda_f)/Delta`.
- A weaker hypothesis suffices: if `H_0^C(lambda_n) >= Delta` along some sequence `lambda_n -> lambda_i`, steps 5 and 6 go through unchanged.
- Contrapositive: along a past-complete geodesic, `H_0^C(lambda_0) < F(lambda_f)/(lambda_f - lambda_0) -> 0`, so the upper limit of `H_0^C` as `lambda_0 -> -infinity` is not positive, for every admissible congruence.

### 3.3 Assumption-by-assumption table

"Evidence" refers to `work/partB_counterexamples.out` (CE, with its item letter), `work/partB_identity.out` (ID) or `work/partB_models.out` (MOD).

| # | Assumption | Where it appears in v2 | Needed? | Evidence when dropped or weakened |
|---|---|---|---|---|
| 1 | C is a geodesic | l.48 | needed | CE (a): in flat de Sitter the accelerated curve `x = -beta e^{-t}` has constant `gamma = 1/sqrt(1 - beta^2)`, `H = 1` at every point, constant bounded proper acceleration, and infinite past proper time. Hypothesis holds with `Delta = 1`, conclusion fails. The identity of step 1 acquires an extra term |
| 2 | the parameter is affine | l.48 | needed | CE (c): a null geodesic of flat de Sitter parametrised by cosmic time has "average" 1 on an infinite parameter range; with the affine parameter the range is 1 |
| 3 | C is not a member of the congruence (`gamma > 1`) | only the parenthesis at l.72; absent from the theorem statement | needed | CE (b): for a comoving worldline `H` is 0/0 and `F` is infinite; with the natural value `H = adot/a` flat de Sitter gives `H = 1` and infinite past proper time. For neighbours the bound `asinh(a_f/c)` grows without limit as `c -> 0` (0.88, 3.00, 7.60, 14.51, 28.32 for `c` = 1, 1e-1, 1e-3, 1e-6, 1e-12) |
| 4 | `u` is future-oriented | l.48 | needed | CE (d): in contracting de Sitter `a = e^{-t}` the field `u = -d/dt` gives `H = +1` along a past-complete null geodesic; then `F = 1/gamma < 0` and step 4 fails |
| 5 | `u` has unit norm | not stated; implied by `gamma > 1` and by the form of `F` | needed for time-like C; not needed for null C (step 4 only needs `gamma > 0`) | by inspection of steps 2 and 4 |
| 6 | `u` is geodesic | l.48 | not needed for the identity, and not needed at all for null C. For time-like C it only guarantees `gamma > 1` for non-members | ID 6: with an accelerated unit field in Minkowski space the identity holds to 2e-14; but a geodesic of rapidity 0.1 becomes tangent to that field at `lambda = 0.4328`, where `F` diverges |
| 7 | `u` is defined and differentiable along the whole of C to the past of `lambda_f` | implicit in "for all $\lambda_0\in(\lambda_i,\lambda_f)$" with `lambda_i` the infimum for the geodesic | needed for a conclusion about C in the given spacetime | CE (g): in global de Sitter with the flat-slicing congruence, `H = 1` and `H_0^C = 1` on `lambda` in (-1, 0); the null geodesic leaves the domain of the congruence at `lambda = -1` and continues to `lambda -> -infinity`. With a congruence given on a region only, the theorem yields incompleteness of the part of C inside that region |
| 8 | one `Delta > 0` for all `lambda_0` (uniform bound) | theorem statement | needed, as against positivity of `H` or of `H_0^C` for each `lambda_0` | MOD A1 and C8: `H > 0` and `H_0^C > 0` for every `lambda_0`, infimum 0, both spacetimes complete. `Delta = 0` is not enough (static spacetime with a static congruence) |
| 9 | the bound holds for all `lambda_0` | theorem statement | stronger than needed: a sequence tending to `lambda_i` suffices | CE (f): `a = e^t + sum_n n exp(-((t+n)/w_n)^2)`, `w_n = e^{-n}/n^2`; total past null affine length 1.813 (incomplete), yet `H_0^C < 0` at `t_0 = -n` for `n >= 2` (-0.72, -2.22, -10.5 at `n` = 2, 5, 20), so no `Delta` exists for any `lambda_f`; between spikes `H_0^C ≈ 0.55` |
| 10 | homogeneity and isotropy | not assumed | not needed | ID 4, 5 and MOD: Kasner and Schwarzschild |
| 11 | field equations, energy conditions, dimension | not assumed | not needed | nothing in steps 1 to 6 uses them |
| 12 | sign of `K` | not assumed | does not enter: for the comoving congruence `F` and `lambda` depend on `a(t)` only. `K` matters through the dynamics (`Hdot = -4 pi G (rho + p) + K/a^2`) and through extendibility | MOD: every sign of `K` occurs with hypothesis met and (kinematically) with hypothesis not met |
| 13 | the spacetime is inextendible | not assumed, not claimed | the conclusion is relative to the manifold on which C and `u` are given | MOD C1, C3, C4 and the Schwarzschild chart: hypothesis met, conclusion true, spacetime extendible |
| 14 | the condition is necessary for incompleteness | not claimed | it is not necessary | Kasner, null geodesic along the contracting axis: `H < 0` everywhere, affine length to `t = 0` equal to 1.5; also row 9 |

### 3.4 Classes of causal curve [D]

| Class | Hypothesis | Conclusion |
|---|---|---|
| null geodesic, affine parameter | well defined (`F = 1/gamma`) | follows when the hypothesis holds |
| time-like geodesic not in the congruence, proper time | well defined | follows when the hypothesis holds; the bound `F(lambda_f)/Delta` depends on the geodesic and is not uniform over geodesics |
| time-like geodesic in the congruence (comoving observer) | undefined (`gamma = 1`) | not covered. It can be false: comoving observers have infinite past proper time in C1, C9, C10 below while all other causal geodesics are incomplete. It can be true for other reasons (C3 to C6) |
| time-like geodesic tangent to a non-geodesic `u` at a point | `F` diverges there | not covered across the tangency |
| accelerated causal curve | the expression can be evaluated | does not follow (row 1); the theorem says nothing about observers with bounded acceleration |
| causal geodesic with a non-affine parameter | the expression can be evaluated | does not follow (row 2) |
| space-like geodesic | not defined by the paper | outside the theorem |

### 3.5 Relation to the original theorem and to earlier statements

- [S] The paper states the original result as its Theorem 1 (l.74, p.2), "If $H^{\mathcal{C}}_{\rm av}>0$, then the geodesic $\mathcal{C}$ is past-incomplete", and diagnoses (l.92-93, p.2): "The trouble here is that the theorem assumes that the initial parameter $\lambda_i$ can be taken to be `strictly equal' to $-\infty$, which of course yields an ill-defined expression for $H^{\mathcal{C}}_{\rm av}$. A complete geodesic is defined by the range $\lambda\in(-\infty,\infty)$, therefore if $H^{\mathcal{C}}_{\rm av}>0$ for all $\lambda_i\in(-\infty,\lambda_f)$, then it does not follow that the geodesic is past-incomplete."
- [S] gr-qc/0110012v2: the assumption is "that a congruence with Hav > 0 can be continuously defined along some past-directed timelike or null geodesic" (p.2); "Defining Hav to be an average over the affine parameter" with the bound of its Eq. (5), "we see that any backward-going null geodesic with Hav > 0 must have a finite affine length, i.e., is past-incomplete" (p.2); general case: "if Hav > 0 along any null or noncomoving timelike geodesic, then the geodesic is necessarily past-incomplete" (p.3). The congruence is local: "We do not require that this congruence be defined throughout spacetime, just along O" (footnote [18], p.4).
- [D] If the average over a past-complete geodesic is read as the limit of averages over `[lambda_0, lambda_f]`, it cannot be positive (contrapositive in 3.2). With that reading the original statement is correct and the Easson-Lesnefsky example has average zero. The conclusion fails only for the reading "positive for each finite `lambda_0`".
- [S] arXiv:2402.13031 says the same in both versions I opened. v1 (p.3): "In such case Eq. 10 yields Havg = 0, and one may then argue that the BGV theorem does not apply." v3 (p.5): "Hence, with this limit taken, there is no conflict; the spacetime is geodesically complete exactly because it evades the BGV hypothesis in the infinite-past limit", and its footnote 5 gives "A precise, nonambiguous hypothesis", namely a positive limit of `(1/L) ∫_{-L}^{0} H dλ` as `L -> infinity`. The average displayed in its v1 Eq. (10) is taken over cosmic time `t`, which is not an affine parameter (row 2 of 3.3).
- [S] arXiv:2305.06719v4 (p.5) already has the uniform-bound form: "let c ∈ R, c > 0 and tf ∈ R, if ∀ti < tf , 0 < c < Hav (ti , tf ) then it follows λ(tf ) − λ(ti ) < 1/c, that is, the geodesics are past-incomplete".
- [J] Theorem 3 is therefore a correct and explicit restatement of the original inequality with the uniform bound written into the hypothesis. It has no false positives, which is the sense in which "closes all such loopholes" (l.43) is right. Its hypothesis is somewhat stronger than needed (row 9), and it has false negatives (row 14).

### 3.6 What the theorem says in FLRW spacetimes [D]

For the comoving congruence `u = d/dt` of `ds^2 = -dt^2 + a^2(t) d Sigma^2` (any complete spatial metric):

- null geodesic: `gamma = 1/a`, `F = a`, `d lambda = a dt`, `H(lambda) = adot/a`, so `H_0^C = (a_f - a_0)/∫_{t_0}^{t_f} a dt`;
- time-like geodesic with comoving momentum `c`: `gamma = sqrt(a^2 + c^2)/a`, `F = asinh(a/c)`, `d tau = a dt/sqrt(a^2 + c^2)`, `H = adot/a`, so `H_0^C = [asinh(a_f/c) - asinh(a_0/c)]/∫ a dt/sqrt(a^2 + c^2)`.

These agree with the paper's values of `gamma` (l.72). The paper's printed Eq. (11) and Eq. (12) were reproduced numerically (0.84983 at a test point; 2.16667, above the bound 2.0).

Consequences:

1. **Equivalence with the integral criterion when `a` is monotonic.** If `adot > 0` on the past of `t_f`, then `H_0^C` (null) is continuous and positive, tends to `H(t_f) > 0` as `t_0 -> t_f` and to `(a_f - a_past)/L_total` at the past end. So the hypothesis of Theorem 3 holds if and only if the total past affine length `L_total = ∫ a dt` is finite. In this class Theorem 3 has the same content as the criterion the paper calls Theorem 2.
2. **`K <= 0` with the null energy condition.** In general relativity `Hdot = -4 pi G (rho + p) + K/a^2 <= 0`, so `H(t) >= H(t_f)` on the past. If `H(t_f) > 0`, every non-comoving causal geodesic satisfies the hypothesis with `Delta = H(t_f)` and is past-incomplete within the chart. By time reversal, if `H < 0` at some time the model is future-incomplete. So a non-static FLRW model with `K <= 0` that obeys the null energy condition in general relativity is incomplete in at least one time direction.
3. **`K = +1`.** `Hdot` can be positive with `rho + p > 0`, because of the `K/a^2` term. For Eq. (10) of Part A, `Hdot = (a^2 - a_i^2)/a^4 > 0` and `4 pi G (rho + p) = a_i^2/a^4 > 0` for all `t`.
4. **The Part A model.** `a_f - a_0 < a_f - a_i` is bounded while `∫ a dt >= a_i (t_f - t_0)` is unbounded, so `H_0^C -> 0`: no `Delta` exists, for null and for time-like geodesics. Numerically the null infimum is 3.3e-6 at `t_0 = -1e7` and still falling as `1/abs(t_0)`. By the contrapositive of 3.2 the same holds for every admissible congruence, because the model is complete.

### 3.7 Tests on concrete spacetimes

Comoving congruence unless stated. "Inf" is the infimum over `t_0` of `H_0^C` found by the scan in `work/partB_models.py` (null; time-like with `c = 1` in brackets). The hypothesis is met exactly when the infimum is positive. "Complete" means null and time-like geodesically complete.

| Model | K | Inf of `H_0^C` | Hypothesis met? | Conclusion (C past-incomplete) true? | Spacetime complete? | Remarks |
|---|---|---|---|---|---|---|
| A1: Part A, Eq. (10), `t_f = 5` | +1 | tends to 0 (3.3e-6 at `t_0 = -1e7`) [4.7e-7] | no | no (theorem silent) | yes; inextendible | general relativity, `rho + p > 0` |
| A1': Part A scalar model, expanding branch | +1 | tends to 0 (at most 1.1e-5 with 1e6 time units of static past) | no | no | yes | numerical solution continued analytically into the static past |
| neighbours of A1, `delta` = 1e-2 ... 1e-10 | +1 | 0.327, 0.219, 0.164, 0.131, 0.108 | yes | yes | no: curvature singularity | infimum falls like `1/ln(1/delta)` |
| neighbours of A1, `delta < 0` | +1 | negative (tends to `-1/sqrt2`) | no | no | yes (bounce) | contraction from infinite size |
| C1: de Sitter, flat slicing `a = e^t` | 0 | 1.000 [1.000] | yes | yes; past lengths 1 (null), 0.881 (time-like) | chart incomplete; extendible to global de Sitter | comoving observers have infinite past proper time |
| C2: de Sitter, closed slicing `a = cosh t` | +1 | -1.000 [-0.995] | no | no | yes; inextendible | bounce at `t = 0` |
| C3: de Sitter, open slicing `a = sinh t`, `t > 0` | -1 | 1.313 [1.313] | yes | yes | chart incomplete; extendible | curvature invariants constant at the boundary |
| C4: Milne `a = t`, `t > 0` (empty, expanding) | -1 | 1.000 = `1/t_f`; `H_0^C = 2/(t_f + t_0)` | yes | yes | chart incomplete; extendible to Minkowski space | flat spacetime: no physical boundary at all |
| C5: flat radiation `a = sqrt t` | 0 | 0.500 | yes | yes | no: curvature singularity | |
| C6: closed radiation `a = sqrt(t (2 - t))` | +1 | 0.667 | yes | yes | no: curvature singularity | |
| C7: flat bounce `a = sqrt(1 + t^2)` | 0 | -0.172 [-0.137] | no | no | yes (kinematically) | in general relativity with `K = 0` it needs `rho + p < 0` at the bounce |
| C8: Easson-Lesnefsky `a = (e^{2t} + 1)/2` | any | tends to 0 (7.4e-7 at `t_0 = -1e7`) | no | no | yes | the paper's own example |
| C9: `a = (-1/t)^3`, `t < 0` | 0 | 2.000 = `-2/t_f` [1.938] | yes | yes for null and non-comoving time-like | no; comoving observers complete | `H = 3/abs(t) -> 0`; curvature scalars tend to 0 but `R_{mu nu} k^mu k^nu = -6 t^4` diverges along null geodesics |
| C10: `a = e^t (2 + sin 5t)` | 0 | 1.493 [1.153] | yes | yes | no | infinitely many bounces do not help |
| Kasner (-1/3, 2/3, 2/3), null along an expanding axis | none | `2/(3 t_f)` | yes | yes | no: singular | anisotropic |
| Kasner, null along the contracting axis | none | negative everywhere | no | (incomplete anyway: length 1.5) | no | condition not necessary |
| Schwarzschild, Painlevé-Gullstrand chart, infalling congruence, outgoing radial null | none | `H(r_f) = 0.0481` for `r_f = 6M` | yes | yes: reaches `r = 2M` after affine length `r_f - 2M` | chart incomplete; extendible (Kruskal) | the boundary is a horizon of the congruence |
| Global de Sitter with the flat-slicing congruence | +1 slicing | 1 on the part where `u` exists | only on `lambda` in (-1, 0) | no: C is complete | yes | row 7 of 3.3 |
| Einstein static, static congruence | +1 | 0 | no | no | yes | `Delta = 0` |

Reading across the table: for each sign of `K` there are cases with the hypothesis met and cases without. Where it is met the geodesic is incomplete in every case, as the theorem requires. Whether the spacetime is singular, or merely a chart of a larger complete spacetime, is not decided by the theorem: among the cases with the hypothesis met, C5, C6, C9, C10, Kasner and the `delta > 0` neighbours are inextendible through the relevant boundary, while C1, C3, C4 and the Schwarzschild chart are extendible. For `K = +1` the Kretschmann scalar is at least `12/a^4`, so past-incompleteness reached with `a -> 0` always comes with a curvature singularity; for `K = 0` and `K = -1` it need not (`work/partB_counterexamples.out`, item (i)).

### 3.8 Four statements that must be kept apart

**S1. One path has a beginning.** A given null or non-comoving time-like geodesic C has finite affine length to the past, measured in the manifold on which C and the congruence are given. This is all that Theorem 3 proves. Premises: rows 1 to 8 of 3.3.

**S2. A spacetime region is past-incomplete.** In the weak sense (the region contains an incomplete geodesic) this is S1. In the strong sense (all, or nearly all, past-directed causal geodesics of the region are incomplete) it needs the hypothesis for each of them, for instance a congruence covering the region with `H >= Delta` everywhere. Members of the congruence are never covered and may be complete (C1, C9, C10). The original authors phrase their result at this level: geodesics "reach the boundary of the inflating region of spacetime in a finite proper time (finite affine length, in the null case)" (gr-qc/0110012v2, p.3).

**S3. No extension exists.** That the incomplete geodesic cannot be continued in any larger spacetime needs an inextendibility premise that Theorem 3 does not contain: for example unbounded curvature along C (C5, C6, the `delta > 0` neighbours), or a divergence in a parallelly propagated frame (C9), or `K = +1` with `a -> 0`. Without it S3 fails while S1 and S2 hold: C1, C3, C4, the Schwarzschild chart. In those cases the theorem locates the edge of the region in which the chosen congruence exists. The original paper leaves this open in so many words: "What can lie beyond this boundary?" (p.4).

**S4. All of physical reality had a beginning.** This needs, in addition to S3:

- P1: the whole of physical reality is described by one classical Lorentzian spacetime to which the theorem can be applied. Both papers disclaim this for high-energy regimes: 2405.04062v2 assumes "a sufficiently low-energy regime such that a metric description of spacetime is applicable" (l.37), and gr-qc/0110012v2 concludes that "some new physics is necessary in order to determine the correct conditions at the boundary" (p.4).
- P2: the averaged-expansion hypothesis actually holds along the past of the relevant geodesics, with a suitable congruence existing there. This is an assumption about the unobserved past. It fails in emergent pasts (A1), bouncing pasts (C2, C7, `delta < 0`) and contracting pasts. The original paper says so: "unless the averaged expansion condition can somehow be avoided for all past-directed geodesics" (p.4).
- P3: nothing lies beyond the boundary (the content of S3).
- P4: an interpretive identification of "some geodesics are incomplete" with "a beginning". It is a definition, not a result: arXiv:1204.4658v1 states it as such ("we use the term “beginning” as being synonimous to past incompleteness", footnote 2, p.5). It is observer-dependent in the examples: in C1 and C9 the comoving observers have infinite past proper time.
- P5: "all physical reality" is exhausted by the connected spacetime under study.

None of P1 to P5 is established by Theorem 3 or claimed in its statement. [J] The step from S1 to S4 is therefore an argument with five further premises, each of which can be and has been contested; the theorem itself is neutral between them.

### 3.9 A statement in the v2 Discussion that the Part A model contradicts

[S] v2, l.183 (PDF p.4): "In general relativity, $\dot{H}>0$ typically translates into a violation of the null energy condition (NEC). Thus our theorem leads to the conclusion that any model of the early universe that respects the NEC must, within general relativity, be either singular or geodesically incomplete. This is of course in agreement with standard singularity theorems \cite{Penrose:1964wq,Hawking:1970zqf}, although again our result is a priori more generally applicable."

[D] The second sentence is false as written. Eq. (10) of gr-qc/0211082v4 is a solution of general relativity with radiation and a cosmological constant; it has `rho + p > 0` everywhere, bounded curvature, and is null and time-like geodesically complete (2.2 D8, D9); it satisfies the paper's own Theorem 4 because `Hdot > 0` throughout, supplied by the `K/a^2` term (3.6 item 3; `work/partB_models.out`, last block). Closed de Sitter (C2) is a second counterexample with the null energy condition saturated. The sentence is correct for `K <= 0` (3.6 item 2).

[S] The same paper cites the Part A paper as an example of an emergent cosmology (l.149, "see e.g.\ \cite{Ellis:2002we}"; the citation was added in v2), and arXiv:2402.13031v3 restricts the corresponding conjecture to the flat case: "every smooth, nonconstant scale factor a(t) of a geodesically complete, flat FRW spacetime must violate the NEC during at least some period of time" (p.6).

[J] The word "typically" in the first sentence hedges the premise, but the conclusion is drawn for "any model". This does not affect Theorem 3 or Theorem 4, which are kinematic. It affects the paper's physical summary, and it matters for the present comparison because the Part A model is exactly the case it leaves out. It also connects with Mismatch 2 of Part A: the emergent model escapes through positive curvature while respecting the null energy condition.

### 3.10 Differences between v1 and v2 that bear on Theorem 3

From a word-level comparison of the two TeX files (`work/tex_diff_2405_v1_v2.out`, 21 differing runs of words; `work/source_checks.out`):

- The statement of Theorem 3 and its proof are identical in v1 and v2 except for the footnote crediting arXiv:2305.06719. The definitions block is identical except "defines" becoming "define". In the v1 PDF Theorem 3 is on p.2.
- v1 l.87 "a simple counter-example to the BGV theorem" became "a simple example that shows the flaw in the BGV theorem" (v2 l.82).
- v1 l.97 "which of course does not make sense" became "which of course yields an ill-defined expression for $H^{\mathcal{C}}_{\rm av}$" (v2 l.92).
- v1 l.138 "As an alternative proof of the amended BGV theorem" became "As a verification of the amended BGV theorem" (v2 l.134). [J] The downgrade is appropriate: that paragraph starts from the inequality already obtained in the proof.
- v1 l.187 "In general relativity, $\dot{H}>0$ translates into a violation of the null energy condition (NEC)" became "typically translates", and the sentence quoted in 3.9 ("Thus our theorem leads to the conclusion ...") is new in v2.
- The citation of the Part A paper is new in v2 (l.149), as are several other references and an acknowledgment.
- The arXiv comment for v2 reads "5 pages; v2: references added", which does not mention these changes of wording or the new conclusion.
- PDF against TeX for v2: 1552 of 1750 body words match in order; every unmatched run is found elsewhere in the PDF text except the accented name in "Lemaître", an artefact of the comparison (`work/pdf_vs_tex.out`). The rendering of Theorem 3 and its proof in the PDF text layer was read and agrees with the TeX.
- The journal version (Phys. Rev. D 110, L061304) was not reachable and was not compared.

---

## 4. Part C: the single most informative calculation

### 4.1 The competing readings

Both papers, and the auxiliary sources, agree on the mathematics of the exact Part A solution. [S] gr-qc/0211082v4 says its models "do not satisfy the geometrical assumptions of these theorems" (l.106-108). [S] arXiv:1204.4658v1 (p.2) says: "In the emergent universe model, the universe is closed and static in the asymptotic past ... Then Hav = 0 and the incompleteness theorem [3] does not apply." [D] This review confirms it: the infimum of the affine-averaged expansion rate is zero and the solution is complete (2.2 D9, 3.6 item 4). The one source statement that would put the model inside the theorem's reach, the v2 Discussion sentence, is wrong as written (3.9). The readings that remain in competition are therefore about the physical past, not about the theorem:

- **Reading E (emergent, no beginning implied).** The realised past is a member of the exactly tuned family: asymptotically static, with zero averaged expansion over the whole past, so that Theorem 3 never applies and every causal geodesic is past-complete. This is the reading of the Part A paper ("past-infinite inflation from an asymptotically initial Einstein static state", l.538-539), and the Part B paper lists the emergent case among the ways a spacetime can be past-complete (l.43).
- **Reading B (a beginning).** No realised history can sit on the tuned solution for an infinite time. The quasi-static phase has finite duration; before it the averaged expansion condition holds with a uniform bound, Theorem 3 applies, and with the premises of 3.8 this is read as a beginning. [S] arXiv:1204.4658v1 argues this way for a different emergent model: it "can collapse quantum mechanically, and therefore cannot have an eternal past" (abstract, p.1).

### 4.2 The calculation, and what each reading predicts

**Calculation.** For the Part A model with the exact tuning relaxed, compute the total past affine length of a non-comoving geodesic from a fixed late epoch, equivalently the infimum over `lambda_0` of `H_0^C` on the realised past, as a function of the departure from tuning. The departure is to be taken first as general homogeneous initial data, then with inhomogeneous linear modes, then with the scale factor treated quantum mechanically. The question is whether the infimum can be exactly zero for a physically admissible state, or is positive for all of them.

- **Reading E predicts** a consistent state in which the amplitude of the mode that grows toward the past is exactly zero at all times: classically `delta = 0`; in a quantum treatment a normalisable stationary state of the constraint concentrated at `a_i` with unbounded lifetime. Then the affine length is infinite and the infimum is 0.
- **Reading B predicts** a finite duration of the quasi-static phase, growing only logarithmically with the fineness of tuning, of order `(1/omega) ln(1/delta)` classically and bounded by a finite lifetime in the quantum treatment, preceded by a past boundary at finite affine distance with a positive infimum.

**What is already established here at the classical homogeneous level** [D] (`work/partC_discriminator.out`; radiation plus `Lambda`, `C = C_crit (1 + delta)`, geodesic from `a_f = 3 a_i`):

| `delta` | Past of the solution | Cosmic time before `a = 2 a_i` | Null affine length | Infimum of `H_0^C` | Theorem 3 |
|---|---|---|---|---|---|
| +1e-2 | big bang at finite time | 5.015 | 7.124 | 0.327 | applies; incomplete, singular |
| +1e-4 | big bang at finite time | 8.270 | 10.378 | 0.219 | applies |
| +1e-6 | big bang at finite time | 11.526 | 13.634 | 0.164 | applies |
| +1e-8 | big bang at finite time | 14.782 | 16.890 | 0.131 | applies |
| +1e-10 | big bang at finite time | 18.039 | 20.147 | 0.108 | applies |
| 0 | asymptotically static | infinite | infinite | 0 (not attained) | silent; complete |
| -1e-10 ... -1e-2 | contraction from infinite size, bounce | 9.41 ... 2.90 since the bounce | infinite | negative (tends to -0.707) | silent; complete |

Each factor 100 in `delta` adds `(1/sqrt2) ln 100 = 3.26` time units on the singular side, as the logarithmic law requires. So at this level the outcome is Reading E if and only if `delta = 0` exactly; any `delta > 0` gives Reading B with all the hypotheses of Theorem 3 satisfied; any `delta < 0` gives a third outcome, a bounce after contraction from infinite size, which is complete but which the Part A paper itself sets aside ("The initial state is hard to motivate (collapsing from infinite size without causal interaction)", l.132-134).

The same structure in one line [D]: the Friedmann constraint is `a^2 adot^2 + U(a) = C` with `U = a^2 - Lambda a^4/3`, and the tuned solution has `C` exactly equal to the maximum of `U` (`U_top = 3/(4 Lambda) = a_i^2/2`, `U'' = -4` there). The infinite static past is the infinite time a classical trajectory takes to reach the top of a potential barrier with exactly the barrier energy.

**What remains to be computed**, and would decide between the readings [J]: whether the quantised version of that constraint admits a stationary, normalisable state concentrated at the barrier top, and whether the inhomogeneous modes change the homogeneous picture. I did not do either calculation. The scalar-field version needs a two-variable treatment (scale factor and field), also not done here. The cited quantum analysis (arXiv:1204.4658v1) treats a different, classically stable emergent model, so its result does not transfer automatically.

**Why this calculation and not another** [J]: it is the only quantity on which the two readings predict different values while agreeing on all inputs; the theorem, the exact solution and the classical instability are common ground.

### 4.3 The corresponding observation, and why it is weaker

The observational counterpart is the sign of the spatial curvature today. Reading E in the form of the Part A model requires `K = +1`, hence `Omega_0 > 1`. [S] "Of course if $\Omega_0-1$ is shown to be negative, then all closed models and the standard models will be ruled out." (l.581-583). The magnitude is not predicted: "the value of $\ \Omega _{0}-1$ is set by choosing one parameter" (l.81-82), which agrees with the finding in 2.2 D6 that the number of e-folds is a free parameter of the solution family. The test is one-sided: a measured negative curvature would exclude the model; a measured positive curvature would be compatible with it and with past-singular closed models alike; a value indistinguishable from zero decides nothing, as the paper says itself (l.583-589). No curvature measurement distinguishes an infinitely long static past from a long finite one.

---

## 5. Not verified

- **Journal versions.** Neither Class. Quantum Grav. 21 (2004) 223 nor Phys. Rev. D 110 (2024) L061304 could be opened (section 6). I do not know whether Eq. (12) or the energy-condition sentence of Part A, or the Discussion sentence of Part B, differ in print.
- **Origin of the Eq. (12) error.** Typing slip or algebra slip cannot be told apart from the files.
- **References of the Part A paper not opened:** Harrison 1967 (the cited source of Eq. (10)), Madsen and Ellis 1988, the body of Ellis 2003 (only its arXiv abstract page was read), Barrow et al. 2003, Borde and Vilenkin 1994 and 1997, Guth astro-ph/0101507, Vilenkin gr-qc/0204061, Molina-París and Visser 1999, Aguirre and Gratton 2002. Consequently the paper's description of what "the theorems" assume (its items (a) and (b)) was compared only with gr-qc/0110012v2, and the attribution of Eq. (10) was not checked. The first page of reference [13] (1307 as printed, 1309 on the arXiv listing) was not confirmed against the journal.
- **References of the Part B paper not opened:** arXiv:2404.03016 (the cited source of its Theorem 2), arXiv:2207.00955 and arXiv:1803.07085 (all three downloaded, not read), the works cited for the generalized completeness criterion, Carballo-Rubio et al., Creminelli et al., and the singularity theorems of Penrose and of Hawking and Penrose. I make no statement about their content.
- **Theorem 2 of the Part B paper** (the integral criterion) was not proved here for general spatial manifolds. I derived the two integrals for FLRW metrics from the geodesic first integrals and used them in that setting only. The Lemma and Theorem 4 were read and used only where they bear on Theorem 3; the paper's Eq. (15) counterexample was not checked.
- **Auxiliary papers** were read only in the passages quoted. In particular I did not check the quantum calculation of arXiv:1204.4658v1.
- **Scalar-field numerics.** Only the potential of Eq. (20) with `V_f = 0`, five values of `alpha` (0.5, 1, 3, 6, 10) and a handful of initial conditions; homogeneous modes only; no reheating term, so "end of inflation" means `V = phidot^2` and nothing is said about the hot era. The threshold between expanding and collapsing members was located only to the accuracy of the linearised initial data. The statement that `kappa > omega` leads to collapse rests on the linear analysis and two runs.
- **Stability claims of the Part A paper** against inhomogeneous perturbations (l.468-473) and its statements about consistency with observations (l.369-371, l.541-543) were not examined.
- **Quantum and inhomogeneous parts of the Part C calculation** were not done.
- **Completeness of the scalar-field emergent solutions** was established numerically for the runs made plus the analytic static asymptote, not by a general proof.
- **PDF against TeX** was compared at the level of words, equation numbering and the rendering of Eq. (12) and of Theorem 3, not glyph by glyph. Figure 1 was compared with the functional form only; its axis scaling was not verified.
- **Time-like tests** in 3.7 used comoving momentum `c = 1`; the analytic arguments in 3.6 cover all `c`.

---

## 6. Tools and access

**Tools.** `curl` 8.5.0 through the preconfigured proxy (TLS verification on); `pdftotext` 24.02.0; Python 3.13.18 run with `-I`, with numpy 2.5.3, scipy 1.18.1, sympy 1.14.0 (mpmath 1.3.0 was available and not needed). No plotting library was available, so there are no figures. All work was done in one context, without delegation. No earlier analysis of this topic was opened, and nothing in the excluded project folder or in other scratch folders was read or listed.

**Reached.** `arxiv.org`: listing pages, PDFs and TeX sources for gr-qc/0211082 (v1 to v4) and 2405.04062 (v1, v2; a request for v3 returned HTTP 404), PDFs of gr-qc/0110012, 2402.13031 (v1 and current), 2305.06719, gr-qc/0307112, 1204.4658, 2404.03016, 2207.00955, 1803.07085, and the listing pages of astro-ph/0302209 and gr-qc/0304039.

**Not reached.**

- Journal version of Part A: `https://doi.org/10.1088/0264-9381/21/1/015` was requested with `curl -sL`; the resolver answered, but the publisher host it points to (`iopscience.iop.org`) was refused by the proxy (HTTP 403 on connect). Unavailable.
- Journal version of Part B: `https://doi.org/10.1103/PhysRevD.110.L061304` likewise; the publisher hosts (`link.aps.org`, `journals.aps.org`) were refused by the proxy. Unavailable.
- `ui.adsabs.harvard.edu`: the abstract page for the Part A journal article returned only a script shell without record content (saved as `src/meta/ads_2004CQGra.html`). No usable data.
- `api.crossref.org` and `inspirehep.net` were tried for bibliographic metadata and refused by the proxy.
- No attempt was made to get round any of these, and no change of settings was requested.

**Handling of downloads.** Downloads are in `src/` (each archive unpacked in its own directory), scripts in `work/`; scripts never run from inside a download directory. Fetched files were treated as data only. No instructions addressed to a reader or to an automated system were noticed in the files that were read.

**Reproduction.** `bash work/run_all.sh` reruns every check; in the last run every step exited with status 0. The only messages on the error streams are numerical-library warnings: overflow warnings in `partA_numeric.err` (from the constraint-residual line in runs deliberately stopped at `ln a = 600`) and one quadrature round-off warning in `partB_models.err` (the integral through the near-double root for the smallest `delta`).

---

## 7. Files

Report: `report.md` (this file).

Scripts and their outputs, all in `work/` beside this report:

| Script | Output | Purpose |
|---|---|---|
| `partA_symbolic.py` | `partA_symbolic.out` | Einstein tensor, Eqs. (1), (3) to (14), (17), (18), (23), exact form of Eq. (12), energy conditions, curvature invariants |
| `partA_numeric.py` | `partA_numeric.out`, `.err` | integration of the field equations: Eq. (10), e-folds, curvature parameter, scalar-field family, neighbours of Eq. (10) |
| `partA_fig1_check.py` | `partA_fig1_check.out` | Fig. 1 against Eq. (20) |
| `partB_identity.py` | `partB_identity.out` | the identity behind Theorem 3 in six geometries |
| `partB_models.py` | `partB_models.out`, `.err` | hypothesis and conclusion of Theorem 3 on the model spacetimes of 3.7 |
| `partB_counterexamples.py` | `partB_counterexamples.out` | one counterexample per dropped or weakened assumption |
| `partC_discriminator.py` | `partC_discriminator.out` | persistence of the static phase against detuning; barrier-top structure |
| `source_checks.sh` | `source_checks.out` | checksums, version stamps, Eq. (12) across versions, equation diffs, Theorem 3 in v1 and v2 |
| `tex_diff.py` | `tex_diff_2405_v1_v2.out`, `tex_diff_grqc_v3_v4.out`, `tex_diff_grqc_v2_v3.out` | word-level differences between versions |
| `pdf_vs_tex.py` | `pdf_vs_tex.out` | PDF text layer against TeX body |
| `page_locator.py` | `page_locator.out` | PDF page of each quoted passage |
| `run_all.sh` | (runs all of the above) | |

Downloads: `src/` (`grqc0211082/`, `a2405/`, `aux/`, `meta/`).
