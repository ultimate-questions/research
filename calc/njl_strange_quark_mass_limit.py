"""The strange quark mass and the highest mass of a neutron star when the vacuum pressure of quark matter is computed.

The fifth calculation of this ledger on the strange quark mass used the bag model for
the dense phase. Its answer turned on what was held fixed while the strange quark mass
was changed: the bag constant, or the density at which nucleons give way to quarks.
Neither is a constant of nature.

Here the dense phase is the model of Nambu and Jona-Lasinio with three flavours, in the
form and with the parameter sets printed in Buballa's review (2005). The quarks get
their masses from condensates, the condensates follow from the quark masses of the
Lagrangian and the couplings, and the pressure of the vacuum, which stands where the
bag constant stood, follows with them. The only thing changed is the strange quark mass
of the Lagrangian. The two couplings, the cutoff and the light quark mass stay as fitted.

The plan of this test was committed before any of it was run, with its controls, its
stopping rule and what each outcome would mean: log/20261223-116603.md, under Next,
first held by commit a13ad26.

Part one rebuilds numbers the review prints: the vacuum of two parameter sets, the
first-order transition at equal chemical potentials, neutral matter with electrons, and
one case in which the review itself lowers the strange quark mass.

Part two is the first observable of the plan: the bag constant of the model as a function
of the strange quark mass.

Part three is the second: the highest mass of a star built by a Maxwell construction
from matter of nucleons and this quark matter, for two parameter sets and two sets of
nucleon couplings, at 0.9, 1 and 1.1 times the fitted strange quark mass, and a scan
from 0.5 to 1.5 times for the shape.

Part four is the sensitivity run declared in the plan: the nucleon mass is moved with the
strange quark mass by the nucleon's strange content, at the two values in the ledger.

Part five was added after the planned numbers were seen and is exploratory in the sense
of the plan: the same run on a grid of values of the strange content, to find where the
response changes sign, the model's own answer of the light quark mass to the strange
quark mass, a second solution with heavy quarks at low density, and two numerical checks
on the twelve planned masses.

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
REVIEW_DENSITY = 0.17               # per cubic fm: the review's unit of baryon density

# ---- r-buballa-njl-printed-numbers: numbers the review prints, each with the tolerance set in the plan.
# Masses and chemical potentials in MeV, cube roots of condensates in MeV, bag constants in MeV per
# cubic fm, densities in units of REVIEW_DENSITY, energies per baryon in MeV.
PRINTED = {
    "rkh_light_mass": (367.7, 1.0), "rkh_strange_mass": (549.5, 1.0),
    "rkh_light_condensate_root": (-241.9, 1.0), "rkh_strange_condensate_root": (-257.7, 1.0),
    "rkh_bag_constant": (291.7, 1.0),
    "hk_light_mass": (335.0, 1.0), "hk_strange_mass": (527.0, 1.0),
    "hk_light_condensate_root": (-246.9, 1.0), "hk_strange_condensate_root": (-267.0, 1.0),
    "hk_bag_constant": (295.5, 1.0),
    "rkh_equal_potentials_transition": (361.0, 2.0),
    "rkh_equal_potentials_light_mass_after": (52.5, 1.0),
    "rkh_equal_potentials_strange_mass_after": (464.4, 1.0),
    "rkh_equal_potentials_density_after": (2.4, 0.1),
    "rkh_strange_mass_light_condensates_gone": (462.8, 1.0),
    "rkh_bag_constant_light_condensates_gone": (113.2, 1.0),
    "rkh_neutral_strange_onset_density": (3.85, 0.1),
    "rkh_neutral_lowest_energy_per_baryon": (1102.0, 3.0),
    "rkh_neutral_density_at_lowest_energy": (2.25, 0.1),
    "rkh_strange_85_lowest_energy_per_baryon": (1075.0, 3.0),
}
PRINTED_LIGHT_MASS_IN_TEXT_HK = 335.5          # the review's Section 7.1.2, for the same set
LOWERED_STRANGE_MASS = 85.0                    # MeV: the review's own case with a lighter strange quark
# Two further cases of the same passage of the review, which a checker of the record pointed out after the
# planned numbers were seen. They were not controls of the plan. The review gives a lowest energy per baryon
# of about 930 MeV for a strange quark mass of 10 MeV, and for 25 MeV with massless light quarks.
FURTHER_PRINTED_ENERGY = 930.0
FURTHER_CASES = {"strange_10": (10.0, None), "strange_25_massless_light": (25.0, 1e-3)}   # 1e-3 MeV stands for zero

# ---- r-knorren-hyperon-model-inputs: nucleon coupling constants of two published sets (coupling over
# meson mass for the scalar meson, the omega and the rho, in fm, and the two scalar self-couplings b and c),
# the nucleon mass in MeV and the saturation density per cubic fm
NUCLEON_SETS = {"gm1": (3.434, 2.674, 2.100, 0.002947, -0.001070),
                "gm3": (3.151, 2.195, 2.189, 0.008659, -0.002421)}
M_NUCLEON = 939.0
SATURATION = 0.153
# ---- r-knorren-hyperon-benchmarks: the highest mass it prints for stars of nucleons with each set
PRINTED_NUCLEONS = {"gm1": 2.346, "gm3": 2.005}

# ---- r-romani-2025-mass-bound: the mass of PSR J1614-2230 in solar masses, as calc/pulsar_mass_limits.py carries it
MEASURED = 1.937

# ---- the nucleon's strange content, in MeV: how far the nucleon mass moves when the strange quark mass
# is changed by its whole size. r-alexandrou-strange-sigma-term, and r-shanahan-hyperon-sigma-terms, which
# gives it as a share of the nucleon mass.
STRANGE_CONTENT = {"larger": 45.6, "smaller": 0.022 * 939.0}
# ---- r-flag-2024-strange-sigma-term: the two lattice averages of the same quantity in MeV, for four and for
# three flavours of sea quarks. Opened after the planned numbers were seen, so the runs with them are exploratory.
STRANGE_CONTENT_AVERAGES = {"four_flavours": 41.0, "three_flavours": 44.9}

# ---- not given in the papers: standard values
HBARC = 197.327                     # MeV fm
M_MUON = 105.66                     # MeV
MEVFM3_TO_KM2 = 1.32383e-6          # G/c^4 times 1 MeV per cubic fm, in km^-2
MSUN_KM = 1.4766
COLOURS = 3.0

# ---- this script's choices
FACTORS = (0.9, 1.0, 1.1)                                   # the plan's three strange quark masses
SCAN = tuple(round(0.5 + 0.1 * i, 1) for i in range(11))    # the plan's scan, for the shape only
MU_STEP = 4.0                       # MeV: spacing of the quark matter table in baryon chemical potential
MU_START = 1400.0                   # MeV: where the table is begun before it is carried up and down
CUTOFF_MARGIN = 0.999               # the table stops where a Fermi momentum reaches this share of the cutoff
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

    def __init__(self, name, strange=None, light=None):
        cutoff, g, k, m_light, m_strange = SETS[name]
        self.cutoff = cutoff
        self.g = g / cutoff ** 2
        self.k = k / cutoff ** 5
        self.m = [m_light if light is None else light] * 2 + [m_strange if strange is None else strange]
        self.vacuum = self.gaps([0.0, 0.0, 0.0], [350.0, 350.0, 520.0])
        self.omega_vacuum = self.omega(self.vacuum, [0.0, 0.0, 0.0])
        # equation 3.8: the potential with the condensates set to zero, over the vacuum
        self.bag = self.omega(self.m, [0.0] * 3, no_condensates=True) - self.omega_vacuum

    def light_condensates_gone(self):
        """The strange quark mass when the light condensates are zero and no strange quarks are present, and
        the potential of that state over the vacuum (the review's equation 3.10)."""
        lone = newton(lambda m: [m[0] - (self.m[2] - 4 * self.g * self.condensate(m[0], 0.0))], [460.0], [60.0])[0]
        phi = self.condensate(lone, 0.0)
        omega = (-COLOURS / PI2 * (2 * energy_integral(self.cutoff, self.m[0]) + energy_integral(self.cutoff, lone))
                 + 2 * self.g * phi ** 2)
        return lone, omega - self.omega_vacuum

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


class QuarkMatter:
    """Neutral quark matter of one parameter set and one strange quark mass, tabulated in baryon chemical
    potential from where its pressure is zero up to where a Fermi momentum reaches the cutoff."""

    def __init__(self, name, factor=1.0, strange=None, spacing=MU_STEP, light=None):
        self.q = Quarks(name, strange=SETS[name][4] * factor if strange is None else strange, light=light)
        start = self.q.neutral(MU_START, [20.0, 20.0, 300.0, 20.0])
        up, down = [], []
        s, mub = start, MU_START
        while True:
            mub += spacing
            s = self.q.neutral(mub, s["z"])
            if s is None:
                break
            up.append(s)
        s, mub, step = start, MU_START, spacing
        self.zero = None
        while step > 1e-3:
            s2 = self.q.neutral(mub - step, s["z"])
            if s2 is None or s2["p"] <= 0.0:
                # near the point of zero pressure the walk shortens its step
                if s2 is not None and step <= 1e-2:
                    self.zero = s
                    break
                step /= 4
                continue
            mub -= step
            s = s2
            if step == spacing:
                down.append(s)
        # the state of zero pressure, where the energy per baryon is lowest, is self.zero (to 0.01 MeV)
        self.rows = down[::-1] + [start] + up
        self.mus = [r["mub"] for r in self.rows]
        self.ps = [r["p"] for r in self.rows]

    def pressure(self, mub):
        """Pressure in MeV per cubic fm. Below the table there is no quark matter and the value is negative."""
        if mub < self.mus[0]:
            return -1.0
        j = min(max(bisect.bisect_right(self.mus, mub), 1), len(self.mus) - 1)
        t = (mub - self.mus[j - 1]) / (self.mus[j] - self.mus[j - 1])
        return self.ps[j - 1] + t * (self.ps[j] - self.ps[j - 1])

    def state(self, mub):
        j = min(max(bisect.bisect_right(self.mus, mub), 1), len(self.mus) - 1)
        return self.q.neutral(mub, self.rows[j - 1]["z"])

    def heavy_branch(self):
        """A second solution at low density: a thin gas of quarks that keep their vacuum masses. It begins
        where the chemical potential reaches the light quark mass of the vacuum. Returns its highest
        pressure and the baryon chemical potential there, or None if it is not found."""
        z, mub, best = self.q.vacuum + [1.0], 3 * self.q.vacuum[0] + 0.5, None
        while mub < self.mus[-1]:
            s = self.q.neutral(mub, z)
            if s is None or s["z"][0] < 200.0:
                break
            z, best = s["z"], s
            mub += 1.0
        return best

    def strange_onset(self):
        """The first state of the table, from below, that holds strange quarks, found to within the table's
        spacing and then by halving."""
        for a, b in zip(self.rows, self.rows[1:]):
            if a["strange_share"] <= 0.0 < b["strange_share"]:
                def share(m, z=b["z"]):
                    return self.q.neutral(m, z)["strange_share"] - 1e-12
                return self.q.neutral(halve(share, a["mub"], b["mub"]), b["z"])
        return None


# ------------------------------------------------------------------ matter of nucleons

def leptons(mu):
    """Number density, pressure and energy density of electrons and muons at chemical potential mu."""
    n, p, e = mu ** 3 / (3 * PI2), mu ** 4 / (12 * PI2), mu ** 4 / (4 * PI2)
    if abs(mu) > M_MUON:
        f = fermi(math.sqrt(mu * mu - M_MUON ** 2), M_MUON)
        n, p, e = n + math.copysign(f[3], mu), p + f[1], e + f[0]
    return n, p, e


def nucleon_table(name, mass):
    """Neutral matter of neutrons, protons, electrons and muons in equilibrium, in the mean field model with a
    scalar meson, the omega and the rho. The unknowns of a state are the neutron and electron chemical
    potentials and the potentials x (scalar), v (omega) and rr (rho), in MeV. Returns rows of neutron
    chemical potential in MeV, pressure and energy density in MeV per cubic fm, and density over saturation.
    `mass` is the nucleon mass. The couplings stay as printed when it is moved."""
    gs, gw, gr, b, c = NUCLEON_SETS[name]
    a = (HBARC / gs) ** 2
    bm = b * M_NUCLEON
    gom, grho = (gw / HBARC) ** 2, (gr / HBARC) ** 2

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
            return [(a * z[2] + bm * z[2] ** 2 + c * z[2] ** 3 - rs) / N0, (z[3] - gom * nv) / 100.0,
                    (z[4] - grho * nr) / 100.0, (q - leptons(z[1])[0]) / N0, (nv - u * N0) / N0]
        z = newton(fun, guess, [50.0, 50.0, 50.0, 50.0, 30.0])
        if z is None or (mass - z[2]) / mass < 0.02:
            break
        guess = z
        mun, mue, x, v, rr = z
        rs, nv, nr, q, ekin, pkin = sums(*z)
        nl, pl, el = leptons(mue)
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

    def __init__(self, name, mass=M_NUCLEON):
        self.rows = nucleon_table(name, mass)
        self.mus = [r[0] for r in self.rows]
        self.table = Table([r[2] for r in self.rows], [r[1] for r in self.rows], "nucleons")
        self.star = Star([(self.table, 0.0, math.inf)])
        self.mass, self.radius, self.pc = self.star.highest(8.0, self.rows[-1][1], grid=24, steps=14)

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


def tag(x):
    return ("%g" % x).replace(".", "p")


def main():
    out = {}

    # ---------------- part one: the review's printed numbers
    mine = {}
    for name in ("rkh", "hk"):
        q = Quarks(name)
        phi = q.condensates(q.vacuum, [0.0] * 3)
        mine[name + "_light_mass"] = q.vacuum[0]
        mine[name + "_strange_mass"] = q.vacuum[2]
        mine[name + "_light_condensate_root"] = -(-phi[0]) ** (1 / 3)
        mine[name + "_strange_condensate_root"] = -(-phi[2]) ** (1 / 3)
        mine[name + "_bag_constant"] = q.bag / H3
        # the strange mass the gap equation gives from the review's own printed condensates
        lu, ls = PRINTED[name + "_light_condensate_root"][0] ** 3, PRINTED[name + "_strange_condensate_root"][0] ** 3
        back = q.masses_from([lu, lu, ls])
        out["%s_light_mass_from_printed_condensates" % name] = round(back[0], 1)
        out["%s_strange_mass_from_printed_condensates" % name] = round(back[2], 1)
    out["hk_light_mass_printed_in_text"] = PRINTED_LIGHT_MASS_IN_TEXT_HK

    q = Quarks("rkh")
    # equal chemical potentials and no electrons: the branch on which the light quarks have lost most of
    # their mass, followed down in chemical potential to where its pressure is zero
    z, mu, prev = [30.0, 30.0, 470.0], 500.0, None
    while mu > 300.0:
        z2 = q.gaps([mu] * 3, z)
        if z2 is None or z2[0] > 200.0:
            break
        p = q.pressure(z2, [mu] * 3)
        if p <= 0.0 and prev is not None:
            def pr(m, guess=prev[1]):
                return q.pressure(q.gaps([m] * 3, guess), [m] * 3)
            muc = halve(pr, mu, prev[0])
            zc = q.gaps([muc] * 3, prev[1])
            mine["rkh_equal_potentials_transition"] = muc
            mine["rkh_equal_potentials_light_mass_after"] = zc[0]
            mine["rkh_equal_potentials_strange_mass_after"] = zc[2]
            mine["rkh_equal_potentials_density_after"] = sum(q.densities(zc, [muc] * 3)) / 3 / H3 / REVIEW_DENSITY
            break
        prev, z = (mu, z2), z2
        mu -= 1.0
    # the strange quark alone, with the light condensates at zero and no strange quarks present
    lone, without = q.light_condensates_gone()
    mine["rkh_strange_mass_light_condensates_gone"] = lone
    mine["rkh_bag_constant_light_condensates_gone"] = without / H3
    # neutral matter with electrons
    matter = {(name, f): QuarkMatter(name, f) for name in SETS for f in SCAN}
    qm = matter[("rkh", 1.0)]
    onset = qm.strange_onset()
    mine["rkh_neutral_strange_onset_density"] = onset["nb"] / REVIEW_DENSITY
    mine["rkh_neutral_lowest_energy_per_baryon"] = qm.zero["mub"]
    mine["rkh_neutral_density_at_lowest_energy"] = qm.zero["nb"] / REVIEW_DENSITY
    low = QuarkMatter("rkh", strange=LOWERED_STRANGE_MASS)
    mine["rkh_strange_85_lowest_energy_per_baryon"] = low.zero["mub"]
    out["rkh_strange_85_strange_share_at_lowest_energy"] = round(low.zero["strange_share"], 4)
    out["rkh_strange_86_strange_share_at_lowest_energy"] = round(
        QuarkMatter("rkh", strange=LOWERED_STRANGE_MASS + 1.0).zero["strange_share"], 4)
    passed = 0
    for key, (printed, tolerance) in PRINTED.items():
        out["control_%s_mine" % key] = round(mine[key], 2)
        out["control_%s_printed" % key] = printed
        ok = abs(mine[key] - printed) <= tolerance
        out["control_%s_within_tolerance" % key] = ok
        passed += ok
    out["controls"], out["controls_within_tolerance"] = len(PRINTED), passed

    # ---------------- part two: the bag constant against the strange quark mass
    for name in SETS:
        for f in SCAN:
            q = matter[(name, f)].q
            out["bag_constant_%s_factor_%s" % (name, tag(f))] = round(q.bag / H3, 2)
            out["bag_constant_fourth_root_%s_factor_%s" % (name, tag(f))] = round(q.bag ** 0.25, 2)
            out["vacuum_strange_mass_%s_factor_%s" % (name, tag(f))] = round(q.vacuum[2], 1)
            out["vacuum_light_mass_%s_factor_%s" % (name, tag(f))] = round(q.vacuum[0], 1)
            out["bag_constant_light_condensates_gone_%s_factor_%s" % (name, tag(f))] = round(q.light_condensates_gone()[1] / H3, 2)
        base = matter[(name, 1.0)].q.bag ** 0.25
        out["bag_fourth_root_change_lighter_%s" % name] = round(matter[(name, 0.9)].q.bag ** 0.25 - base, 2)
        out["bag_fourth_root_change_heavier_%s" % name] = round(matter[(name, 1.1)].q.bag ** 0.25 - base, 2)

    # ---------------- part three: the highest mass
    nucleons = {name: Nucleons(name) for name in NUCLEON_SETS}
    for name, nuc in nucleons.items():
        out["mass_of_nucleons_%s" % name] = round(nuc.mass, 4)
        out["mass_of_nucleons_printed_%s" % name] = PRINTED_NUCLEONS[name]
    results = {}
    for nname, nuc in nucleons.items():
        for name in SETS:
            for f in SCAN:
                results[(nname, name, f)] = limit(nuc, matter[(name, f)])
    falls = equal = rises = 0
    for nname in NUCLEON_SETS:
        for name in SETS:
            label = "%s_%s" % (name, nname)
            for f in SCAN:
                r = results[(nname, name, f)]
                key = "%s_factor_%s" % (label, tag(f))
                out["highest_mass_" + key] = round(r["mass"], 4)
                out["kind_" + key] = r["kind"]
                for k2, digits in (("transition_potential", 1), ("transition_pressure", 2),
                                   ("transition_density_nucleons", 4), ("transition_density_quarks", 4),
                                   ("energy_density_ratio", 3), ("strange_share_at_transition", 4),
                                   ("strange_mass_at_transition", 1), ("light_mass_at_transition", 1),
                                   ("mass_at_transition", 4), ("heaviest_with_quark_core", 4),
                                   ("mass_at_top_of_quark_table", 4)):
                    if k2 in r:
                        out["%s_%s" % (k2, key)] = round(r[k2], digits)
                for k2 in ("stable_at_onset", "rising_at_top_of_quark_table", "crossings"):
                    if k2 in r:
                        out["%s_%s" % (k2, key)] = r[k2]
                if "heaviest_with_quark_core" in r:
                    out["gain_of_quark_core_" + key] = round(r["heaviest_with_quark_core"] - r["mass_at_transition"], 4)
            base = results[(nname, name, 1.0)]
            lighter = results[(nname, name, 0.9)]["mass"] - base["mass"]
            heavier = results[(nname, name, 1.1)]["mass"] - base["mass"]
            out["change_lighter_" + label] = round(lighter, 4)
            out["change_heavier_" + label] = round(heavier, 4)
            falls += lighter < -FLAT
            rises += lighter > FLAT
            equal += abs(lighter) <= FLAT
            out["reaches_measured_" + label] = base["mass"] >= MEASURED
            masses = [results[(nname, name, f)]["mass"] for f in SCAN]
            out["scan_never_falls_with_strange_mass_" + label] = all(b >= a - FLAT for a, b in zip(masses, masses[1:]))
            out["top_of_quark_table_" + label] = round(base["top_of_quark_table"], 1)
            out["potential_at_centre_of_heaviest_star_of_nucleons_" + label] = round(
                base["potential_at_centre_of_heaviest_star_of_nucleons"], 1)
    out["pairs"] = 4
    out["pairs_lighter_lowers"], out["pairs_lighter_no_change"], out["pairs_lighter_raises"] = falls, equal, rises

    # ---------------- part four: the nucleon mass moved with the strange quark mass (declared in the plan)
    moved = {(nname, 0.0): nuc for nname, nuc in nucleons.items()}

    def change(nname, name, content, f):
        key = (nname, round(content * (f - 1.0), 6))
        if key not in moved:
            moved[key] = Nucleons(nname, M_NUCLEON + content * (f - 1.0))
        r = limit(moved[key], matter[(name, f)])
        return r["mass"] - results[(nname, name, 1.0)]["mass"], r["kind"], moved[key].mass

    for which, content in STRANGE_CONTENT.items():
        counts = {"lowers": 0, "no_change": 0, "raises": 0}
        for nname in NUCLEON_SETS:
            for name in SETS:
                for f in (0.9, 1.1):
                    d, kind, alone = change(nname, name, content, f)
                    key = "%s_%s_factor_%s_strange_content_%s" % (name, nname, tag(f), which)
                    out["change_" + key] = round(d, 4)
                    out["kind_" + key] = kind
                    out["mass_of_nucleons_" + key] = round(alone, 4)
                    if f == 0.9:
                        counts["lowers" if d < -FLAT else "raises" if d > FLAT else "no_change"] += 1
        for word, n in counts.items():
            out["pairs_lighter_%s_strange_content_%s" % (word, which)] = n
        out["strange_content_%s" % which] = round(content, 1)

    # ---------------- part five: added after the planned numbers were seen (exploratory)
    # the response on a grid of values of the nucleon's strange content
    always = True
    for nname in NUCLEON_SETS:
        for name in SETS:
            label = "%s_%s" % (name, nname)
            lighter = [change(nname, name, c, 0.9)[0] for c in CONTENT_GRID]
            heavier = [change(nname, name, c, 1.1)[0] for c in CONTENT_GRID]
            for c, a, b in zip(CONTENT_GRID, lighter, heavier):
                out["change_lighter_%s_strange_content_%s" % (label, tag(c))] = round(a, 4)
                out["change_heavier_%s_strange_content_%s" % (label, tag(c))] = round(b, 4)
                always = always and min(a, b) < -FLAT
            for word, series in (("lighter", lighter), ("heavier", heavier)):
                cross = None
                for (c1, a1), (c2, a2) in zip(zip(CONTENT_GRID, series), zip(CONTENT_GRID[1:], series[1:])):
                    if (a1 < 0) != (a2 < 0):
                        cross = c1 + (c2 - c1) * a1 / (a1 - a2)
                        break
                out["strange_content_where_%s_changes_sign_%s" % (word, label)] = None if cross is None else round(cross, 1)
    out["some_change_lowers_at_every_strange_content"] = always
    # the same run at the two lattice averages of the strange content
    for which, content in STRANGE_CONTENT_AVERAGES.items():
        counts = {"lowers": 0, "no_change": 0, "raises": 0}
        for nname in NUCLEON_SETS:
            for name in SETS:
                for f, word in ((0.9, "lighter"), (1.1, "heavier")):
                    d = change(nname, name, content, f)[0]
                    out["change_%s_%s_%s_strange_content_average_%s" % (word, name, nname, which)] = round(d, 4)
                    if f == 0.9:
                        counts["lowers" if d < -FLAT else "raises" if d > FLAT else "no_change"] += 1
        for word, n in counts.items():
            out["pairs_lighter_%s_strange_content_average_%s" % (word, which)] = n
        out["strange_content_average_%s" % which] = content
    # two further printed cases with a very light strange quark
    for label, (strange, light) in FURTHER_CASES.items():
        case = QuarkMatter("rkh", strange=strange, light=light)
        out["rkh_%s_lowest_energy_per_baryon" % label] = round(case.zero["mub"], 1)
        out["rkh_%s_strange_share_at_lowest_energy" % label] = round(case.zero["strange_share"], 3)
    out["further_printed_lowest_energy_per_baryon"] = FURTHER_PRINTED_ENERGY
    # how the model's own light quark mass in vacuum answers to the strange quark mass, times three
    for name in SETS:
        up, down = matter[(name, 1.1)].q.vacuum[0], matter[(name, 0.9)].q.vacuum[0]
        out["three_light_quark_masses_response_%s" % name] = round(3 * (up - down) / 0.2, 1)
    # what moves the transition: the pressure of quark matter at the baryon chemical potential of the
    # transition, for a strange quark one tenth lighter, set beside the change of the two vacuum terms
    for name in SETS:
        q_base, q_light = matter[(name, 1.0)].q, matter[(name, 0.9)].q
        out["bag_constant_change_lighter_%s" % name] = round((q_light.bag - q_base.bag) / H3, 2)
        out["bag_constant_light_condensates_gone_change_lighter_%s" % name] = round(
            (q_light.light_condensates_gone()[1] - q_base.light_condensates_gone()[1]) / H3, 2)
        for nname in NUCLEON_SETS:
            base = results[(nname, name, 1.0)]
            gain = matter[(name, 0.9)].pressure(base["transition_potential"]) - base["transition_pressure"]
            out["quark_pressure_change_lighter_at_transition_%s_%s" % (name, nname)] = round(gain, 2)
            out["transition_potential_change_lighter_%s_%s" % (name, nname)] = round(
                results[(nname, name, 0.9)]["transition_potential"] - base["transition_potential"], 1)
    # the second solution with heavy quarks: its highest pressure against the pressure of nucleons there
    for name in SETS:
        heavy = matter[(name, 1.0)].heavy_branch()
        if heavy is not None:
            out["heavy_quark_branch_highest_pressure_%s" % name] = round(heavy["p"], 3)
            out["heavy_quark_branch_ends_at_%s" % name] = round(heavy["mub"], 1)
            out["nucleon_pressure_there_%s" % name] = round(min(n.pressure(heavy["mub"]) for n in nucleons.values()), 2)
    # numerical checks on the twelve planned masses: half the table spacing, and a finer star integration
    worst_table = worst_star = 0.0
    for name in SETS:
        for f in FACTORS:
            fine_table = QuarkMatter(name, f, spacing=MU_STEP / 2)
            for nname, nuc in nucleons.items():
                base = results[(nname, name, f)]["mass"]
                worst_table = max(worst_table, abs(limit(nuc, fine_table)["mass"] - base))
                worst_star = max(worst_star, abs(limit(nuc, matter[(name, f)], fine=0.5)["mass"] - base))
    out["largest_shift_with_half_the_table_spacing"] = round(worst_table, 5)
    # the slope of the quark pressure against the baryon chemical potential must give back the baryon density
    worst_slope = 0.0
    for name in SETS:
        for f in FACTORS:
            rows = matter[(name, f)].rows
            for lower, here, upper in zip(rows, rows[1:], rows[2:]):
                slope = (upper["p"] - lower["p"]) / (upper["mub"] - lower["mub"])
                worst_slope = max(worst_slope, abs(slope / here["nb"] - 1.0))
    out["largest_mismatch_of_pressure_slope_and_density"] = round(worst_slope, 5)
    out["largest_shift_with_finer_star_integration"] = round(worst_star, 5)
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
