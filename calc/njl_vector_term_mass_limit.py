"""The strange quark mass and the highest mass of a neutron star when quarks also repel through a vector term.

The sixth calculation of this ledger on the strange quark mass (c-njl-strange-quark-mass-limit)
joined quark matter of the model of Nambu and Jona-Lasinio, whose vacuum pressure is
computed and not put in, to matter of nucleons. That model has no repulsion between
quarks at high density, and only one of its four cases reached the measured mass of the
heaviest well-timed pulsar. Here the same model gets the vector term of equation 2.40 of
Buballa's review (2005), carried from two flavours to three, at three strengths.

The plan of this test was committed before any of it was run, with its controls, its
stopping rule and what each outcome would mean: log/20261224-e9c2cd.md, under Next,
item 4, first held by commit 6c01dba.

In mean field the term lowers every quark chemical potential by twice G_V times the
quark number density and adds G_V times that density squared to the pressure (the
review's equations 2.45 and 2.46). Electrons do not feel it. So matter with the term
follows from matter without it: at baryon density n the baryon chemical potential
rises by 18 G_V n and the pressure and the energy density by 9 G_V n squared.

Part one is the controls of the plan: the two-flavour numbers the review prints with
and without the vector term, the twelve masses of the sixth calculation with the term
at zero, and the review's statement that the quark masses at a given density do not
depend on the term, tested by solving the equations with the term in them.

Part two is the first observable: where nucleons give way to quarks, and whether that
lies inside the heaviest star of nucleons.

Part three is the second: the highest mass at 0.9, 1 and 1.1 times the fitted strange
quark mass, for two parameter sets, two sets of nucleon couplings and three strengths
of the vector term, with the nucleon mass held fixed. With it comes the fourth
observable, whether the heaviest star reaches the measured mass.

Part four is the third: the same with the nucleon mass moved with the strange quark
mass by four values of the nucleon's strange content.

Part five was added after the planned numbers were seen and is exploratory in the sense
of the plan. It has three runs: the strange content of the nucleon at which the
response changes sign, a strength of the vector term that the review lists for a third
parameter set, and the changes of part four set against the mass scale of stars. The
last matters for how part four is read. A change of the nucleon mass moves the limit
and every other mass that gravity and the nucleon mass set between them, to leading
order as its inverse square, so part four in plain solar masses does not say what
happens to the count of stars above the limit.

Part six is two numerical checks on the 36 planned masses.

Standard library only. No input, no clock, no randomness. Prints one JSON object.
"""
import bisect
import json
import math

# ---- r-buballa-njl-model-parameters: its Table 3.1. For each set the cutoff in MeV, the four-point
# coupling times the cutoff squared, the six-point coupling times the fifth power of the cutoff, the
# light quark mass and the strange quark mass of the Lagrangian in MeV.
SETS = {"rkh": (602.3, 1.835, 12.36, 5.5, 140.7),
        "hk": (631.4, 1.835, 9.29, 5.5, 135.7)}

# ---- r-buballa-njl-vector-term: parameter set 2 of the review's Table 2.2 for two flavours (cutoff in MeV,
# coupling times cutoff squared, quark mass in MeV), the numbers the review prints for it, each with the
# tolerance set in the plan, and the three strengths of the vector term in units of the scalar coupling.
# Masses and chemical potentials in MeV, the cube root of the condensate in MeV, the bag constant in MeV
# per cubic fm. The two transitions are for massless quarks.
TWO_FLAVOURS = (587.9, 2.44, 5.6)
PRINTED = {
    "two_flavour_mass": (400.0, 4.0),
    "two_flavour_condensate_root": (-240.8, 2.0),
    "two_flavour_bag_constant": (141.4, 5.0),
    "two_flavour_massless_transition_without_vector": (368.6, 3.0),
    "two_flavour_massless_transition_vector_equal_to_scalar": (444.3, 3.0),
}
# Printed on the same pages and not named in the plan: the vacuum mass of that set with massless quarks.
PRINTED_MASSLESS_VACUUM_MASS = 388.5
VECTOR = (0.25, 0.5, 1.0)           # 0.5 and 1 are the review's two-flavour cases; 0.25 is this project's
# The review's Table 3.1 lists a vector coupling of 1.1 times the scalar one for a third parameter set, LKW,
# fitted to the vector mesons. It does not print the form of that term. Noticed after the planned numbers
# were seen, so the run at this strength, with the two sets used here, is exploratory.
VECTOR_OF_THIRD_SET = 1.1

# ---- c-njl-strange-quark-mass-limit: its twelve highest masses in solar masses, for 0.9, 1 and 1.1 times
# the fitted strange quark mass. With the vector term at zero this script must give them again.
SIXTH = {"rkh_gm1": (2.0620, 2.0940, 2.1116), "hk_gm1": (1.8874, 1.9168, 1.9415),
         "rkh_gm3": (1.9062, 1.9336, 1.9538), "hk_gm3": (1.8718, 1.9049, 1.9266)}

# ---- r-knorren-hyperon-model-inputs: nucleon coupling constants of two published sets (coupling over
# meson mass for the scalar meson, the omega and the rho, in fm, and the two scalar self-couplings b and c),
# the nucleon mass in MeV and the saturation density per cubic fm
NUCLEON_SETS = {"gm1": (3.434, 2.674, 2.100, 0.002947, -0.001070),
                "gm3": (3.151, 2.195, 2.189, 0.008659, -0.002421)}
M_NUCLEON = 939.0
SATURATION = 0.153

# ---- r-romani-2025-mass-bound: the mass of PSR J1614-2230 in solar masses, as calc/pulsar_mass_limits.py carries it
MEASURED = 1.937

# ---- the nucleon's strange content, in MeV: how far the nucleon mass moves when the strange quark mass is
# changed by its whole size. In the order of the plan: r-shanahan-hyperon-sigma-terms (a share of the nucleon
# mass), the two averages of r-flag-2024-strange-sigma-term, and r-alexandrou-strange-sigma-term.
STRANGE_CONTENT = (("20p7", 0.022 * 939.0), ("41", 41.0), ("44p9", 44.9), ("45p6", 45.6))

