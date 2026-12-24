"""The strange quark mass and the highest neutron star mass in a model whose kaon-condensed phase is stable.

The model is the one of Glendenning and Schaffner-Bielich (1999): nucleons and kaons
both interact through the exchange of a scalar meson and two vector mesons, in the
mean-field approximation. In this model the transition to matter with a kaon
condensate can be built with Gibbs conditions: two phases of different charge sit
side by side at the same pressure, the same baryon chemical potential and the same
charge chemical potential, and only the mixture is neutral. Coulomb and surface
energies are left out, as in the paper.

The script first rebuilds the paper's model and tests itself against the paper: the
density at which the kaon-condensed phase appears for seven depths of the kaon
potential, and the highest star mass for one of them. Then it changes the strange
quark mass and looks at the highest mass again.

The paper does not say how the strange quark mass enters its constants, so that
part is this project's. Three rules are run side by side. In all three the kaon
mass squared goes in proportion to the strange quark mass. They differ in the
kaon's coupling to the scalar meson: unchanged ("mass"), in proportion to the kaon
mass ("sigma", which makes the kaon's whole effective mass squared go in proportion
to the strange quark mass at a fixed scalar field, as in the chiral model of the
two earlier scripts) or in proportion to the strange quark mass ("strong").

The transition is also built the other way, with each piece of matter neutral by
itself, to see whether the answer depends on the construction. Two tests of the
arithmetic and two tests that the mixed phase is the state of highest pressure run
on every main case.

A published study of a chiral model (Kubis 2004) finds that no such mixed phase can
be built there and that it can be built in this model. That is why this model was
taken for the third calculation.

Standard library only. No input, no clock, no randomness. Prints one JSON object.
"""
import bisect
import json
import math

# ---- r-glendenning-kaon-model-inputs: properties of nuclear matter that fix the nucleon part, and the
# rule for the kaon's vector couplings
HBARC = 197.327
SATURATION = 0.153                  # per cubic fm
BINDING = -16.3                     # MeV per nucleon
SYMMETRY = 32.5                     # MeV
PAPER_SET = (240.0, 0.78)           # compression modulus in MeV, effective nucleon mass over nucleon mass
WK = 1.0 / 3.0                      # kaon coupling to the omega meson over the nucleon's
RK = 1.0                            # kaon coupling to the rho meson over the nucleon's
# ---- r-glendenning-kaon-benchmarks: the paper's table of the density (in units of the saturation density)
# at which the kaon-condensed phase appears, by depth of the kaon potential at saturation in MeV, and the
# highest star mass it gives. For a depth of 120 MeV also the energy densities of the two phases where the
# mixed phase starts, in MeV per cubic fm
PAPER_CRITICAL = {80: 4.5, 90: 4.2, 100: 3.8, 110: 3.4, 120: 2.9, 130: 2.4, 140: 1.8, 150: 1.2}
PAPER_MASS_120 = 1.555
PAPER_ONSET_ENERGY_120 = (460.0, 1140.0)
# ---- r-alexandrou-strange-sigma-term: the part of the nucleon mass that comes from the strange quark, MeV
SIGMA_S = 45.6

# ---- not given in the paper: standard values
M_KAON, M_NUCLEON, M_MUON = 494.0, 939.0, 105.66
MEVFM3_TO_KM2 = 1.3234e-6           # G/c^4 times 1 MeV per cubic fm, in km^-2
MSUN_KM = 1.4766

# ---- this script's choices
STIFF_SET = (300.0, 0.70)           # a stiffer nucleon part, not from the paper, so that stars of two solar masses exist
SETS = {"paper": PAPER_SET, "stiff": STIFF_SET}
CASES = (("paper", 60), ("paper", 80), ("paper", 100), ("paper", 120), ("paper", 140),
         ("stiff", 60), ("stiff", 80), ("stiff", 100), ("stiff", 120), ("stiff", 140), ("stiff", 160))
RULES = ("mass", "sigma", "strong")
SCALES = {"0p9": 0.9, "1p1": 1.1}   # strange quark mass over its present value
SHIFT_CASES = (("paper", 120), ("stiff", 120), ("stiff", 140))   # also run with the nucleon mass moved
SHALLOW = (0, 20, 40)               # depths at which kaons are absent from the heaviest star or nearly so
SHALLOW_SCALES = (0.9, 0.7, 0.5)
CURVE = (0.5, 0.7, 0.9, 1.0, 1.1, 1.3, 1.5, 2.0)
CURVE_CASES = (("paper", 120), ("stiff", 120))
CURVE_RULES = ("mass", "sigma")
U_GRID = [0.1 * (14.0 / 0.1) ** (i / 239) for i in range(240)]   # densities of neutral matter without kaons
MIXED_STEP = 4.0                    # MeV in the charge chemical potential along the mixed phase
PRESSURE_END = 1500.0               # MeV per cubic fm: the table of the equation of state ends above this
MARCH_STEP, MARCH_MAX = 0.05, 30.0  # kaon density steps and limit, in saturation densities, when a second phase is sought
ONSET_STEP, ONSET_REACH = 10.0, 200.0   # MeV: where else the second phase is sought if it is lost

PI2 = math.pi ** 2
H3 = HBARC ** 3
RHO0 = SATURATION * H3              # MeV^3


def fermi(k, m):
    """Energy density, pressure, scalar density and number density of spin-1/2 particles filled to momentum k."""
    if k <= 0.0:
        return 0.0, 0.0, 0.0, 0.0
    e = math.sqrt(k * k + m * m)
    if abs(m) < 1e-9:
        return k ** 4 / (4 * PI2), k ** 4 / (12 * PI2), 0.0, k ** 3 / (3 * PI2)
    lg = math.log((k + e) / abs(m))
    return ((k * e * (2 * k * k + m * m) - m ** 4 * lg) / (8 * PI2),
            (k * e * (2 * k * k - 3 * m * m) + 3 * m ** 4 * lg) / (24 * PI2),
            m * (k * e - m * m * lg) / (2 * PI2), k ** 3 / (3 * PI2))


def leptons(mu):
    """Number density of negative charge carried by electrons and muons, and their pressure."""
    n, p = mu ** 3 / (3 * PI2), mu ** 4 / (12 * PI2)
    if abs(mu) > M_MUON:
        f = fermi(math.sqrt(mu * mu - M_MUON ** 2), M_MUON)
        n, p = n + math.copysign(f[3], mu), p + f[1]
    return n, p


def linear(a, b):
    n = len(b)
    a = [row[:] + [b[i]] for i, row in enumerate(a)]
    for i in range(n):
        piv = max(range(i, n), key=lambda r: abs(a[r][i]))
        if abs(a[piv][i]) < 1e-300:
            return None
        a[i], a[piv] = a[piv], a[i]
        for r in range(i + 1, n):
            f = a[r][i] / a[i][i]
            for c in range(i, n + 1):
                a[r][c] -= f * a[i][c]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (a[i][n] - sum(a[i][c] * x[c] for c in range(i + 1, n))) / a[i][i]
    return x


def newton(fun, x0, scale, tol=1e-10, itmax=40):
    """Solve fun(x) = 0 from x0. Steps are held to half of `scale` in each unknown. None if it does not settle."""
    x = list(x0)
    n = len(x)
    for _ in range(itmax):
        f = fun(x)
        if max(abs(v) for v in f) < tol:
            return x
        jac = [[0.0] * n for _ in f]
        for j in range(n):
            h = 1e-6 * scale[j]
            xp = x[:]
            xp[j] += h
            fp = fun(xp)
            for i in range(n):
                jac[i][j] = (fp[i] - f[i]) / h
        dx = linear(jac, [-v for v in f])
        if dx is None:
            return None
        lam = 1.0
        for j in range(n):
            if abs(dx[j]) > 0.5 * scale[j]:
                lam = min(lam, 0.5 * scale[j] / abs(dx[j]))
        x = [x[j] + lam * dx[j] for j in range(n)]
    return None


class Nuclear:
    """The nucleon part. Five constants are fitted to five properties of nuclear matter. The unknowns of a
    state are x (the scalar potential, coupling times field), v (omega) and rr (rho), all in MeV."""

    def __init__(self, compression, mstar, mn=M_NUCLEON):
        kf = (1.5 * PI2 * RHO0) ** (1 / 3)
        ms = mstar * M_NUCLEON
        ef = math.sqrt(kf * kf + ms * ms)
        self.gom = (M_NUCLEON + BINDING - ef) / RHO0                 # (coupling / mass)^2 of the omega
        self.grho = 2 * (SYMMETRY - kf * kf / (6 * ef)) / RHO0       # the same for the rho
        x = M_NUCLEON - ms
        f = fermi(kf, ms)
        eps, rs = 2 * f[0], 2 * f[2]
        dms = (compression / 9 - self.gom * RHO0 - kf * kf / (3 * ef)) * ef / (ms * RHO0)
        drs = 3 * (rs / ms - RHO0 / ef)
        rows = [[x, x * x, x ** 3], [0.5 * x * x, x ** 3 / 3, x ** 4 / 4], [1.0, 2 * x, 3 * x * x]]
        rhs = [rs, RHO0 * (M_NUCLEON + BINDING) - 0.5 * self.gom * RHO0 ** 2 - eps, -(ms / ef) / dms - drs]
        self.a, self.bm, self.c = linear(rows, rhs)                  # scalar meson: mass term and self-couplings
        self.x0, self.v0 = x, self.gom * RHO0                        # the potentials at saturation
        self.mn = mn                                                 # the nucleon mass used in matter
        self.curve = None

    def nucleons(self, mun, mue, x, v, rr):
        ms = self.mn - x
        en, ep = mun - v + rr, mun - mue - v - rr
        kn2, kp2 = en * en - ms * ms, ep * ep - ms * ms
        fn = fermi(math.sqrt(kn2) if (kn2 > 0 and en > 0) else 0.0, ms)
        fp = fermi(math.sqrt(kp2) if (kp2 > 0 and ep > 0) else 0.0, ms)
        return fn, fp

    def residual(self, mun, mue, x, v, rr, rk, r):
        """The three field equations, scaled. rk is the kaon density and r the kaon's scalar coupling over the nucleon's."""
        fn, fp = self.nucleons(mun, mue, x, v, rr)
        return [(self.a * x + self.bm * x * x + self.c * x ** 3 - fn[2] - fp[2] - r * rk) / RHO0,
                (v - self.gom * (fn[3] + fp[3] - WK * rk)) / 100.0,
                (rr - self.grho * (fp[3] - fn[3] - RK * rk)) / 100.0]

    def pack(self, mun, mue, x, v, rr, rk):
        fn, fp = self.nucleons(mun, mue, x, v, rr)
        nl, pl = leptons(mue)
        scalar = 0.5 * self.a * x * x + self.bm * x ** 3 / 3 + self.c * x ** 4 / 4
        vector = 0.5 * v * v / self.gom + 0.5 * rr * rr / self.grho
        p = vector - scalar + fn[1] + fp[1] + pl
        q, nb = fp[3] - rk - nl, fn[3] + fp[3]
        return {"mun": mun, "mue": mue, "x": x, "v": v, "rr": rr, "rk": rk, "p": p, "q": q, "nb": nb,
                "e": mun * nb - mue * q - p,                       # the thermodynamic identity
                "e_parts": scalar + vector + fn[0] + fp[0] + (mue * nl - pl),   # the model's own sum, without kaons
                "mstar": (self.mn - x) / self.mn}

    def normal(self, mun, mue, guess):
        """Matter without kaons at these chemical potentials."""
        sol = newton(lambda z: self.residual(mun, mue, z[0], z[1], z[2], 0.0, 0.0), guess, [100.0, 100.0, 30.0])
        return None if sol is None else self.pack(mun, mue, sol[0], sol[1], sol[2], 0.0)

    def from_densities(self, rn, rp):
        """Matter without kaons from its neutron and proton densities. Slow, used to start and in the self-test."""
        kn, kp = (3 * PI2 * rn) ** (1 / 3), (3 * PI2 * rp) ** (1 / 3)
        lo, hi = 0.0, self.mn - 1.0
        for _ in range(60):
            x = 0.5 * (lo + hi)
            m = self.mn - x
            if self.a * x + self.bm * x * x + self.c * x ** 3 - fermi(kn, m)[2] - fermi(kp, m)[2] < 0:
                lo = x
            else:
                hi = x
        m = self.mn - x
        v, rr = self.gom * (rn + rp), self.grho * (rp - rn)
        mun = math.sqrt(kn * kn + m * m) + v - rr
        return self.pack(mun, mun - math.sqrt(kp * kp + m * m) - v - rr, x, v, rr, 0.0)

    def neutral(self, u, guess):
        """Neutral matter without kaons at density u (in saturation densities). Unknowns: both chemical potentials and the fields."""
        def fun(z):
            s = self.pack(z[0], z[1], z[2], z[3], z[4], 0.0)
            return self.residual(z[0], z[1], z[2], z[3], z[4], 0.0, 0.0) + [s["q"] / RHO0, s["nb"] / RHO0 - u]
        sol = newton(fun, guess, [100.0, 50.0, 100.0, 100.0, 30.0])
        return None if sol is None else self.pack(sol[0], sol[1], sol[2], sol[3], sol[4], 0.0)

    def neutral_at(self, mun, guess):
        """Neutral matter without kaons at this baryon chemical potential, from a nearby state."""
        def fun(z):
            return self.residual(mun, z[0], z[1], z[2], z[3], 0.0, 0.0) + [self.pack(mun, z[0], z[1], z[2], z[3], 0.0)["q"] / RHO0]
        sol = newton(fun, [guess["mue"], guess["x"], guess["v"], guess["rr"]], [50.0, 100.0, 100.0, 30.0])
        return None if sol is None else self.pack(mun, sol[0], sol[1], sol[2], sol[3], 0.0)

    def neutral_curve(self):
        if self.curve is None:
            u = U_GRID[0]
            lo, hi = 1e-7, 0.5
            for _ in range(50):
                y = 0.5 * (lo + hi)
                s = self.from_densities((1 - y) * u * RHO0, y * u * RHO0)
                if s["q"] < 0:
                    lo = y
                else:
                    hi = y
            self.curve = []
            for u in U_GRID:
                s = self.neutral(u, [s["mun"], s["mue"], s["x"], s["v"], s["rr"]])
                self.curve.append(s)
        return self.curve