# ---- not given in the papers: standard values
HBARC = 197.327                     # MeV fm
M_MUON = 105.66                     # MeV
MEVFM3_TO_KM2 = 1.32383e-6          # G/c^4 times 1 MeV per cubic fm, in km^-2
MSUN_KM = 1.4766
COLOURS = 3.0

# ---- this script's choices, the same as in the sixth calculation where both have them
FACTORS = (0.9, 1.0, 1.1)           # the plan's three strange quark masses
MU_STEP = 4.0                       # MeV: spacing of the quark matter table before the vector term is added
MU_START = 1400.0                   # MeV: where the table is begun before it is carried up and down
CUTOFF_MARGIN = 0.999               # the table stops where a Fermi momentum reaches this share of the cutoff
LIGHT_MASS_CEILING = 200.0          # MeV: above this the light quarks count as heavy and the table ends
DENSITIES = [0.02 * (12.0 / 0.02) ** (i / 219) for i in range(220)]   # nucleon phase, in saturation densities
FLAT = 5e-5                         # solar masses: a change smaller than this counts as none
STEP_FRACTION, STEP_LONGEST, STOP_FRACTION = 0.04, 0.06, 1e-6     # the star integration
GOLD = 0.6180339887498949
# Added after the planned numbers were seen, and so exploratory in the sense of the plan: a grid of values
# for the nucleon's strange content in MeV, to find where the response changes sign.
CONTENT_GRID = tuple(10.0 * i for i in range(9))

PI2 = math.pi ** 2
H3 = HBARC ** 3
N0 = SATURATION * H3                # MeV^3


# ------------------------------------------------------------------ small tools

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


def newton(fun, x0, scale, tol=1e-9, itmax=80):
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