class Kaons:
    """Kaons in the nucleon part `nuc`. `depth` is minus the kaon potential at saturation in MeV, which fixes
    the scalar coupling at the present strange quark mass. `scale` is the strange quark mass over its present value."""

    def __init__(self, nuc, depth, scale=1.0, rule="mass"):
        self.nuc = nuc
        self.mk = M_KAON * math.sqrt(scale)
        r0 = (depth - WK * nuc.v0) / nuc.x0
        self.r = r0 * {"mass": 1.0, "sigma": math.sqrt(scale), "strong": scale}[rule]

    def energy(self, s):
        """Energy of a kaon of negative charge at rest in the state s."""
        return self.mk - self.r * s["x"] - WK * s["v"] - RK * s["rr"]

    def rho_field(self, mue, x, v):
        """The rho potential at which the kaon energy equals the charge chemical potential."""
        return (self.mk - self.r * x - WK * v - mue) / RK

    def state(self, mun, mue, x, v, rk):
        s = self.nuc.pack(mun, mue, x, v, self.rho_field(mue, x, v), rk)
        s["e_parts"] += (self.mk - self.r * x) * rk
        return s

    def branch_point(self, mue, rk, guess):
        """Matter with kaon density rk at this charge chemical potential. Unknowns: the two fields and the baryon chemical potential."""
        nuc = self.nuc
        sol = newton(lambda z: nuc.residual(z[2], mue, z[0], z[1], self.rho_field(mue, z[0], z[1]), rk, self.r),
                     guess, [100.0, 100.0, 100.0])
        return None if sol is None else self.state(sol[2], mue, sol[0], sol[1], rk)

    def threshold(self):
        """The neutral state without kaons in which a kaon first costs no more than the charge chemical potential."""
        curve = self.nuc.neutral_curve()
        for i in range(1, len(curve)):
            if curve[i] is not None and curve[i - 1] is not None and self.energy(curve[i]) <= curve[i]["mue"]:
                lo, hi, s = U_GRID[i - 1], U_GRID[i], curve[i - 1]
                g = [s["mun"], s["mue"], s["x"], s["v"], s["rr"]]
                for _ in range(34):
                    mid = 0.5 * (lo + hi)
                    t = self.nuc.neutral(mid, g)
                    if self.energy(t) > t["mue"]:
                        lo = mid
                    else:
                        hi = mid
                return self.nuc.neutral(hi, g)
        return None

    def coexist_march(self, mue, start):
        """Follow matter with kaons at this charge chemical potential from zero kaon density upward until its pressure
        equals that of matter without kaons at the same chemical potentials. `start` is a state without kaons in
        which the kaon energy equals mue. Returns a word and the pair (without, with). The word is "second" if the
        pressure of the matter with kaons is the higher one from the first step, so that there is no step in
        density, and "lost" if the matter with kaons could not be followed to equal pressure."""
        nuc = self.nuc
        guess, nguess = [start["x"], start["v"], start["mun"]], [start["x"], start["v"], start["rr"]]
        prev = None
        for i in range(1, int(MARCH_MAX / MARCH_STEP) + 1):
            rk = MARCH_STEP * RHO0 * i
            pt = self.branch_point(mue, rk, guess)
            if pt is None or pt["mstar"] <= 0:
                return "lost", None
            guess = [pt["x"], pt["v"], pt["mun"]]
            nn = nuc.normal(pt["mun"], mue, nguess)
            if nn is None or nn["nb"] <= 0:
                return "lost", None
            nguess = [nn["x"], nn["v"], nn["rr"]]
            d = pt["p"] - nn["p"]
            if prev is None and d >= 0:
                return "second", None
            if prev is not None and prev[0] < 0 <= d:
                lo, hi = prev[1], rk
                for _ in range(40):
                    mid = 0.5 * (lo + hi)
                    a = self.branch_point(mue, mid, guess)
                    b = nuc.normal(a["mun"], mue, nguess)
                    if a["p"] - b["p"] < 0:
                        lo = mid
                    else:
                        hi = mid
                return "first", (b, a)
            prev = (d, rk)
        return "lost", None

    def onset(self, mue, guess):
        """Matter without kaons, not neutral, in which the kaon energy equals this charge chemical potential."""
        nuc = self.nuc

        def fun(z):
            return (nuc.residual(z[0], mue, z[1], z[2], z[3], 0.0, 0.0)
                    + [(self.mk - self.r * z[1] - WK * z[2] - RK * z[3] - mue) / 100.0])
        sol = newton(fun, [guess["mun"], guess["x"], guess["v"], guess["rr"]], [100.0, 100.0, 100.0, 30.0])
        return None if sol is None else nuc.pack(sol[0], mue, sol[1], sol[2], sol[3], 0.0)

    def coexist(self, mue, pair):
        """The same pair at a nearby charge chemical potential, from the pair found before. Seven unknowns."""
        nuc = self.nuc
        a, b = pair
        z0 = [a["mun"], a["x"], a["v"], a["rr"], b["x"], b["v"], b["rk"]]

        def both(z):
            return nuc.pack(z[0], mue, z[1], z[2], z[3], 0.0), self.state(z[0], mue, z[4], z[5], z[6])

        def fun(z):
            s, t = both(z)
            return (nuc.residual(z[0], mue, z[1], z[2], z[3], 0.0, 0.0)
                    + nuc.residual(z[0], mue, z[4], z[5], self.rho_field(mue, z[4], z[5]), z[6], self.r)
                    + [(s["p"] - t["p"]) / (10.0 * H3)])
        sol = newton(fun, z0, [100.0, 100.0, 100.0, 30.0, 100.0, 100.0, RHO0], tol=1e-9)
        if sol is None or sol[6] < 1e-4 * RHO0:
            return None
        return both(sol)

    def maxwell_march(self, thr):
        """For the Maxwell construction: follow neutral matter with kaons from the threshold state upward in kaon
        density until its pressure equals that of neutral matter without kaons at the same baryon chemical
        potential. Returns a word and the pair, as coexist_march does."""
        nuc = self.nuc

        def at(rk, guess):
            def fun(z):
                return (nuc.residual(z[0], z[1], z[2], z[3], self.rho_field(z[1], z[2], z[3]), rk, self.r)
                        + [self.state(z[0], z[1], z[2], z[3], rk)["q"] / RHO0])
            sol = newton(fun, guess, [100.0, 50.0, 100.0, 100.0])
            return None if sol is None else self.state(sol[0], sol[1], sol[2], sol[3], rk)
        guess, nn, prev = [thr["mun"], thr["mue"], thr["x"], thr["v"]], thr, None
        for i in range(1, int(MARCH_MAX / MARCH_STEP) + 1):
            rk = MARCH_STEP * RHO0 * i
            k = at(rk, guess)
            if k is None or k["mstar"] <= 0:
                return "lost", None
            guess = [k["mun"], k["mue"], k["x"], k["v"]]
            nn = nuc.neutral_at(k["mun"], nn)
            if nn is None or nn["nb"] <= 0.05 * RHO0:
                return "lost", None
            d = k["p"] - nn["p"]
            if prev is None and d >= 0:
                return "second", None
            if prev is not None and prev[0] < 0 <= d:
                lo, hi = prev[1], rk
                for _ in range(40):
                    mid = 0.5 * (lo + hi)
                    a = at(mid, guess)
                    b = nuc.neutral_at(a["mun"], nn)
                    if a["p"] - b["p"] < 0:
                        lo = mid
                    else:
                        hi = mid
                return "first", (b, a)
            prev = (d, rk)
        return "lost", None

    def neutral_kaon(self, mun, guess):
        """Neutral matter with kaons, one phase, at this baryon chemical potential. Unknowns: charge chemical potential, two fields, kaon density."""
        nuc = self.nuc

        def fun(z):
            return (nuc.residual(mun, z[0], z[1], z[2], self.rho_field(z[0], z[1], z[2]), z[3], self.r)
                    + [self.state(mun, z[0], z[1], z[2], z[3])["q"] / RHO0])
        sol = newton(fun, guess, [50.0, 100.0, 100.0, RHO0], tol=1e-9)
        return None if sol is None else self.state(mun, sol[0], sol[1], sol[2], sol[3])

    def table(self, maxwell=False):
        """The equation of state of neutral matter: a list of points from low to high pressure, and notes. With
        `maxwell` a step in density at constant pressure replaces the mixed phase, each side neutral by itself."""
        nuc = self.nuc
        curve = nuc.neutral_curve()
        notes = {"order": "none", "broke": None}
        points = []

        def add(kind, s, e=None, nb=None, chi=None):
            if s["p"] > 0 and (not points or s["p"] > points[-1]["p"] * (1 + 1e-9)):
                points.append({"kind": kind, "p": s["p"], "mun": s["mun"], "mue": s["mue"], "e": s["e"] if e is None else e,
                               "nb": s["nb"] if nb is None else nb, "chi": chi, "e_parts": s["e_parts"] if e is None else None,
                               "mstar": s["mstar"]})

        def without_kaons(upto):
            for u, s in zip(U_GRID, curve):
                if u < upto:
                    add("normal", s)

        def one_phase(s):
            guess, mun, step = [s["mue"], s["x"], s["v"], max(s["rk"], 1e-3 * RHO0)], s["mun"], 3.0
            while points[-1]["p"] < PRESSURE_END * H3:
                t = self.neutral_kaon(mun + step, guess)
                if t is None or t["rk"] <= 0 or t["mstar"] <= 0:
                    if step > 0.2:
                        step /= 2
                        continue
                    notes["broke"] = "one phase with kaons, at pressure %.0f" % (points[-1]["p"] / H3)
                    return
                mun += step
                guess = [t["mue"], t["x"], t["v"], t["rk"]]
                add("kaon", t)
                step = min(step * 1.08, 12.0)

        thr = self.threshold()
        if thr is None:
            without_kaons(1e9)
            return points, notes
        notes["threshold"] = thr["nb"] / RHO0
        if maxwell:
            word, pair = self.maxwell_march(thr)
            if word == "first":
                notes["order"] = "first"
                a, b = pair
                notes["start"], notes["end"] = a["nb"] / RHO0, b["nb"] / RHO0
                without_kaons(a["nb"] / RHO0)
                add("normal", a)
                jump = dict(b)
                jump["p"] = max(b["p"], points[-1]["p"]) * (1 + 3e-9)     # the far side of the step, at the same pressure
                add("kaon", jump)
                one_phase(b)
                return points, notes
        else:
            word, pair = self.coexist_march(thr["mue"], thr)
        mue, s = thr["mue"], thr
        while not maxwell and word == "lost" and mue > thr["mue"] - ONSET_REACH:
            # the second phase could not be followed at this charge chemical potential: try lower ones
            mue -= ONSET_STEP
            s = self.onset(mue, s)
            if s is None:
                break
            word, pair = self.coexist_march(mue, s)
        if word == "second":
            notes["order"] = "second"
            notes["start"] = thr["nb"] / RHO0
            without_kaons(thr["nb"] / RHO0)
            add("normal", thr)
            one_phase(thr)
            return points, notes
        if word == "lost":
            notes["broke"] = "no second phase could be followed to equal pressure"
            return None, notes
        # first order: move along the pairs until the matter without kaons is neutral
        notes["order"] = "first"
        positive = pair[0]["q"] > 0
        step = -5.0 if not positive else 5.0
        while True:
            nxt = self.coexist(mue + step, pair)
            if nxt is None:
                if abs(step) > 0.05:
                    step /= 2
                    continue
                notes["broke"] = "search for the start of the mixed phase"
                return None, notes
            if (nxt[0]["q"] > 0) != positive:
                lo, hi = (mue + step, mue) if not positive else (mue, mue + step)   # charge positive at lo, not at hi
                at_lo, at_hi = (nxt, pair) if not positive else (pair, nxt)
                for _ in range(34):
                    mid = 0.5 * (lo + hi)
                    m = self.coexist(mid, at_hi) or self.coexist(mid, at_lo)
                    if m is None:
                        notes["broke"] = "search for the start of the mixed phase"
                        return None, notes
                    if m[0]["q"] > 0:
                        lo, at_lo = mid, m
                    else:
                        hi, at_hi = mid, m
                mue, pair = lo, at_lo
                break
            mue, pair = mue + step, nxt
        a, b = pair
        notes["start"], notes["start_mue"], notes["second_phase_at_start"] = a["nb"] / RHO0, mue, b["nb"] / RHO0
        notes["kaons_per_baryon_at_start"] = b["rk"] / b["nb"]
        notes["energy_at_start"] = (a["e"] / H3, b["e"] / H3)
        without_kaons(a["nb"] / RHO0)
        add("normal", a)
        step = MIXED_STEP
        while points[-1]["p"] < PRESSURE_END * H3:
            nxt = self.coexist(mue - step, pair)
            if nxt is None or nxt[1]["mstar"] <= 0:
                if step > 0.05:
                    step /= 2
                    continue
                notes["broke"] = "mixed phase, at pressure %.0f" % (points[-1]["p"] / H3)
                return points, notes
            chi = nxt[0]["q"] / (nxt[0]["q"] - nxt[1]["q"])
            if chi >= 1.0:
                lo, hi, keep = mue - step, mue, pair                # all of the matter is in the second phase at lo
                for _ in range(34):
                    mid = 0.5 * (lo + hi)
                    m = self.coexist(mid, keep) or self.coexist(mid, nxt)
                    if m is None:
                        notes["broke"] = "search for the end of the mixed phase"
                        return points, notes
                    if m[0]["q"] / (m[0]["q"] - m[1]["q"]) >= 1.0:
                        lo, nxt = mid, m
                    else:
                        hi, keep = mid, m
                notes["end"], notes["end_mue"], notes["end_state"] = nxt[1]["nb"] / RHO0, lo, nxt[1]
                add("kaon", nxt[1])
                one_phase(nxt[1])
                return points, notes
            mue, pair = mue - step, nxt
            a, b = pair
            add("mixed", a, e=(1 - chi) * a["e"] + chi * b["e"], nb=(1 - chi) * a["nb"] + chi * b["nb"], chi=chi)
            step = MIXED_STEP
        return points, notes


class Star:
    def __init__(self, es, ps):
        self.e, self.p = es, ps
        self.le = [math.log(e) for e in es]
        self.lp = [math.log(p) for p in ps]

    def density(self, p):
        if p <= self.p[0]:
            return self.e[0] * (p / self.p[0]) ** 0.75     # low densities: a power law with adiabatic index 4/3
        j = min(bisect.bisect_right(self.p, p), len(self.p) - 1)
        t = (math.log(p) - self.lp[j - 1]) / (self.lp[j] - self.lp[j - 1])
        return math.exp(self.le[j - 1] + t * (self.le[j] - self.le[j - 1]))

    def mass(self, pc):
        k = MEVFM3_TO_KM2

        def slope(r, p, m):
            e = self.density(p)
            return -(e + p) * (m + 4 * math.pi * r ** 3 * p * k) / (r * (r - 2 * m)), 4 * math.pi * r * r * e * k

        r, p = 1e-3, pc
        m = 4 * math.pi / 3 * r ** 3 * self.density(pc) * k
        stop = pc * 1e-7
        while p > stop:
            k1p, k1m = slope(r, p, m)
            h = min(0.05, 0.03 * p / abs(k1p))
            k2p, k2m = slope(r + h / 2, max(p + h / 2 * k1p, stop / 10), m + h / 2 * k1m)
            k3p, k3m = slope(r + h / 2, max(p + h / 2 * k2p, stop / 10), m + h / 2 * k2m)
            k4p, k4m = slope(r + h, max(p + h * k3p, stop / 10), m + h * k3m)
            p += h / 6 * (k1p + 2 * k2p + 2 * k3p + k4p)
            m += h / 6 * (k1m + 2 * k2m + 2 * k3m + k4m)
            r += h
        return m / MSUN_KM

    def maximum(self, ngrid=24):
        """The largest mass over all central pressures, the central pressure of that star, and whether that
        pressure lies within 2 percent of the end of the table, in which case the largest mass was not found."""
        lo, hi = 8.0, self.p[-1]
        grid = [lo * (hi / lo) ** (i / (ngrid - 1)) for i in range(ngrid)]
        vals = [self.mass(p) for p in grid]
        i = max(range(ngrid), key=lambda j: vals[j])
        best, where = vals[i], grid[i]
        lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, ngrid - 1)]
        for _ in range(11):
            a, b = lo + 0.382 * (hi - lo), lo + 0.618 * (hi - lo)
            ma, mb = self.mass(a), self.mass(b)
            if max(ma, mb) > best:
                best, where = (ma, a) if ma > mb else (mb, b)
            if ma > mb:
                hi = b
            else:
                lo = a
        return best, where, where > 0.98 * self.p[-1]