def halve(fun, lo, hi, steps=60):
    """A zero of fun between lo and hi, where it has opposite signs."""
    flo = fun(lo)
    for _ in range(steps):
        mid = 0.5 * (lo + hi)
        fm = fun(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return 0.5 * (lo + hi)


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


# ------------------------------------------------------------------ quark matter

def energy_integral(p, m):
    """Integral of q^2 sqrt(q^2 + m^2) from 0 to p."""
    if p <= 0.0:
        return 0.0
    if abs(m) < 1e-9:
        return p ** 4 / 4
    e = math.sqrt(p * p + m * m)
    return (p * e * (2 * p * p + m * m) - m ** 4 * math.log((p + e) / abs(m))) / 8


def scalar_integral(p, m):
    """Integral of q^2 m / sqrt(q^2 + m^2) from 0 to p."""
    if p <= 0.0 or abs(m) < 1e-12:
        return 0.0
    e = math.sqrt(p * p + m * m)
    return m * (p * e - m * m * math.log((p + e) / abs(m))) / 2


class Quarks:
    """The three-flavour model in mean field with a sharp cutoff on the three-momentum (the review's
    equations 3.1 to 3.8). A state is the three constituent masses, in the order up, down, strange."""

    def __init__(self, name, strange=None):
        cutoff, g, k, m_light, m_strange = SETS[name]
        self.cutoff = cutoff
        self.g = g / cutoff ** 2
        self.k = k / cutoff ** 5
        self.m = [m_light] * 2 + [m_strange if strange is None else strange]
        self.vacuum = self.gaps([0.0, 0.0, 0.0], [350.0, 350.0, 520.0])
        self.omega_vacuum = self.omega(self.vacuum, [0.0, 0.0, 0.0])
        # equation 3.8: the potential with the condensates set to zero, over the vacuum
        self.bag = self.omega(self.m, [0.0] * 3, no_condensates=True) - self.omega_vacuum

    def fermi_momentum(self, m, mu):
        k2 = mu * mu - m * m
        return math.sqrt(k2) if (k2 > 0 and mu > 0) else 0.0

    def condensate(self, m, mu):
        return -COLOURS / PI2 * (scalar_integral(self.cutoff, m) - scalar_integral(self.fermi_momentum(m, mu), m))

    def condensates(self, masses, mus):
        return [self.condensate(masses[i], mus[i]) for i in range(3)]

    def masses_from(self, phi):
        """The gap equation 3.5."""
        g, k = self.g, self.k
        return [self.m[0] - 4 * g * phi[0] + 2 * k * phi[1] * phi[2],
                self.m[1] - 4 * g * phi[1] + 2 * k * phi[0] * phi[2],
                self.m[2] - 4 * g * phi[2] + 2 * k * phi[0] * phi[1]]

    def residual(self, masses, mus):
        back = self.masses_from(self.condensates(masses, mus))
        return [masses[i] - back[i] for i in range(3)]

    def gaps(self, mus, guess):
        return newton(lambda z: self.residual(z, mus), guess, [60.0, 60.0, 60.0], tol=1e-8)

    def omega(self, masses, mus, no_condensates=False):
        """The thermodynamic potential of equation 3.6 without its constant, in MeV^4."""
        total = 0.0
        for i in range(3):
            kf = self.fermi_momentum(masses[i], mus[i])
            total -= COLOURS / PI2 * (energy_integral(self.cutoff, masses[i]) + mus[i] * kf ** 3 / 3
                                      - energy_integral(kf, masses[i]))
        if not no_condensates:
            phi = self.condensates(masses, mus)
            total += 2 * self.g * sum(p * p for p in phi) - 4 * self.k * phi[0] * phi[1] * phi[2]
        return total

    def densities(self, masses, mus):
        return [self.fermi_momentum(masses[i], mus[i]) ** 3 / PI2 for i in range(3)]

    def pressure(self, masses, mus):
        return self.omega_vacuum - self.omega(masses, mus)

    def neutral(self, mub, guess):
        """Neutral matter with massless electrons in beta equilibrium at baryon chemical potential mub (the
        review's equations 3.13 to 3.16). Unknowns: the three masses and the electron chemical potential.
        Returns None if there is no solution near the guess or a Fermi momentum is beyond the cutoff."""
        mu = mub / 3

        def potentials(mue):
            return [mu - 2 * mue / 3, mu + mue / 3, mu + mue / 3]

        def fun(z):
            mus = potentials(z[3])
            n = self.densities(z[:3], mus)
            return self.residual(z[:3], mus) + [((2 * n[0] - n[1] - n[2]) / 3 - z[3] ** 3 / (3 * PI2)) / (0.1 * H3)]

        z = newton(fun, guess, [60.0, 60.0, 60.0, 30.0], tol=1e-8)
        if z is None:
            return None
        mus = potentials(z[3])
        if max(self.fermi_momentum(z[i], mus[i]) for i in range(3)) > CUTOFF_MARGIN * self.cutoff:
            return None
        n = self.densities(z[:3], mus)
        p = self.pressure(z[:3], mus) + z[3] ** 4 / (12 * PI2)
        nb = sum(n) / 3
        return {"z": z, "mub": mub, "p": p / H3, "e": (mub * nb - p) / H3, "nb": nb / H3,
                "strange_share": n[2] / sum(n) if sum(n) > 0 else 0.0}


    def neutral_with_vector(self, mub, gv, guess):
        """The same matter solved with the vector term in the equations: the unknowns are the three masses,
        the electron chemical potential and the amount by which the quark chemical potentials are lowered.
        Returns the pressure in MeV per cubic fm, the baryon density per cubic fm and the unknowns."""
        mu = mub / 3

        def potentials(mue, shift):
            return [mu - 2 * mue / 3 - shift, mu + mue / 3 - shift, mu + mue / 3 - shift]

        def fun(z):
            mus = potentials(z[3], z[4])
            n = self.densities(z[:3], mus)
            return self.residual(z[:3], mus) + [((2 * n[0] - n[1] - n[2]) / 3 - z[3] ** 3 / (3 * PI2)) / (0.1 * H3),
                                                z[4] - 2 * gv * sum(n)]

        z = newton(fun, guess, [60.0, 60.0, 60.0, 30.0, 30.0], tol=1e-8)
        if z is None:
            return None
        mus = potentials(z[3], z[4])
        n = self.densities(z[:3], mus)
        p = self.pressure(z[:3], mus) + gv * sum(n) ** 2 + z[3] ** 4 / (12 * PI2)
        return p / H3, sum(n) / 3 / H3, z


class QuarkMatter:
    """Neutral quark matter of one parameter set and one strange quark mass without the vector term, tabulated
    in baryon chemical potential. The table follows the solution in which the light quarks have lost most of
    their mass, from as far down as it exists up to where a Fermi momentum reaches the cutoff."""

    def __init__(self, name, factor=1.0, spacing=MU_STEP):
        self.q = Quarks(name, strange=SETS[name][4] * factor)
        start = self.q.neutral(MU_START, [20.0, 20.0, 300.0, 20.0])
        up, down = [], []
        s, mub = start, MU_START
        while True:
            mub += spacing
            s = self.q.neutral(mub, s["z"])
            if s is None:
                break
            up.append(s)
        s, mub = start, MU_START
        while True:
            mub -= spacing
            s2 = self.q.neutral(mub, s["z"])
            # the solution ends, or the search has landed on the solution with heavy quarks
            if s2 is None or s2["z"][0] > LIGHT_MASS_CEILING or s2["nb"] >= s["nb"]:
                break
            s = s2
            down.append(s)
        self.rows = down[::-1] + [start] + up


class Matter:
    """Quark matter with the vector term, built from the table without it. At baryon density n the baryon
    chemical potential rises by 18 G_V n and the pressure and the energy density by 9 G_V n squared. `ratio`
    is G_V over the scalar coupling G of the set. Rows of negative pressure at the low end are left out."""

    def __init__(self, base, ratio):
        self.q, self.ratio = base.q, ratio
        self.gv = ratio * base.q.g
        rows = [self.lift(r) for r in base.rows]
        first = max([i + 1 for i, r in enumerate(rows) if r["p"] <= 0.0] or [0])
        self.rows = rows[first:]
        self.mus = [r["mub"] for r in self.rows]
        self.ps = [r["p"] for r in self.rows]

    def lift(self, r):
        nb = r["nb"]
        mub = r["mub"] + 18 * self.gv * nb * H3
        p = r["p"] + 9 * self.gv * nb * nb * H3
        return dict(r, mub=mub, p=p, e=mub * nb - p, without_vector=r["mub"])

    def pressure(self, mub):
        """Pressure in MeV per cubic fm. Below the table there is no quark matter and the value is negative."""
        if mub < self.mus[0]:
            return -1.0
        j = min(max(bisect.bisect_right(self.mus, mub), 1), len(self.mus) - 1)
        t = (mub - self.mus[j - 1]) / (self.mus[j] - self.mus[j - 1])
        return self.ps[j - 1] + t * (self.ps[j] - self.ps[j - 1])

    def state(self, mub):
        """The state at baryon chemical potential mub, solved and not interpolated."""
        j = min(max(bisect.bisect_right(self.mus, mub), 1), len(self.mus) - 1)
        guess = self.rows[j - 1]["z"]
        if self.gv == 0.0:
            return self.lift(self.q.neutral(mub, guess))

        def miss(m):
            return m + 18 * self.gv * self.q.neutral(m, guess)["nb"] * H3 - mub
        inner = halve(miss, self.rows[j - 1]["without_vector"], self.rows[j]["without_vector"], 50)
        return self.lift(self.q.neutral(inner, guess))


# ------------------------------------------------------------------ matter of nucleons

def leptons(mu, muon=M_MUON):
    """Number density, pressure and energy density of electrons and muons at chemical potential mu."""
    n, p, e = mu ** 3 / (3 * PI2), mu ** 4 / (12 * PI2), mu ** 4 / (4 * PI2)
    if abs(mu) > muon:
        f = fermi(math.sqrt(mu * mu - muon ** 2), muon)
        n, p, e = n + math.copysign(f[3], mu), p + f[1], e + f[0]
    return n, p, e


def nucleon_table(name, mass, scale=1.0):
    """Neutral matter of neutrons, protons, electrons and muons in equilibrium, in the mean field model with a
    scalar meson, the omega and the rho. The unknowns of a state are the neutron and electron chemical
    potentials and the potentials x (scalar), v (omega) and rr (rho), in MeV. Returns rows of neutron
    chemical potential in MeV, pressure and energy density in MeV per cubic fm, and density over saturation.
    `mass` is the nucleon mass. The couplings stay as printed when it is moved.
    `scale` is for the exploratory part on a pure change of scale: every quantity with a dimension, the
    couplings, the densities of the table and the muon mass among them, is multiplied by the power of
    `scale` that its dimension asks for. The caller passes the nucleon mass scaled alike."""
    gs, gw, gr, b, c = NUCLEON_SETS[name]
    a = (HBARC / gs) ** 2 * scale ** 2
    bm = b * M_NUCLEON * scale
    gom, grho = (gw / HBARC) ** 2 / scale ** 2, (gr / HBARC) ** 2 / scale ** 2
    n0, muon = N0 * scale ** 3, M_MUON * scale

    def sums(mun, mue, x, v, rr):
        rs = nv = nr = q = ekin = pkin = 0.0
        for ch, t3 in ((0, -0.5), (1, 0.5)):
            ms = mass - x
            ef = mun - ch * mue - v - t3 * rr
            k2 = ef * ef - ms * ms
            if k2 > 0 and ef > 0:
                f = fermi(math.sqrt(k2), ms)
                rs += f[2]
                nv += f[3]
                nr += t3 * f[3]
                q += ch * f[3]
                ekin += f[0]
                pkin += f[1]
        return rs, nv, nr, q, ekin, pkin

    rows = []
    guess = [mass + 1.0, 40.0, 8.0, 5.0, -3.0]
    for u in DENSITIES:
        def fun(z):
            rs, nv, nr, q, ekin, pkin = sums(*z)
            return [(a * z[2] + bm * z[2] ** 2 + c * z[2] ** 3 - rs) / n0, (z[3] - gom * nv) / 100.0,
                    (z[4] - grho * nr) / 100.0, (q - leptons(z[1], muon)[0]) / n0, (nv - u * n0) / n0]
        z = newton(fun, guess, [50.0, 50.0, 50.0, 50.0, 30.0])
        if z is None or (mass - z[2]) / mass < 0.02:
            break
        guess = z
        mun, mue, x, v, rr = z
        rs, nv, nr, q, ekin, pkin = sums(*z)
        nl, pl, el = leptons(mue, muon)
        potential = 0.5 * a * x * x + bm * x ** 3 / 3 + c * x ** 4 / 4
        vector = 0.5 * v * v / gom + 0.5 * rr * rr / grho
        p = vector - potential + pkin + pl
        e = potential + vector + ekin + el
        rows.append((mun, p / H3, e / H3, u))
    return rows


# ------------------------------------------------------------------ stars

class Table:
    """Energy density against pressure, both in MeV per cubic fm, interpolated in the logarithms. Below the
    table the energy density is constant (a quark surface) or falls as a power law (matter of nucleons)."""

    def __init__(self, es, ps, surface):
        self.e, self.p, self.surface = es, ps, surface
        self.le = [math.log(e) for e in es]
        self.lp = [math.log(p) for p in ps]

    def density(self, p):
        if p <= self.p[0]:
            return self.e[0] if self.surface == "quark" else self.e[0] * (p / self.p[0]) ** 0.75
        j = min(bisect.bisect_right(self.p, p), len(self.p) - 1)
        t = (math.log(p) - self.lp[j - 1]) / (self.lp[j] - self.lp[j - 1])
        return math.exp(self.le[j - 1] + t * (self.le[j] - self.le[j - 1]))


class Star:
    """A star on layers of matter. A layer is a table and the two pressures between which it holds. Layers
    are given in order of rising pressure. The integration lands on every boundary between layers, so
    that no step straddles a jump in density."""

    def __init__(self, layers):
        self.layers = layers

    def layer(self, p):
        for i, (table, p_lo, p_hi) in enumerate(self.layers):
            if p <= p_hi:
                return i
        return len(self.layers) - 1

    def mass(self, pc, fine=1.0):
        """Mass in solar masses and radius in km of the star with central pressure pc."""
        k = MEVFM3_TO_KM2
        stop = pc * STOP_FRACTION
        inner = self.layer(pc)
        r, p = 1e-3, pc
        m = 4 * math.pi / 3 * r ** 3 * self.layers[inner][0].density(pc) * k
        for table, p_lo, p_hi in reversed(self.layers[:inner + 1]):
            floor = max(p_lo, stop)

            def slope(r, p, m):
                e = table.density(max(p, floor))
                return -(e + p) * (m + 4 * math.pi * r ** 3 * p * k) / (r * (r - 2 * m)), 4 * math.pi * r * r * e * k

            while p > floor:
                k1p, k1m = slope(r, p, m)
                h = min(STEP_LONGEST * fine, STEP_FRACTION * fine * p / abs(k1p))
                last = p + h * k1p <= floor
                if last:
                    h = (floor - p) / k1p
                k2p, k2m = slope(r + h / 2, p + h / 2 * k1p, m + h / 2 * k1m)
                k3p, k3m = slope(r + h / 2, p + h / 2 * k2p, m + h / 2 * k2m)
                k4p, k4m = slope(r + h, p + h * k3p, m + h * k3m)
                p += h / 6 * (k1p + 2 * k2p + 2 * k3p + k4p)
                m += h / 6 * (k1m + 2 * k2m + 2 * k3m + k4m)
                r += h
                if last:
                    kp, km = slope(r, p, m)
                    dr = (floor - p) / kp
                    r, m, p = r + dr, m + dr * km, floor
                    break
            if floor <= stop:
                break
        return m / MSUN_KM, r

    def highest(self, lo, hi, grid=10, steps=8, fine=1.0):
        """The largest mass over central pressures from lo to hi: mass, radius and central pressure."""
        seen = {}

        def mass(p):
            if p not in seen:
                seen[p] = self.mass(p, fine)
            return seen[p][0]

        ps = [lo * (hi / lo) ** (i / (grid - 1)) for i in range(grid)]
        i = max(range(grid), key=lambda j: mass(ps[j]))
        golden(mass, ps[max(i - 1, 0)], ps[min(i + 1, grid - 1)], steps)
        where = max(sorted(seen), key=lambda p: seen[p][0])
        return seen[where][0], seen[where][1], where


def golden(fun, lo, hi, steps):
    """The largest value of fun between lo and hi by golden section, and where it is."""
    a, b = hi - GOLD * (hi - lo), lo + GOLD * (hi - lo)
    fa, fb = fun(a), fun(b)
    for _ in range(steps):
        if fa > fb:
            hi, b, fb = b, a, fa
            a = hi - GOLD * (hi - lo)
            fa = fun(a)
        else:
            lo, a, fa = a, b, fb
            b = lo + GOLD * (hi - lo)
            fb = fun(b)
    return (fa, a) if fa > fb else (fb, b)


class Nucleons:
    """The nucleon phase of one set: its table, its stars and the mass of the star with a given central pressure."""

    def __init__(self, name, mass=M_NUCLEON, scale=1.0):
        self.rows = nucleon_table(name, mass, scale)
        self.mus = [r[0] for r in self.rows]
        self.table = Table([r[2] for r in self.rows], [r[1] for r in self.rows], "nucleons")
        self.star = Star([(self.table, 0.0, math.inf)])
        self.mass, self.radius, self.pc = self.star.highest(8.0 * scale ** 4, self.rows[-1][1], grid=24, steps=14)

    def pressure(self, mu):
        j = min(max(bisect.bisect_right(self.mus, mu), 1), len(self.mus) - 1)
        t = (mu - self.mus[j - 1]) / (self.mus[j] - self.mus[j - 1])
        return self.rows[j - 1][1] + t * (self.rows[j][1] - self.rows[j - 1][1])

    def potential(self, p):
        """Neutron chemical potential at pressure p."""
        ps = self.table.p
        j = min(max(bisect.bisect_right(ps, p), 1), len(ps) - 1)
        t = (p - ps[j - 1]) / (ps[j] - ps[j - 1])
        return self.mus[j - 1] + t * (self.mus[j] - self.mus[j - 1])

    def baryon_density(self, p):
        """Baryon density per cubic fm of the nucleon phase at pressure p."""
        j = min(max(bisect.bisect_right(self.table.p, p), 1), len(self.rows) - 1)
        t = (p - self.rows[j - 1][1]) / (self.rows[j][1] - self.rows[j - 1][1])
        return SATURATION * (self.rows[j - 1][3] + t * (self.rows[j][3] - self.rows[j - 1][3]))


def limit(nuc, qm, fine=1.0):
    """The highest mass of a star built by the Maxwell construction: at every baryon chemical potential the
    phase with the higher pressure is the one present, up to the top of the quark matter table.
    Kinds: "nucleons" when the two pressures do not cross below the centre of the heaviest star of
    nucleons; "nucleon star at the transition" when the heaviest star is the star of nucleons whose centre
    has just reached the transition; "quark core" when a star with quark matter at its centre is heavier."""
    def excess(mu):
        return qm.pressure(mu) - nuc.pressure(mu)

    top = qm.mus[-1]
    mus = [m for m in nuc.mus if m < top] + [top]
    sign = excess(mus[0]) > 0.0
    out = {"quark_matter_first": sign, "top_of_quark_table": top}
    cuts = []
    for i in range(1, len(mus)):
        s = excess(mus[i]) > 0.0
        if s != sign:
            cuts.append(halve(excess, mus[i - 1], mus[i], 40))
            sign = s
    out["crossings"] = len(cuts)
    out["mass_of_nucleons"] = nuc.mass
    centre = nuc.potential(nuc.pc)
    out["potential_at_centre_of_heaviest_star_of_nucleons"] = centre
    if not cuts or out["quark_matter_first"]:
        out["mass"], out["kind"] = nuc.mass, "nucleons"
        out["reach"] = centre < top
        return out
    mu_t = cuts[0]
    p_t = nuc.pressure(mu_t)
    mu_end = cuts[1] if len(cuts) > 1 else top
    rows = [r for r in qm.rows if mu_t < r["mub"] < mu_end]
    first, last = qm.state(mu_t), qm.state(mu_end)
    es = [first["e"]] + [r["e"] for r in rows] + [last["e"]]
    ps = [p_t] + [r["p"] for r in rows] + [last["p"]]
    quark_table = Table(es, ps, "quark")
    star = Star([(nuc.table, 0.0, p_t), (quark_table, p_t, math.inf)])
    beyond = p_t >= nuc.pc
    at_transition = nuc.mass if beyond else star.mass(p_t, fine)[0]
    out.update({"transition_potential": mu_t, "transition_pressure": p_t,
                "transition_density_nucleons": nuc.baryon_density(p_t), "transition_density_quarks": first["nb"],
                "energy_density_ratio": first["e"] / nuc.table.density(p_t),
                "strange_share_at_transition": first["strange_share"],
                "strange_mass_at_transition": first["z"][2], "light_mass_at_transition": first["z"][1],
                "transition_beyond_heaviest_star_of_nucleons": beyond,
                "mass_at_transition": at_transition})
    if beyond:
        out["mass"], out["kind"] = nuc.mass, "nucleons"
        return out
    core, _, pc = star.highest(p_t * 1.001, ps[-1], grid=16, steps=10, fine=fine)
    just_inside = star.mass(p_t * 1.02)[0]
    out["mass_just_inside"] = just_inside
    out["stable_at_onset"] = just_inside > at_transition + 1e-6
    out["mass_at_top_of_quark_table"] = star.mass(ps[-1])[0]
    out["rising_at_top_of_quark_table"] = star.mass(ps[-1])[0] > star.mass(ps[-1] * 0.97)[0]
    out["pressure_at_top_of_quark_table"] = ps[-1]
    out["heaviest_with_quark_core"] = core
    if core > at_transition + 1e-4:
        out["mass"], out["kind"], out["central_pressure"] = core, "quark core", pc
    else:
        out["mass"], out["kind"] = at_transition, "nucleon star at the transition"
    return out


# ------------------------------------------------------------------ two flavours, for the controls

class TwoFlavours:
    """The two-flavour model in mean field with a sharp cutoff (the review's equations 2.54 to 2.63). Both
    quarks have the same mass. A vector term of strength gv does not enter the mass at a given density."""

    def __init__(self, cutoff, g, m):
        self.cutoff, self.g, self.m = cutoff, g / cutoff ** 2, m
        self.vacuum = self.mass(0.0)

    def mass(self, kf):
        """The mass at Fermi momentum kf, on the solution that comes down from the vacuum. For massless quarks
        the gap equation is divided by the mass, which leaves out its solution at zero. None if there is none."""
        if self.m > 0.0:
            return newton(lambda z: [self.gap(z[0], kf)], [400.0], [60.0])[0]

        def reduced(mass):
            return 1.0 + 4 * self.g * self.condensate(mass, kf) / mass
        return None if reduced(1e-6) >= 0.0 else halve(reduced, 1e-6, 2 * self.cutoff)

    def condensate(self, mass, kf):
        """The condensate of one flavour, in MeV cubed."""
        return -COLOURS / PI2 * (scalar_integral(self.cutoff, mass) - scalar_integral(kf, mass))

    def gap(self, mass, kf):
        return mass - (self.m - 4 * self.g * self.condensate(mass, kf))

    def omega(self, mass, kf):
        """Equation 2.62 without its constant and without the vector term, at Fermi momentum kf, in MeV^4."""
        inner = math.sqrt(kf * kf + mass * mass)
        return (-2 * COLOURS / PI2 * (energy_integral(self.cutoff, mass) + inner * kf ** 3 / 3 - energy_integral(kf, mass))
                + (mass - self.m) ** 2 / (4 * self.g))

    def bag(self):
        """Equation 2.60."""
        return self.omega(self.m, 0.0) - self.omega(self.vacuum, 0.0)

    def massless(self, kf, gv):
        """Massless quarks filled to kf: the chemical potential and the potential over the vacuum."""
        n = 2 * kf ** 3 / PI2
        return kf + 2 * gv * n, self.omega(0.0, kf) - gv * n * n - self.omega(self.vacuum, 0.0)

    def massive(self, kf, gv):
        """The solution with a mass at Fermi momentum kf: mass, chemical potential, potential over the vacuum."""
        mass = self.mass(kf)
        if mass is None:
            return None
        n = 2 * kf ** 3 / PI2
        return mass, math.sqrt(kf * kf + mass * mass) + 2 * gv * n, self.omega(mass, kf) - gv * n * n - self.omega(self.vacuum, 0.0)


def tag(x):
    return ("%g" % x).replace(".", "p")


def two_flavour_controls(out):
    cutoff, g, m = TWO_FLAVOURS
    mine = {}
    full = TwoFlavours(cutoff, g, m)
    mine["two_flavour_mass"] = full.vacuum
    mine["two_flavour_condensate_root"] = -(-full.condensate(full.vacuum, 0.0)) ** (1 / 3)
    mine["two_flavour_bag_constant"] = full.bag() / H3
    chiral = TwoFlavours(cutoff, g, 0.0)
    out["two_flavour_massless_vacuum_mass_mine"] = round(chiral.vacuum, 1)
    out["two_flavour_massless_vacuum_mass_printed"] = PRINTED_MASSLESS_VACUUM_MASS
    # without the vector term: the chemical potential at which massless quarks reach the pressure of the vacuum
    mine["two_flavour_massless_transition_without_vector"] = halve(lambda k: chiral.massless(k, 0.0)[1], 200.0, 500.0)
    out["two_flavour_transition_without_vector_is_below_the_vacuum_mass"] = (
        mine["two_flavour_massless_transition_without_vector"] < chiral.vacuum)
    # with the vector term as strong as the scalar one: the mass falls to zero without a jump. The Fermi
    # momentum at which the gap equation loses its solution with a mass, and the chemical potential there
    gv = chiral.g
    edge = halve(lambda k: 0.5 - (chiral.mass(k) is None), 200.0, 500.0)
    mine["two_flavour_massless_transition_vector_equal_to_scalar"] = chiral.massless(edge, gv)[0]
    out["two_flavour_fermi_momentum_where_the_mass_vanishes"] = round(edge, 1)
    # on the way there the solution with a mass must lie lower than massless quarks at the same chemical potential,
    # and its mass must fall to zero without a jump
    lower, masses = True, []
    for i in range(1, 40):
        s = chiral.massive(edge * i / 40, gv)
        masses.append(s[0])
        k0 = halve(lambda q: chiral.massless(q, gv)[0] - s[1], 0.0, 600.0)
        lower = lower and s[2] <= chiral.massless(k0, gv)[1] + 1e-6
    out["two_flavour_massive_solution_lower_up_to_the_transition"] = lower
    out["two_flavour_mass_falls_all_the_way"] = all(b < a for a, b in zip(masses, masses[1:]))
    out["two_flavour_mass_just_before_the_transition"] = round(chiral.mass(edge * 0.9999), 1)
    return mine


def part_one(out):
    """The controls. Returns what the later parts reuse."""
    mine = two_flavour_controls(out)
    passed = 0
    for key, (printed, tolerance) in PRINTED.items():
        out["control_%s_mine" % key] = round(mine[key], 2)
        out["control_%s_printed" % key] = printed
        ok = abs(mine[key] - printed) <= tolerance
        out["control_%s_within_tolerance" % key] = ok
        passed += ok
    # the sixth calculation again, with the vector term at zero
    base = {(name, f): QuarkMatter(name, f) for name in SETS for f in FACTORS}
    nucleons = {name: Nucleons(name) for name in NUCLEON_SETS}
    again = 0
    for nname, nuc in nucleons.items():
        for name in SETS:
            label = "%s_%s" % (name, nname)
            for f, printed in zip(FACTORS, SIXTH[label]):
                r = limit(nuc, Matter(base[(name, f)], 0.0))
                mass = r["mass"]
                key = "control_sixth_calculation_%s_factor_%s" % (label, tag(f))
                out[key + "_mine"], out[key + "_printed"] = round(mass, 4), printed
                again += round(mass, 4) == printed
                if f == 1.0:
                    out["quark_matter_sets_the_limit_%s_vector_0" % label] = r["kind"] != "nucleons"
    out["control_sixth_calculation_masses"], out["control_sixth_calculation_masses_given_again"] = 12, again
    passed += again == 12
    out["controls"], out["controls_within_tolerance"] = len(PRINTED) + 1, passed
    # the review's statement that the masses at a given density do not depend on the vector term: the
    # equations solved with the term in them, against the table built from the solution without it
    # The search starts away from the answer. The slope of the pressure against the baryon chemical potential,
    # taken from two such solutions, must give back the baryon density.
    worst_p = worst_n = worst_m = worst_slope = 0.0
    for name in SETS:
        q = base[(name, 1.0)].q
        for ratio in VECTOR:
            matter = Matter(base[(name, 1.0)], ratio)
            for row in matter.rows[2::12]:
                shift = 6 * matter.gv * row["nb"] * H3
                guess = [m + 10.0 for m in row["z"][:3]] + [row["z"][3] + 5.0, 0.8 * shift]
                direct = q.neutral_with_vector(row["mub"], matter.gv, guess)
                worst_p = max(worst_p, abs(direct[0] / row["p"] - 1.0))
                worst_n = max(worst_n, abs(direct[1] / row["nb"] - 1.0))
                worst_m = max(worst_m, max(abs(direct[2][i] - row["z"][i]) for i in range(3)))
                above = q.neutral_with_vector(row["mub"] + 1.0, matter.gv, direct[2])
                below = q.neutral_with_vector(row["mub"] - 1.0, matter.gv, direct[2])
                worst_slope = max(worst_slope, abs((above[0] - below[0]) / 2.0 / row["nb"] - 1.0))
    out["direct_solution_largest_mismatch_of_pressure"] = round(worst_p, 7)
    out["direct_solution_largest_mismatch_of_density"] = round(worst_n, 7)
    out["direct_solution_largest_mismatch_of_masses_mev"] = round(worst_m, 5)
    out["direct_solution_largest_mismatch_of_pressure_slope_and_density"] = round(worst_slope, 6)
    return base, nucleons


def main():
    out = {}

    # ---------------- part one: the controls
    base, nucleons = part_one(out)

    # ---------------- parts two and three: the transition and the highest mass, nucleon mass fixed
    matter = {(name, f, ratio): Matter(base[(name, f)], ratio)
              for name in SETS for f in FACTORS for ratio in (0.0,) + VECTOR}
    for nname, nuc in nucleons.items():
        out["mass_of_nucleons_%s" % nname] = round(nuc.mass, 4)
        out["central_density_of_heaviest_star_of_nucleons_%s" % nname] = round(nuc.baryon_density(nuc.pc), 4)
        out["central_potential_of_heaviest_star_of_nucleons_%s" % nname] = round(nuc.potential(nuc.pc), 1)
    results = {(nname, name, 0.0, f): limit(nuc, matter[(name, f, 0.0)])
               for nname, nuc in nucleons.items() for name in SETS for f in FACTORS}
    total = {"lowers": 0, "no_change": 0, "raises": 0}
    for ratio in VECTOR:
        counts = {"lowers": 0, "no_change": 0, "raises": 0}
        for nname, nuc in nucleons.items():
            for name in SETS:
                label = "%s_%s_vector_%s" % (name, nname, tag(ratio))
                for f in FACTORS:
                    r = results[(nname, name, ratio, f)] = limit(nuc, matter[(name, f, ratio)])
                    key = "%s_factor_%s" % (label, tag(f))
                    out["highest_mass_" + key] = round(r["mass"], 4)
                    out["kind_" + key] = r["kind"]
                    out["crossings_" + key] = r["crossings"]
                    for k2, digits in (("transition_potential", 1), ("transition_pressure", 2),
                                       ("transition_density_nucleons", 4), ("transition_density_quarks", 4),
                                       ("strange_share_at_transition", 4), ("mass_at_transition", 4),
                                       ("heaviest_with_quark_core", 4)):
                        if k2 in r:
                            out["%s_%s" % (k2, key)] = round(r[k2], digits)
                    for k2 in ("transition_beyond_heaviest_star_of_nucleons", "reach"):
                        if k2 in r:
                            out["%s_%s" % (k2, key)] = r[k2]
                here = results[(nname, name, ratio, 1.0)]
                lighter = results[(nname, name, ratio, 0.9)]["mass"] - here["mass"]
                heavier = results[(nname, name, ratio, 1.1)]["mass"] - here["mass"]
                out["change_lighter_" + label] = round(lighter, 4)
                out["change_heavier_" + label] = round(heavier, 4)
                word = "lowers" if lighter < -FLAT else "raises" if lighter > FLAT else "no_change"
                counts[word] += 1
                total[word] += 1
                out["quark_matter_sets_the_limit_" + label] = here["kind"] != "nucleons"
                out["top_of_quark_table_" + label] = round(here["top_of_quark_table"], 1)
                # the fourth observable
                out["reaches_measured_" + label] = here["mass"] >= MEASURED
        for word, n in counts.items():
            out["pairs_lighter_%s_vector_%s" % (word, tag(ratio))] = n
    out["cases"] = 4 * len(VECTOR)
    for word, n in total.items():
        out["cases_lighter_" + word] = n

    # ---------------- part four: the nucleon mass moved with the strange quark mass
    moved = {(nname, 0.0): nuc for nname, nuc in nucleons.items()}

    def nucleons_at(nname, content, f):
        key = (nname, round(content * (f - 1.0), 6))
        if key not in moved:
            moved[key] = Nucleons(nname, M_NUCLEON + content * (f - 1.0))
        return moved[key]

    for label, content in STRANGE_CONTENT:
        out["strange_content_%s" % label] = round(content, 1)
        for nname in NUCLEON_SETS:
            for f, way in ((0.9, "lighter"), (1.1, "heavier")):
                out["change_%s_of_nucleons_alone_%s_strange_content_%s" % (way, nname, label)] = round(
                    nucleons_at(nname, content, f).mass - nucleons[nname].mass, 4)
        # the strength zero is the sixth calculation, given here for comparison and not counted
        for ratio in (0.0,) + VECTOR:
            counts = {"lowers": 0, "no_change": 0, "raises": 0}
            for nname in NUCLEON_SETS:
                for name in SETS:
                    for f, way in ((0.9, "lighter"), (1.1, "heavier")):
                        r = limit(nucleons_at(nname, content, f), matter[(name, f, ratio)])
                        d = r["mass"] - results[(nname, name, ratio, 1.0)]["mass"]
                        key = "%s_%s_vector_%s_strange_content_%s" % (name, nname, tag(ratio), label)
                        out["change_%s_%s" % (way, key)] = round(d, 4)
                        out["kind_%s_%s" % (way, key)] = r["kind"]
                        if f == 0.9:
                            counts["lowers" if d < -FLAT else "raises" if d > FLAT else "no_change"] += 1
            for word, n in counts.items():
                out["pairs_lighter_%s_vector_%s_strange_content_%s" % (word, tag(ratio), label)] = n

    # ---------------- part five: added after the planned numbers were seen (exploratory)
    # the strange content of the nucleon at which the response changes sign, on a grid
    for ratio in VECTOR:
        for nname in NUCLEON_SETS:
            for name in SETS:
                label = "%s_%s_vector_%s" % (name, nname, tag(ratio))
                here = results[(nname, name, ratio, 1.0)]["mass"]
                for f, way in ((0.9, "lighter"), (1.1, "heavier")):
                    series = [limit(nucleons_at(nname, c, f), matter[(name, f, ratio)])["mass"] - here for c in CONTENT_GRID]
                    cross = None
                    for (c1, a1), (c2, a2) in zip(zip(CONTENT_GRID, series), zip(CONTENT_GRID[1:], series[1:])):
                        if abs(a1) > FLAT and abs(a2) > FLAT and (a1 < 0) != (a2 < 0):
                            cross = c1 + (c2 - c1) * a1 / (a1 - a2)
                            break
                    out["strange_content_where_%s_changes_sign_%s" % (way, label)] = None if cross is None else round(cross, 1)
                    out["change_%s_%s_strange_content_10" % (way, label)] = round(series[1], 4)
    # the strength the review's table lists for a third parameter set
    closed = 0
    for nname, nuc in nucleons.items():
        for name in SETS:
            label = "%s_%s_vector_%s" % (name, nname, tag(VECTOR_OF_THIRD_SET))
            masses = [limit(nuc, Matter(base[(name, f)], VECTOR_OF_THIRD_SET)) for f in FACTORS]
            out["highest_mass_%s_factor_1" % label] = round(masses[1]["mass"], 4)
            out["change_lighter_" + label] = round(masses[0]["mass"] - masses[1]["mass"], 4)
            out["change_heavier_" + label] = round(masses[2]["mass"] - masses[1]["mass"], 4)
            out["quark_matter_sets_the_limit_" + label] = masses[1]["kind"] != "nucleons"
            closed += all(m["kind"] == "nucleons" for m in masses)
    out["pairs_with_nucleons_alone_at_the_strength_of_the_third_set"] = closed
    # The limit set beside the mass scale of stars. In the equations of a star, if every quantity with a
    # dimension in the matter follows one mass, the highest mass goes as the inverse square of that mass.
    # So does every other mass that gravity and the nucleon mass set between them. A change of the nucleon
    # mass therefore moves the limit and the mass scale of stars together, and what can change the count
    # of stars above the limit is the limit times the square of the nucleon mass. First the arithmetic:
    # a pure change of scale of nucleon matter leaves that product alone. Then the product for every case
    # of part four, given as a change in solar masses of our world.
    for nname in NUCLEON_SETS:
        ours = nucleons[nname].mass
        for label, content in STRANGE_CONTENT:
            lam = (M_NUCLEON - 0.1 * content) / M_NUCLEON
            pure = Nucleons(nname, M_NUCLEON * lam, scale=lam).mass
            rule = nucleons_at(nname, content, 0.9).mass
            if label == "41":
                out["pure_change_of_scale_%s_shift_of_limit_times_mass_squared" % nname] = round(pure * lam * lam / ours - 1.0, 6)
            out["share_of_a_pure_change_of_scale_%s_strange_content_%s" % (nname, label)] = round((rule - ours) / (pure - ours), 3)
    for label, content in STRANGE_CONTENT:
        for ratio in (0.0,) + VECTOR:
            counts = {"lowers": 0, "no_change": 0, "raises": 0}
            for nname in NUCLEON_SETS:
                for name in SETS:
                    here = results[(nname, name, ratio, 1.0)]["mass"]
                    for f, way in ((0.9, "lighter"), (1.1, "heavier")):
                        r = limit(nucleons_at(nname, content, f), matter[(name, f, ratio)])
                        lam = (M_NUCLEON + content * (f - 1.0)) / M_NUCLEON
                        d = r["mass"] * lam * lam - here
                        key = "%s_%s_vector_%s_strange_content_%s" % (name, nname, tag(ratio), label)
                        out["change_%s_against_the_mass_scale_%s" % (way, key)] = round(d, 4)
                        if f == 0.9:
                            counts["lowers" if d < -FLAT else "raises" if d > FLAT else "no_change"] += 1
            for word, n in counts.items():
                out["pairs_lighter_%s_against_the_mass_scale_vector_%s_strange_content_%s" % (word, tag(ratio), label)] = n

    # ---------------- part six: numerical checks on the 36 planned masses
    worst_table = worst_star = 0.0
    for name in SETS:
        for f in FACTORS:
            fine = QuarkMatter(name, f, spacing=MU_STEP / 2)
            for ratio in VECTOR:
                for nname, nuc in nucleons.items():
                    here = results[(nname, name, ratio, f)]["mass"]
                    worst_table = max(worst_table, abs(limit(nuc, Matter(fine, ratio))["mass"] - here))
                    worst_star = max(worst_star, abs(limit(nuc, matter[(name, f, ratio)], fine=0.5)["mass"] - here))
    out["largest_shift_with_half_the_table_spacing"] = round(worst_table, 5)
    out["largest_shift_with_finer_star_integration"] = round(worst_star, 5)
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