NUCLEAR = {}


def nuclear(name, mn=M_NUCLEON):
    key = (name, round(mn, 6))
    if key not in NUCLEAR:
        NUCLEAR[key] = Nuclear(SETS[name][0], SETS[name][1], mn)
    return NUCLEAR[key]


def solve(name, depth, scale=1.0, rule="mass", shift=False, maxwell=False):
    """Highest star mass for one nucleon part, one depth of the kaon potential, one strange quark mass and one rule.
    With `shift` the nucleon mass also moves, by the part of it that comes from the strange quark."""
    nuc = nuclear(name, M_NUCLEON + (SIGMA_S * (scale - 1.0) if shift else 0.0))
    model = Kaons(nuc, depth, scale, rule)
    if shift:                                # the coupling is fixed at the present masses, not refitted
        model.r = Kaons(nuclear(name), depth, scale, rule).r
    points, notes = model.table(maxwell)
    if points is None:
        return {"ok": False, "notes": notes}
    best, where, at_edge = Star([q["e"] / H3 for q in points], [q["p"] / H3 for q in points]).maximum()
    ok = not at_edge                         # a table may end early, where the model gives out: see notes["broke"]
    return {"ok": ok, "mass": best, "centre_p": where, "at_edge": at_edge, "points": points, "notes": notes, "model": model}


def self_tests(r):
    """Two tests of the arithmetic on one finished table. First: the pressure must change with the baryon chemical
    potential at a rate equal to the baryon density. Second: the energy density from the thermodynamic identity
    must equal the model's own sum of field, particle and kaon energies. Returns the largest relative deviations."""
    pts = [q for q in r["points"] if q["p"] / H3 > 1.0]
    duhem, energy = 0.0, 0.0
    for a, b in zip(pts, pts[1:]):
        if b["mun"] - a["mun"] > 0.5:
            rate = (b["p"] - a["p"]) / (b["mun"] - a["mun"])
            duhem = max(duhem, abs(rate / (0.5 * (a["nb"] + b["nb"])) - 1.0))
    for q in pts:
        if q["e_parts"] is not None:
            energy = max(energy, abs(q["e_parts"] / q["e"] - 1.0))
    return duhem, energy


def equilibrium_margins(r):
    """Along the mixed phase: its pressure minus that of neutral matter in one phase at the same baryon chemical
    potential, in MeV per cubic fm, for matter without kaons and for matter with kaons. The smallest value of
    each, or None where no such matter was found. Neither may be negative."""
    model, nuc = r["model"], r["model"].nuc
    mixed = [q for q in r["points"] if q["kind"] == "mixed"]
    without, with_kaons = None, None
    if not mixed:
        return without, with_kaons
    curve = nuc.neutral_curve()
    j = max(i for i, s in enumerate(curve) if s["mun"] < mixed[0]["mun"])
    s = curve[j]
    for q in mixed:
        def fun(z):
            return nuc.residual(q["mun"], z[0], z[1], z[2], z[3], 0.0, 0.0) + [nuc.pack(q["mun"], z[0], z[1], z[2], z[3], 0.0)["q"] / RHO0]
        sol = newton(fun, [s["mue"], s["x"], s["v"], s["rr"]], [50.0, 100.0, 100.0, 30.0])
        if sol is None:
            break
        s = nuc.pack(q["mun"], sol[0], sol[1], sol[2], sol[3], 0.0)
        d = (q["p"] - s["p"]) / H3
        without = d if without is None else min(without, d)
    last = [q for q in r["points"] if q["kind"] == "kaon"]
    if last and "end_state" in r["notes"]:
        e = r["notes"]["end_state"]
        guess = [e["mue"], e["x"], e["v"], e["rk"]]
        for q in reversed(mixed):
            k = model.neutral_kaon(q["mun"], guess)
            if k is None or k["rk"] <= 0 or k["mstar"] <= 0:
                break
            guess = [k["mue"], k["x"], k["v"], k["rk"]]
            d = (q["p"] - k["p"]) / H3
            with_kaons = d if with_kaons is None else min(with_kaons, d)
    return without, with_kaons


def tag(scale):
    return ("%.1f" % scale).replace(".", "p")


def main():
    out = {}
    done = {}

    def run(name, depth, scale=1.0, rule="mass", shift=False, maxwell=False):
        key = (name, depth, scale, "mass" if scale == 1.0 else rule, shift and scale != 1.0, maxwell)
        if key not in done:
            done[key] = solve(*key)
        return done[key]

    # ---- the nucleon part against its five inputs
    for name in SETS:
        nuc = nuclear(name)
        sat = nuc.from_densities(RHO0 / 2, RHO0 / 2)
        nl, pl = leptons(sat["mue"])

        def per_nucleon(u, d=0.0):
            s = nuc.from_densities(u * RHO0 * (1 + d) / 2, u * RHO0 * (1 - d) / 2)
            n, p = leptons(s["mue"])
            return (s["e_parts"] - (s["mue"] * n - p)) / (u * RHO0)
        h = 1e-3
        out["%s_set_binding" % name] = round(per_nucleon(1.0) - M_NUCLEON, 3)
        out["%s_set_pressure_at_saturation" % name] = round((sat["p"] - pl) / H3, 6)
        out["%s_set_compression" % name] = round(9 * (per_nucleon(1 + h) - 2 * per_nucleon(1.0) + per_nucleon(1 - h)) / h ** 2, 1)
        out["%s_set_symmetry_energy" % name] = round((per_nucleon(1.0, 0.02) - per_nucleon(1.0)) / 0.02 ** 2, 2)
        out["%s_set_effective_mass" % name] = round(sat["mstar"], 4)
        curve = nuc.neutral_curve()
        star = Star([s["e"] / H3 for s in curve if s["p"] > 0], [s["p"] / H3 for s in curve if s["p"] > 0])
        best, where, at_edge = star.maximum()
        out["%s_set_mmax_without_kaons" % name] = round(best, 3)
        centre = min(curve, key=lambda s: abs(s["p"] / H3 - where))
        out["%s_set_centre_density_without_kaons" % name] = round(centre["nb"] / RHO0, 2)
        out["%s_set_scalar_coupling_ratio_120" % name] = round(Kaons(nuc, 120).r, 3)

    # ---- the paper's table and its star mass
    worst, found = 0.0, 0
    for depth, published in sorted(PAPER_CRITICAL.items()):
        if (("paper", depth) in CASES):
            notes = run("paper", depth)["notes"]
        else:
            notes = Kaons(nuclear("paper"), depth).table()[1]
        out["paper_transition_order_%d" % depth] = notes["order"]
        if "start" in notes:
            found += 1
            out["paper_critical_density_%d" % depth] = round(notes["start"], 2)
            worst = max(worst, abs(notes["start"] - published))
            if notes["order"] == "first":
                out["paper_mixed_phase_width_%d" % depth] = round(notes.get("end", float("nan")) - notes["start"], 2)
        else:
            out["paper_critical_density_%d" % depth] = None
    out["paper_critical_densities_found"] = found
    out["paper_critical_density_largest_gap"] = round(worst, 2)
    onset = run("paper", 120)["notes"]["energy_at_start"]
    out["paper_onset_energy_without_kaons_120"] = round(onset[0])
    out["paper_onset_energy_second_phase_120"] = round(onset[1])
    out["paper_onset_energy_largest_relative_gap"] = round(max(abs(onset[i] / PAPER_ONSET_ENERGY_120[i] - 1) for i in (0, 1)), 3)
    out["paper_mmax_120"] = round(run("paper", 120)["mass"], 3)
    out["paper_mmax_120_minus_published"] = round(run("paper", 120)["mass"] - PAPER_MASS_120, 3)

    # ---- the strange quark mass changed by a tenth, three rules
    counts = {rule: {"falls_lighter": 0, "rises_lighter": 0, "rises_heavier": 0, "falls_heavier": 0, "cases": 0} for rule in RULES}
    sizes = {rule: [] for rule in RULES}
    bad, runs, duhem, energy, margins, margins_k, early = [], 0, 0.0, 0.0, [], [], []
    for name, depth in CASES:
        case = "%s_%d" % (name, depth)
        base = run(name, depth)
        runs += 1
        if not base["ok"]:
            bad.append(case)
            continue
        d, e = self_tests(base)
        duhem, energy = max(duhem, d), max(energy, e)
        m, mk = equilibrium_margins(base)
        if m is not None:
            margins.append(m)
        if mk is not None:
            margins_k.append(mk)
        if base["notes"]["broke"]:
            early.append(case)
            out["table_ends_early_%s" % case] = base["notes"]["broke"]
        pts = base["points"]
        centre = min(pts, key=lambda q: abs(q["p"] / H3 - base["centre_p"]))
        out["mmax_%s" % case] = round(base["mass"], 3)
        out["order_%s" % case] = base["notes"]["order"]
        out["start_density_%s" % case] = round(base["notes"]["start"], 2)
        if base["notes"]["order"] == "first":
            out["second_phase_density_at_start_%s" % case] = round(base["notes"]["second_phase_at_start"], 2)
            out["kaons_per_baryon_at_start_%s" % case] = round(base["notes"]["kaons_per_baryon_at_start"], 2)
        out["centre_pressure_%s" % case] = round(base["centre_p"])
        out["centre_density_%s" % case] = round(centre["nb"] / RHO0, 1)
        out["centre_kind_%s" % case] = centre["kind"]
        out["centre_effective_mass_%s" % case] = round(centre["mstar"], 2)
        if centre["chi"] is not None:
            out["centre_share_second_phase_%s" % case] = round(centre["chi"], 2)
        for rule in RULES:
            lo, hi = run(name, depth, 0.9, rule), run(name, depth, 1.1, rule)
            runs += 2
            if not (lo["ok"] and hi["ok"]):
                bad.append("%s_%s" % (case, rule))
                continue
            dl, dh = lo["mass"] - base["mass"], hi["mass"] - base["mass"]
            out["change_lighter_10pc_%s_%s" % (case, rule)] = round(dl, 4)
            out["change_heavier_10pc_%s_%s" % (case, rule)] = round(dh, 4)
            c = counts[rule]
            c["cases"] += 1
            c["falls_lighter"] += dl < 0
            c["rises_lighter"] += dl > 0
            c["rises_heavier"] += dh > 0
            c["falls_heavier"] += dh < 0
            sizes[rule].append(dl)
    for rule in RULES:
        for k, v in counts[rule].items():
            out["%s_rule_%s" % (rule, k)] = v
        out["%s_rule_change_lighter_smallest" % rule] = round(max(sizes[rule]), 4)
        out["%s_rule_change_lighter_largest" % rule] = round(min(sizes[rule]), 4)
    out["falls_when_lighter_cases_mass_and_sigma_rules"] = counts["mass"]["falls_lighter"] + counts["sigma"]["falls_lighter"]
    out["cases_mass_and_sigma_rules"] = counts["mass"]["cases"] + counts["sigma"]["cases"]

    # ---- the nucleon mass moved as well
    for name, depth in SHIFT_CASES:
        case = "%s_%d" % (name, depth)
        base = run(name, depth)
        for rule in ("mass", "sigma"):
            lo, hi = run(name, depth, 0.9, rule, True), run(name, depth, 1.1, rule, True)
            runs += 2
            if lo["ok"] and hi["ok"] and base["ok"]:
                out["change_lighter_10pc_%s_%s_with_nucleon_mass" % (case, rule)] = round(lo["mass"] - base["mass"], 4)
                out["change_heavier_10pc_%s_%s_with_nucleon_mass" % (case, rule)] = round(hi["mass"] - base["mass"], 4)
            else:
                bad.append("%s_%s_shift" % (case, rule))

    # ---- the other way to build the transition: each piece of matter neutral by itself, with a step in density
    # at constant pressure where there is one. Run for the cases that have a mixed phase under Gibbs conditions.
    mx = {"cases": 0, "falls_lighter": 0, "rises_lighter": 0, "rises_heavier": 0, "falls_heavier": 0}
    mx_sizes = []
    for name, depth in CASES:
        case = "%s_%d" % (name, depth)
        base, gibbs = run(name, depth, maxwell=True), run(name, depth)
        if gibbs["notes"]["order"] != "first":
            continue
        runs += 1
        if not base["ok"]:
            out["maxwell_not_usable_%s" % case] = base["notes"]["broke"] or "highest mass at the end of the table"
            continue
        out["maxwell_mmax_%s" % case] = round(base["mass"], 3)
        out["maxwell_order_%s" % case] = base["notes"]["order"]      # "second": no step, the kaons come in smoothly
        if base["notes"]["order"] == "first":
            out["maxwell_step_from_%s" % case] = round(base["notes"]["start"], 2)
            out["maxwell_step_to_%s" % case] = round(base["notes"]["end"], 2)
        out["maxwell_centre_pressure_%s" % case] = round(base["centre_p"])
        for rule in ("mass", "sigma"):
            lo, hi = run(name, depth, 0.9, rule, False, True), run(name, depth, 1.1, rule, False, True)
            runs += 2
            if not (lo["ok"] and hi["ok"]):
                out["maxwell_not_usable_%s_%s" % (case, rule)] = "a run with the strange quark mass changed"
                continue
            dl, dh = lo["mass"] - base["mass"], hi["mass"] - base["mass"]
            out["maxwell_change_lighter_10pc_%s_%s" % (case, rule)] = round(dl, 4)
            out["maxwell_change_heavier_10pc_%s_%s" % (case, rule)] = round(dh, 4)
            mx["cases"] += 1
            mx["falls_lighter"] += dl < 0
            mx["rises_lighter"] += dl > 0
            mx["rises_heavier"] += dh > 0
            mx["falls_heavier"] += dh < 0
            mx_sizes.append(dl)
    for k, v in mx.items():
        out["maxwell_%s" % k] = v
    if mx_sizes:
        out["maxwell_change_lighter_smallest"] = round(max(mx_sizes), 4)
        out["maxwell_change_lighter_largest"] = round(min(mx_sizes), 4)

    # ---- shallow potentials: are kaons in the heaviest star at all, and how much lighter must the strange quark
    # be before the highest mass moves
    for name in SETS:
        for depth in SHALLOW:
            case = "%s_%d" % (name, depth)
            base = run(name, depth)
            runs += 1
            out["shallow_threshold_%s" % case] = round(base["notes"]["threshold"], 2)
            out["shallow_mmax_%s" % case] = round(base["mass"], 4)
            for s in SHALLOW_SCALES:
                r = run(name, depth, s, "sigma")
                runs += 1
                out["shallow_change_%s_%s" % (case, tag(s))] = round(r["mass"] - base["mass"], 4)

    # ---- a wide range of strange quark masses
    for name, depth in CURVE_CASES:
        for rule in CURVE_RULES:
            case = "%s_%d_%s" % (name, depth, rule)
            kept = []
            for s in CURVE:
                r = run(name, depth, s, rule)
                runs += s not in (0.9, 1.0, 1.1)
                if r["ok"]:
                    kept.append((s, r["mass"]))
                    out["curve_mmax_%s_%s" % (case, tag(s))] = round(r["mass"], 3)
                    out["curve_order_%s_%s" % (case, tag(s))] = r["notes"]["order"]
                else:
                    out["curve_dropped_%s_%s" % (case, tag(s))] = r["notes"]["broke"] or "highest mass at the end of the table"
            ups = sum(1 for a, b in zip(kept, kept[1:]) if b[1] > a[1])
            out["curve_points_%s" % case] = len(kept)
            out["curve_always_rising_with_strange_mass_%s" % case] = ups == len(kept) - 1
            out["curve_range_%s" % case] = round(max(m for s, m in kept) - min(m for s, m in kept), 3)

    out["runs"] = runs
    out["runs_not_usable"] = len(bad)
    out["runs_not_usable_list"] = ",".join(bad)
    out["self_test_pressure_slope_max_dev"] = round(duhem, 4)
    out["self_test_energy_sum_max_dev"] = float("%.1e" % energy)
    out["mixed_phase_minus_matter_without_kaons_smallest"] = round(min(margins), 4) if margins else None
    out["mixed_phase_minus_one_phase_with_kaons_smallest"] = round(min(margins_k), 4) if margins_k else None
    out["mixed_phase_margin_cases"] = len(margins)
    out["mixed_phase_margin_cases_with_kaons"] = len(margins_k)
    out["tables_ending_early"] = len(early)
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
