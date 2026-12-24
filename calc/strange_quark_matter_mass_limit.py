"""The strange quark mass and the highest mass of a compact star when the dense phase is quark matter.

The four earlier calculations of this ledger on the strange quark mass use models of
hadrons: kaons or hyperons enter continuously and the strange quark mass enters only
through rules this project added. A critic pointed out that such models cannot show a
sudden change, and that a change of phase to quark matter could.

Here the dense phase is quark matter in the bag model, where the strange quark mass
is a parameter of the model itself. Two published forms are used. The first is the
plain bag model as written out by Madsen (1999): free up, down and strange quarks and
electrons, with a bag constant. The second is the form of Weissenborn, Sagert,
Pagliara, Hempel and Schaffner-Bielich (2011), which adds one number, a4, for the
effect of the strong interaction on the quarks. With a4 = 1 it is the plain model.

The low-density phase is matter of neutrons, protons, electrons and muons in the
mean field model with two of the published sets of nucleon couplings used in the
calculation with hyperons. It holds no strange particles. The two phases are joined
by a Maxwell construction: the phase with the higher pressure at a given baryon
chemical potential is the one present. The star's highest mass is the highest over
all central pressures.

Part one rebuilds printed numbers of the two papers: energies per baryon of quark
matter at zero pressure, and masses and radii of quark stars.

Part two holds the bag constant and a4 fixed, for a list of cases, and varies the
strange quark mass from 0 to 300 MeV. For each case it reports the highest mass as a
function of the strange quark mass, the lowest point of that function, what a strange
quark 10 percent lighter or heavier does at 100 and at 150 MeV, and whether the
function has a jump.

Part three asks where a world would have to sit for neither change of the strange
quark mass to lower the highest mass. For a given a4 and a given present strange
quark mass it finds the bag constant at which a strange quark 10 percent lighter and
one 10 percent heavier give the same highest mass, and reports the highest mass
there. This is the lowest point of part two, placed at the present strange quark mass.
It also reports how wide that lowest point is, whether its heaviest star lies on a
branch of stars cut off from the stars of nucleons, and what the end of the branch of
nucleon stars does when the strange quark mass changes.

Part four changes the strange quark mass in a rival way, taken from Alford, Braby,
Paris and Reddy (2005): the density at which the nucleons give way is held fixed and
the bag constant is retuned. Parts two and three hold the bag constant fixed.

Part five finds the bag constant above which the heaviest star holds no quark matter,
so that the strange quark mass does nothing.

Standard library only. No input, no clock, no randomness. Prints one JSON object.
"""
import bisect
import json
import math

# ---- r-madsen-bag-model-strange-matter: printed numbers of the plain bag model, all at a bag constant
# with B^(1/4) = 145 MeV. Energy per baryon in MeV of quark matter at zero pressure: two flavours and
# three massless flavours (its equations 1 and 2), and the bulk term of its equations 51 to 57 for a
# strange quark mass in MeV, which takes equal chemical potentials for the three flavours and no electrons.
PRINTED_TWO_FLAVOUR, PRINTED_THREE_FLAVOUR = 934.0, 829.0
PRINTED_BULK = {0: 829.0, 50: 835.0, 150: 874.0, 200: 896.0, 250: 911.0, 300: 917.0, 350: 917.0}
# B^(1/4) in MeV below which massless three-flavour matter is absolutely stable relative to iron, and
# metastable relative to a neutron gas
PRINTED_STABLE_AGAINST_IRON, PRINTED_STABLE_AGAINST_NEUTRONS = 162.8, 164.4
# ---- r-madsen-strange-star-mass: equations 76, 77, 79 and 80 of the same review for a star of massless
# quarks at B^(1/4) = 145 MeV: highest mass in solar masses, its radius in km, its central density and
# the surface density in g per cubic cm
PRINTED_STAR = {"mass": 2.006, "radius": 10.94, "central_density": 1.97e15, "surface_density": 4.102e14}

# ---- r-weissenborn-quark-stars-a4: the strange quark mass of that paper in MeV, the two energies per
# baryon it uses as conditions (three-flavour matter bound at least as strongly as iron: at most 930 MeV;
# two-flavour matter not bound more strongly than nuclei: at least 934 MeV), and three printed stars:
# a4 and B^(1/4) in MeV, then the highest mass and, where printed, the radius of that star
MS_2011 = 100.0
E_IRON, E_TWO_FLAVOUR_FLOOR = 930.0, 934.0
PRINTED_CROSSING = (0.247, 102.24, 3.36, 19.0)      # where its two-flavour and three-flavour lines cross
PRINTED_KEPLER_CORNER = (0.53, 123.7, 2.54)         # on its two-flavour line
PRINTED_PLAIN_ON_TWO_FLAVOUR_LINE = 1.92            # a4 = 1, B on the two-flavour line

# ---- r-knorren-hyperon-model-inputs: nucleon coupling constants of two published sets (coupling over
# meson mass for the scalar meson, the omega and the rho, in fm, and the two scalar self-couplings b and c),
# the nucleon mass in MeV and the saturation density per cubic fm
SETS = {"gm1": (3.434, 2.674, 2.100, 0.002947, -0.001070),
        "gm3": (3.151, 2.195, 2.189, 0.008659, -0.002421)}
M_NUCLEON = 939.0
SATURATION = 0.153
# ---- r-knorren-hyperon-benchmarks: the highest mass it prints for stars of nucleons with each set
PRINTED_NUCLEONS = {"gm1": 2.346, "gm3": 2.005}

# ---- r-romani-2025-mass-bound: the mass of PSR J1614-2230 from radio timing, in solar masses, as
# calc/pulsar_mass_limits.py carries it. A highest mass "reaches" it when it is not below it.
MEASURED = 1.937
# ---- r-psr-j0740-mass: the mass of PSR J0740+6620 and its uncertainty, in solar masses
MEASURED_HEAVIER = (2.08, 0.07)

# ---- not given in the papers: standard values
HBARC = 197.327                     # MeV fm
M_MUON = 105.66                     # MeV
MEVFM3_TO_KM2 = 1.32383e-6          # G/c^4 times 1 MeV per cubic fm, in km^-2
MEVFM3_TO_GCM3 = 1.78266e12         # 1 MeV per cubic fm over c^2, in g per cubic cm
MSUN_KM = 1.4766

# ---- this script's choices
# Part two. The cases: nucleon set, a4, B^(1/4) in MeV. For each a4 the lowest B is just above the value at
# which two-flavour matter would be bound more strongly than nuclei.
CASES = (("gm1", 1.0, 145.0), ("gm1", 1.0, 160.0), ("gm1", 1.0, 175.0), ("gm1", 1.0, 190.0), ("gm1", 1.0, 210.0),
         ("gm1", 0.6, 128.0), ("gm1", 0.6, 135.0), ("gm1", 0.6, 145.0), ("gm1", 0.6, 155.0), ("gm1", 0.6, 175.0),
         ("gm3", 1.0, 175.0), ("gm3", 0.6, 145.0))
MS_GRID = tuple(25.0 * i for i in range(13))          # strange quark mass in MeV: 0 to 300
MS_PRESENT = (100.0, 150.0)                           # the two values taken for the present strange quark mass
CHANGE = 0.1                                          # the strange quark made lighter or heavier by this share
# Part three. Nucleon set, present strange quark mass, form of the a4 term, and the values of a4.
# "printed" is equation 1 of the 2011 paper. "scaled" is a variant of this script in which a4 multiplies the
# free terms of each quark flavour. The two agree for massless quarks with equal chemical potentials. The
# variant is there because the printed term is written for three massless flavours.
FLOORS = (("gm1", 100.0, "printed", (1.0, 0.9, 0.8, 0.7, 0.6, 0.5)),
          ("gm1", 150.0, "printed", (1.0, 0.8, 0.7, 0.6, 0.5)),
          ("gm3", 100.0, "printed", (1.0, 0.8, 0.6)),
          ("gm1", 100.0, "scaled", (0.8, 0.6)))
BAG_STEP, BAG_ITERATIONS = 8.0, 6   # MeV: the search for the bag constant goes up in these steps, then refines
OFF_LINE = 0.01                     # part three repeats the two changes with B^(1/4) this share below and above
BRANCH_GRID = 12                    # central pressures tried between the transition and the heaviest star
# Part four. r-alford-hybrid-fixed-transition-density: that paper holds the density of the nuclear matter at
# the transition fixed, at 2 and at 3 saturation densities, and retunes the bag constant. Its values of a4
# include 1 and 0.7. Its nuclear matter is another one, so none of its numbers is compared with this part.
RIVAL_SETS = ("gm1", "gm3")
RIVAL_A4 = (1.0, 0.7)
RIVAL_DENSITIES = (2.0, 3.0)        # in saturation densities of the nucleon set
RIVAL_MS = (50.0, 100.0, 150.0, 200.0, 250.0, 300.0)
# Part five. The values of a4 for which the bag constant without quark matter in the heaviest star is found.
NO_QUARK_A4 = (1.0, 0.6)
DENSITIES = [0.02 * (12.0 / 0.02) ** (i / 219) for i in range(220)]   # nucleon phase, in saturation densities
P_HIGHEST = 2500.0                  # MeV per cubic fm: highest central pressure tried
FLAT = 5e-5                         # solar masses: a change smaller than this counts as none
STEP_FRACTION, STEP_LONGEST, STOP_FRACTION = 0.04, 0.06, 1e-6     # the star integration
GOLD = 0.6180339887498949

PI2 = math.pi ** 2
H3 = HBARC ** 3
N0 = SATURATION * H3                # MeV^3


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

def flavour(mu, m):
    """Pressure and number density of one quark flavour, three colours and two spins, at chemical potential mu."""
    if mu <= m:
        return 0.0, 0.0
    f = fermi(math.sqrt(mu * mu - m * m), m)
    return 3 * f[1], 3 * f[3]


def quark(mub, ms, b4, a4=1.0, flavours=3, electrons=True, neutral=True, scaled=False):
    """Quark matter in equilibrium under the weak interaction at baryon chemical potential mub, in MeV.
    b4 is B^(1/4) in MeV. With `neutral` the electron chemical potential is the one at which the charges
    cancel. Without it the flavours have equal chemical potentials, as in Madsen's bulk term.
    For three flavours the a4 term is the one of the 2011 paper's equation 1, unless `scaled`. For two
    flavours, and for three with `scaled`, a4 multiplies the free terms of each flavour. For two flavours
    that is the form that gives back the paper's printed two-flavour line.
    Returns pressure and energy density in MeV^4, baryon density in MeV^3, the electron chemical potential
    and the strange quarks per baryon."""
    each = a4 if (scaled or flavours == 2) else 1.0

    def state(mue):
        muu = (mub - 2 * mue) / 3.0
        pu, nu = flavour(muu, 0.0)
        pd, nd = flavour(muu + mue, 0.0)
        ps, ns = flavour(muu + mue, ms) if flavours == 3 else (0.0, 0.0)
        ne = mue ** 3 / (3 * PI2) if electrons else 0.0
        pe = mue ** 4 / (12 * PI2) if electrons else 0.0
        return each * (2 * nu - nd - ns) / 3.0 - ne, pu + pd + ps, pe, nu + nd + ns, ns

    mue = 0.0
    if neutral and state(0.0)[0] > 0.0:
        lo, hi = 0.0, mub / 2.0
        for _ in range(44):
            mue = 0.5 * (lo + hi)
            if state(mue)[0] > 0.0:
                lo = mue
            else:
                hi = mue
        mue = 0.5 * (lo + hi)
    charge, pq, pe, nq, ns = state(mue)
    p = each * pq + pe - b4 ** 4
    nb = each * nq / 3.0
    if each == 1.0:
        mu = mub / 3.0
        p -= (1.0 - a4) * 3 * mu ** 4 / (4 * PI2)
        nb -= (1.0 - a4) * mu ** 3 / PI2
    return p, mub * nb - p, nb, mue, each * ns / 3.0 / nb if nb > 0 else 0.0


def energy_per_baryon(ms, b4, a4=1.0, **options):
    """Energy per baryon of quark matter at zero pressure, in MeV. It equals the baryon chemical potential there."""
    lo, hi = 300.0, 3000.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if quark(mid, ms, b4, a4, **options)[0] > 0.0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def bag_at_energy(target, ms, a4, flavours):
    """B^(1/4) at which quark matter at zero pressure has the given energy per baryon."""
    lo, hi = 60.0, 260.0
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        if energy_per_baryon(ms, mid, a4, flavours=flavours) > target:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def quark_branch(ms, b4, a4, mu_from, scaled=False, mu_to=None, points=56):
    """Quark matter from chemical potential mu_from up to mu_to, or up to the highest pressure: lists of
    energy density and pressure in MeV per cubic fm."""
    mu_hi = mu_from if mu_to is None else mu_to
    while mu_to is None and quark(mu_hi, ms, b4, a4, scaled=scaled)[0] / H3 < P_HIGHEST:
        mu_hi *= 1.06
    es, ps = [], []
    for i in range(points):
        mub = mu_from + (mu_hi - mu_from) * (i / (points - 1)) ** 2.2
        p, e, nb, mue, y = quark(mub, ms, b4, a4, scaled=scaled)
        es.append(e / H3)
        ps.append(p / H3)
    return es, ps


# ------------------------------------------------------------------ matter of nucleons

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


def leptons(mu):
    """Number density, pressure and energy density of electrons and muons at chemical potential mu."""
    n, p, e = mu ** 3 / (3 * PI2), mu ** 4 / (12 * PI2), mu ** 4 / (4 * PI2)
    if abs(mu) > M_MUON:
        f = fermi(math.sqrt(mu * mu - M_MUON ** 2), M_MUON)
        n, p, e = n + math.copysign(f[3], mu), p + f[1], e + f[0]
    return n, p, e


def nucleon_table(name):
    """Neutral matter of neutrons, protons, electrons and muons in equilibrium, in the mean field model with a
    scalar meson, the omega and the rho. The unknowns of a state are the neutron and electron chemical
    potentials and the potentials x (scalar), v (omega) and rr (rho), in MeV. Returns rows of neutron
    chemical potential in MeV, pressure and energy density in MeV per cubic fm, and density over saturation."""
    gs, gw, gr, b, c = SETS[name]
    a = (HBARC / gs) ** 2
    bm = b * M_NUCLEON
    gom, grho = (gw / HBARC) ** 2, (gr / HBARC) ** 2

    def sums(mun, mue, x, v, rr):
        rs = nv = nr = q = ekin = pkin = 0.0
        for ch, t3 in ((0, -0.5), (1, 0.5)):
            ms = M_NUCLEON - x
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
    guess = [M_NUCLEON + 1.0, 40.0, 8.0, 5.0, -3.0]
    for u in DENSITIES:
        def fun(z):
            rs, nv, nr, q, ekin, pkin = sums(*z)
            return [(a * z[2] + bm * z[2] ** 2 + c * z[2] ** 3 - rs) / N0, (z[3] - gom * nv) / 100.0,
                    (z[4] - grho * nr) / 100.0, (q - leptons(z[1])[0]) / N0, (nv - u * N0) / N0]
        z = newton(fun, guess, [50.0, 50.0, 50.0, 50.0, 30.0])
        if z is None or (M_NUCLEON - z[2]) / M_NUCLEON < 0.02:
            break
        guess = z
        mun, mue, x, v, rr = z
        rs, nv, nr, q, ekin, pkin = sums(*z)
        nl, pl, el = leptons(mue)
        potential = 0.5 * a * x * x + bm * x ** 3 / 3 + c * x ** 4 / 4
        vector = 0.5 * v * v / gom + 0.5 * rr * rr / grho
        p = vector - potential + pkin + pl
        e = potential + vector + ekin + el
        rows.append((mun, p / H3, e / H3, u, abs(e / (mun * nv - p) - 1.0)))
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

    def density(self, p):
        return self.layers[self.layer(p)][0].density(p)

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
                    # one correction to land on the floor of this layer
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

    def __init__(self, name):
        self.rows = nucleon_table(name)
        self.mus = [r[0] for r in self.rows]
        self.table = Table([r[2] for r in self.rows], [r[1] for r in self.rows], "nucleons")
        self.star = Star([(self.table, 0.0, math.inf)])
        self.mass, self.radius, self.pc = self.star.highest(8.0, self.rows[-1][1], grid=24, steps=14)

    def pressure(self, mu):
        j = min(max(bisect.bisect_right(self.mus, mu), 1), len(self.mus) - 1)
        t = (mu - self.mus[j - 1]) / (self.mus[j] - self.mus[j - 1])
        return self.rows[j - 1][1] + t * (self.rows[j][1] - self.rows[j - 1][1])

    def baryon_density(self, p):
        """Baryon density per cubic fm of the nucleon phase at pressure p."""
        j = min(max(bisect.bisect_right(self.table.p, p), 1), len(self.rows) - 1)
        t = (p - self.rows[j - 1][1]) / (self.rows[j][1] - self.rows[j - 1][1])
        return SATURATION * (self.rows[j - 1][3] + t * (self.rows[j][3] - self.rows[j - 1][3]))


def limit(nuc, ms, b4, a4, scaled=False):
    """The highest mass of a star built by the Maxwell construction: at every chemical potential the phase
    with the higher pressure is the one present. The two pressures may cross more than once, so the star
    is built of layers that alternate between the two phases.
    Kinds: "quark star" when the whole star, or all of it outside some inner layer, is quark matter from
    the surface; "nucleons" when no star with quark matter is as heavy as the heaviest star of nucleons;
    "nucleon star at the transition" when the heaviest star is the star of nucleons whose centre has just
    reached the first transition; "quark core" when the heaviest star has its centre in the first layer of
    quark matter above the nucleons; "layered" when its centre lies in a layer further in."""
    def excess(mu):
        return quark(mu, ms, b4, a4, scaled=scaled)[0] / H3 - nuc.pressure(mu)

    mus = nuc.mus
    sign = excess(mus[0]) > 0.0
    quark_first, cuts = sign, []
    for i in range(4, len(mus), 4):
        s = excess(mus[i]) > 0.0
        if s != sign:
            lo, hi = mus[i - 4], mus[i]
            for _ in range(34):
                mid = 0.5 * (lo + hi)
                if (excess(mid) > 0.0) == s:
                    hi = mid
                else:
                    lo = mid
            cuts.append(0.5 * (lo + hi))
            sign = s
    layers, is_quark, edges = [], quark_first, [None] + cuts + [None]
    for a, b in zip(edges, edges[1:]):
        p_lo = 0.0 if a is None else nuc.pressure(a)
        p_hi = math.inf if b is None else nuc.pressure(b)
        table = nuc.table
        if is_quark:
            mu_from = energy_per_baryon(ms, b4, a4, scaled=scaled) * (1 + 1e-7) if a is None else a
            es, ps = quark_branch(ms, b4, a4, mu_from, scaled, b)
            if a is not None:
                ps[0] = p_lo
            if b is not None:
                ps[-1] = p_hi
            table = Table(es, ps, "quark")
        layers.append((table, p_lo, p_hi, is_quark))
        is_quark = not is_quark
    star = Star([layer[:3] for layer in layers])
    out = {"crossings": len(cuts)}
    best, where, best_pc, best_bottom = 0.0, 0, 0.0, 0.0
    for i, (table, p_lo, p_hi, is_quark) in enumerate(layers):
        if i == 0 and not is_quark:
            # stars of nucleons alone: their mass rises with central pressure up to the heaviest of them
            beyond = p_hi >= nuc.pc
            mass = nuc.mass if beyond else star.mass(p_hi)[0]
            pc, bottom = (nuc.pc if beyond else p_hi), 0.0
            out["mass_without_quark_matter"] = mass
        else:
            bottom, top = max(p_lo * 1.001, 2.0), min(p_hi, P_HIGHEST if is_quark else nuc.rows[-1][1])
            if bottom >= top:
                continue
            mass, _, pc = star.highest(bottom, top)
        if mass > best + (1e-4 if i > 0 else 0.0):
            best, where, best_pc, best_bottom = mass, i, pc, bottom
    out["mass"] = best
    out["star"], out["pc"], out["bottom"] = star, best_pc, best_bottom
    if quark_first:
        out["kind"] = "quark star" if where == 0 else "layered"
    else:
        if cuts:
            out["p_transition"] = layers[0][2]
            out["density_jump"] = layers[1][0].e[0] / nuc.table.density(layers[0][2])
        if where == 0:
            out["kind"] = "nucleons" if not cuts or layers[0][2] >= nuc.pc else "nucleon star at the transition"
        else:
            out["kind"] = "quark core" if where == 1 else "layered"
            out["beyond_heaviest_star_of_nucleons"] = layers[0][2] >= nuc.pc
    return out


def bag_for_transition(nuc, ms, a4, u):
    """B^(1/4) at which quark matter and the matter of nucleons have equal pressure where the matter of
    nucleons has the density u, in saturation densities. At a given chemical potential the pressure of quark
    matter is a function of the strange quark mass and a4, less the bag constant, so the bag constant follows
    without a search. None if it would be negative."""
    us = [r[3] for r in nuc.rows]
    j = min(max(bisect.bisect_right(us, u), 1), len(us) - 1)
    t = (u - us[j - 1]) / (us[j] - us[j - 1])
    mu = nuc.mus[j - 1] + t * (nuc.mus[j] - nuc.mus[j - 1])
    bag = quark(mu, ms, 0.0, a4)[0] - nuc.pressure(mu) * H3
    return bag ** 0.25 if bag > 0.0 else None


def floor_at(nuc, a4, ms0, scaled):
    """The bag constant at which a strange quark lighter by CHANGE and one heavier by CHANGE give the same
    highest mass, searched upward from the lowest bag constant allowed. Returns B^(1/4), that lowest value
    and the number of runs, or None if the search finds no such bag constant."""
    runs = [0]

    def tilt(b4):
        runs[0] += 2
        return (limit(nuc, (1 + CHANGE) * ms0, b4, a4, scaled)["mass"]
                - limit(nuc, (1 - CHANGE) * ms0, b4, a4, scaled)["mass"])

    lowest = bag_at_energy(E_TWO_FLAVOUR_FLOOR, 0.0, a4, 2)
    lo, flo = lowest + 0.5, tilt(lowest + 0.5)
    if flo >= 0.0:
        return None
    while True:
        hi = lo + BAG_STEP
        fhi = tilt(hi)
        if fhi >= 0.0:
            break
        lo, flo = hi, fhi
        if hi > lowest + 90.0:
            return None
    side = 0
    for _ in range(BAG_ITERATIONS):
        if fhi - flo < 1e-9:
            break
        mid = (lo * fhi - hi * flo) / (fhi - flo)
        fm = tilt(mid)
        if fm < 0.0:
            lo, flo = mid, fm
            if side == -1:
                fhi *= 0.5
            side = -1
        else:
            hi, fhi = mid, fm
            if side == 1:
                flo *= 0.5
            side = 1
    return (lo * fhi - hi * flo) / (fhi - flo) if fhi - flo >= 1e-9 else 0.5 * (lo + hi), lowest, runs[0]


def tag(x):
    return ("%g" % x).replace(".", "p")


def main():
    out = {}
    gaps = []

    def beside(key, mine, printed, digits=3):
        out[key] = round(mine, digits)
        out[key + "_printed"] = printed
        gaps.append(mine / printed - 1.0)

    def quark_star(ms, b4, a4):
        es, ps = quark_branch(ms, b4, a4, energy_per_baryon(ms, b4, a4) * (1 + 1e-7))
        star = Star([(Table(es, ps, "quark"), 0.0, math.inf)])
        return star, es[0], star.highest(2.0, P_HIGHEST, grid=24, steps=14)

    # ---- part one: the plain bag model against Madsen's printed numbers
    beside("energy_two_flavour_no_electrons", energy_per_baryon(0.0, 145.0, flavours=2, electrons=False), PRINTED_TWO_FLAVOUR, 1)
    beside("energy_three_flavour_massless", energy_per_baryon(0.0, 145.0), PRINTED_THREE_FLAVOUR, 1)
    for ms, printed in sorted(PRINTED_BULK.items()):
        beside("energy_bulk_ms_%d" % ms, energy_per_baryon(float(ms), 145.0, neutral=False, electrons=False), printed, 1)
        out["energy_neutral_ms_%d" % ms] = round(energy_per_baryon(float(ms), 145.0), 1)
    beside("bag_stable_against_iron", bag_at_energy(E_IRON, 0.0, 1.0, 3), PRINTED_STABLE_AGAINST_IRON, 1)
    beside("bag_stable_against_neutrons", bag_at_energy(939.57, 0.0, 1.0, 3), PRINTED_STABLE_AGAINST_NEUTRONS, 1)
    star, surface, (mass, radius, pc) = quark_star(0.0, 145.0, 1.0)
    beside("massless_quark_star_mass", mass, PRINTED_STAR["mass"])
    beside("massless_quark_star_radius", radius, PRINTED_STAR["radius"], 2)
    beside("massless_quark_star_central_density_1e15", star.density(pc) * MEVFM3_TO_GCM3 / 1e15, PRINTED_STAR["central_density"] / 1e15)
    beside("massless_quark_star_surface_density_1e14", surface * MEVFM3_TO_GCM3 / 1e14, PRINTED_STAR["surface_density"] / 1e14)
    out["massless_quark_star_mass_finer_steps"] = round(star.highest(2.0, P_HIGHEST, grid=24, steps=14, fine=0.4)[0], 4)

    # ---- part one: the model with a4 against the 2011 paper's printed numbers
    a4, b4, printed_mass, printed_radius = PRINTED_CROSSING
    beside("crossing_energy_two_flavour", energy_per_baryon(MS_2011, b4, a4, flavours=2), E_TWO_FLAVOUR_FLOOR, 1)
    beside("crossing_energy_three_flavour", energy_per_baryon(MS_2011, b4, a4), E_IRON, 1)
    star, surface, (mass, radius, pc) = quark_star(MS_2011, b4, a4)
    beside("crossing_star_mass", mass, printed_mass)
    beside("crossing_star_radius", radius, printed_radius, 1)
    a4, b4, printed_mass = PRINTED_KEPLER_CORNER
    beside("corner_energy_two_flavour", energy_per_baryon(MS_2011, b4, a4, flavours=2), E_TWO_FLAVOUR_FLOOR, 1)
    beside("corner_star_mass", quark_star(MS_2011, b4, a4)[2][0], printed_mass)
    plain_lowest = bag_at_energy(E_TWO_FLAVOUR_FLOOR, 0.0, 1.0, 2)
    beside("plain_star_mass_on_two_flavour_line", quark_star(MS_2011, plain_lowest, 1.0)[2][0], PRINTED_PLAIN_ON_TWO_FLAVOUR_LINE)
    out["printed_numbers_compared"] = len(gaps)
    out["rebuilt_over_printed_smallest"] = round(min(gaps) + 1.0, 4)
    out["rebuilt_over_printed_largest"] = round(max(gaps) + 1.0, 4)

    # ---- the nucleon phase
    nucleons = {}
    for name in sorted(SETS):
        nucleons[name] = nuc = Nucleons(name)
        out["nucleons_mass_%s" % name] = round(nuc.mass, 4)
        out["nucleons_mass_printed_%s" % name] = PRINTED_NUCLEONS[name]
        out["nucleons_central_pressure_%s" % name] = round(nuc.pc, 1)
        out["nucleons_table_start_chemical_potential_%s" % name] = round(nuc.mus[0], 2)
        out["nucleons_energy_identity_dev_%s" % name] = float("%.2g" % max(r[4] for r in nuc.rows))

    # ---- self-test of the quark phase: the slope of pressure against chemical potential is the baryon density
    worst = 0.0
    for ms, b4, a4, options in ((100.0, 145.0, 1.0, {}), (150.0, 135.0, 0.6, {}), (250.0, 160.0, 0.7, {}),
                                (150.0, 135.0, 0.6, {"scaled": True}), (0.0, 128.0, 0.6, {"flavours": 2})):
        for mub in (1000.0, 1300.0, 1700.0):
            d = (quark(mub + 0.01, ms, b4, a4, **options)[0] - quark(mub - 0.01, ms, b4, a4, **options)[0]) / 0.02
            worst = max(worst, abs(d / quark(mub, ms, b4, a4, **options)[2] - 1.0))
    out["quark_density_identity_dev"] = float("%.2g" % worst)

    # ---- part two: the cases
    memo = {}

    def do(case, ms):
        key = (case, round(ms, 6))
        if key not in memo:
            memo[key] = limit(nucleons[case[0]], ms, case[2], case[1])
        return memo[key]

    by_kind = {}
    floors_inside = floors_reaching = floors_among_quark_stars = 0
    falls = rises = flat = 0
    largest_fall = largest_rise = steepest = 0.0
    for case in CASES:
        name, a4, b4 = case
        label = "%s_a4_%s_b_%s" % (name, tag(a4), tag(b4))
        out["energy_three_flavour_ms_100_" + label] = round(energy_per_baryon(100.0, b4, a4), 1)
        curve = [do(case, ms) for ms in MS_GRID]
        for ms, r in zip(MS_GRID, curve):
            out["limit_%s_ms_%d" % (label, ms)] = round(r["mass"], 4)
            out["kind_%s_ms_%d" % (label, ms)] = r["kind"]
            if "p_transition" in r:
                out["transition_pressure_%s_ms_%d" % (label, ms)] = round(r["p_transition"], 2)
        # the lowest point of the curve, refined between the neighbours of the lowest grid point
        i = min(range(len(MS_GRID)), key=lambda j: curve[j]["mass"])
        golden(lambda ms: -do(case, ms)["mass"], MS_GRID[max(i - 1, 0)], MS_GRID[min(i + 1, len(MS_GRID) - 1)], 8)
        where = min((k[1] for k in memo if k[0] == case), key=lambda ms: (memo[(case, ms)]["mass"], ms))
        floor = memo[(case, where)]
        inside = 2.0 < where < MS_GRID[-1] - 2.0
        # a lowest point inside the range can also lie among quark stars: at a large strange quark mass the
        # strange quarks leave the matter and the star goes back towards the star of massless quarks
        all_quark = all(r["kind"] == "quark star" for r in curve)
        out["quark_star_throughout_%s" % label] = all_quark
        floors_among_quark_stars += inside and all_quark
        out["floor_%s" % label] = round(floor["mass"], 4)
        out["floor_strange_quark_mass_%s" % label] = round(where, 1)
        out["floor_inside_range_%s" % label] = inside
        out["floor_kind_%s" % label] = floor["kind"]
        if inside:
            floors_inside += 1
            floors_reaching += floor["mass"] >= MEASURED
            out["floor_change_lighter_%s" % label] = round(do(case, (1 - CHANGE) * where)["mass"] - floor["mass"], 4)
            out["floor_change_heavier_%s" % label] = round(do(case, (1 + CHANGE) * where)["mass"] - floor["mass"], 4)
        # a strange quark lighter or heavier at the two present values
        for ms in MS_PRESENT:
            base = do(case, ms)
            lighter = do(case, (1 - CHANGE) * ms)["mass"] - base["mass"]
            heavier = do(case, (1 + CHANGE) * ms)["mass"] - base["mass"]
            out["change_lighter_%s_ms_%d" % (label, ms)] = round(lighter, 4)
            out["change_heavier_%s_ms_%d" % (label, ms)] = round(heavier, 4)
            word = "none" if abs(lighter) < FLAT else ("falls" if lighter < 0 else "rises")
            falls, rises, flat = falls + (word == "falls"), rises + (word == "rises"), flat + (word == "none")
            largest_fall, largest_rise = min(largest_fall, lighter), max(largest_rise, lighter)
            counts = by_kind.setdefault(base["kind"], {"falls": 0, "rises": 0, "none": 0})
            counts[word] += 1
        # slide or switch: halve the interval of the grid with the largest change seven times, keeping the
        # half with the larger change. A jump would keep its size. A slope shrinks with the interval.
        j = max(range(len(MS_GRID) - 1), key=lambda q: abs(curve[q + 1]["mass"] - curve[q]["mass"]))
        lo, hi = MS_GRID[j], MS_GRID[j + 1]
        out["largest_change_over_25_mev_%s" % label] = round(abs(curve[j + 1]["mass"] - curve[j]["mass"]), 4)
        for _ in range(7):
            mid = 0.5 * (lo + hi)
            ml, mm, mh = do(case, lo)["mass"], do(case, mid)["mass"], do(case, hi)["mass"]
            if abs(mm - ml) > abs(mh - mm):
                hi = mid
            else:
                lo = mid
        last = abs(do(case, hi)["mass"] - do(case, lo)["mass"])
        out["largest_change_over_0p2_mev_%s" % label] = round(last, 5)
        steepest = max(steepest, last)

    out["cases"] = len(CASES)
    out["points_tried"] = len(CASES) * len(MS_PRESENT)
    out["falls_when_lighter_points"] = falls
    out["rises_when_lighter_points"] = rises
    out["no_change_when_lighter_points"] = flat
    out["largest_fall_when_lighter"] = round(largest_fall, 4)
    out["largest_rise_when_lighter"] = round(largest_rise, 4)
    for kind in ("quark star", "quark core", "nucleon star at the transition", "nucleons", "layered"):
        counts = by_kind.get(kind, {"falls": 0, "rises": 0, "none": 0})
        for word in ("falls", "rises", "none"):
            out["%s_when_lighter_%s" % (word, kind.replace(" ", "_"))] = counts[word]
    out["cases_with_floor_inside_range"] = floors_inside
    out["cases_with_floor_inside_range_among_quark_stars"] = floors_among_quark_stars
    out["floors_inside_range_reaching_measured"] = floors_reaching
    out["largest_change_over_0p2_mev"] = round(steepest, 5)
    out["runs_part_two"] = len(memo)
    out["runs_with_several_crossings_part_two"] = sum(1 for r in memo.values() if r["crossings"] > 1)
    out["runs_layered_part_two"] = sum(1 for r in memo.values() if r["kind"] == "layered")
    out["runs_with_quark_core_beyond_heaviest_star_of_nucleons_part_two"] = sum(
        1 for r in memo.values() if r.get("beyond_heaviest_star_of_nucleons"))

    # ---- part three: the bag constant at which the lowest point sits at the present strange quark mass
    runs = several = found = reaching = cut_off = traced = 0
    for name, ms0, form, values in FLOORS:
        nuc, scaled = nucleons[name], form == "scaled"
        heights = []
        for a4 in values:
            label = "%s_%s_ms_%d_a4_%s" % (name, form, ms0, tag(a4))
            got = floor_at(nuc, a4, ms0, scaled)
            if got is None:
                out["floor_found_" + label] = False
                continue
            b4, lowest, used = got
            here = limit(nuc, ms0, b4, a4, scaled)
            lighter = limit(nuc, (1 - CHANGE) * ms0, b4, a4, scaled)
            heavier = limit(nuc, (1 + CHANGE) * ms0, b4, a4, scaled)
            runs += used + 3
            several += sum(1 for r in (here, lighter, heavier) if r["crossings"] > 1)
            is_floor = lighter["mass"] - here["mass"] > FLAT and heavier["mass"] - here["mass"] > FLAT
            out["floor_found_" + label] = is_floor
            out["floor_bag_" + label] = round(b4, 2)
            out["floor_bag_above_lowest_allowed_" + label] = round(b4 - lowest, 2)
            out["floor_height_" + label] = round(here["mass"], 4)
            out["floor_change_lighter_" + label] = round(lighter["mass"] - here["mass"], 4)
            out["floor_change_heavier_" + label] = round(heavier["mass"] - here["mass"], 4)
            out["floor_kind_" + label] = here["kind"]
            out["floor_crossings_" + label] = max(r["crossings"] for r in (here, lighter, heavier))
            out["floor_energy_three_flavour_" + label] = round(energy_per_baryon(ms0, b4, a4, scaled=scaled), 1)
            if "p_transition" in here:
                out["floor_transition_pressure_" + label] = round(here["p_transition"], 2)
                out["floor_density_jump_" + label] = round(here["density_jump"], 3)
                out["floor_transition_baryon_density_" + label] = round(nuc.baryon_density(here["p_transition"]), 3)
                out["floor_quark_core_from_mass_" + label] = round(here["mass_without_quark_matter"], 3)
            if all("mass_without_quark_matter" in r for r in (here, lighter, heavier)):
                # the end of the branch of nucleon stars, which would be the limit if no star settled beyond it
                end = here["mass_without_quark_matter"]
                out["floor_nucleon_branch_end_change_lighter_" + label] = round(lighter["mass_without_quark_matter"] - end, 4)
                out["floor_nucleon_branch_end_change_heavier_" + label] = round(heavier["mass_without_quark_matter"] - end, 4)
                if here["kind"] != "nucleon star at the transition" and here["bottom"] > 0.0:
                    # masses between the transition and the heaviest star: a dip means a branch cut off
                    span = [here["bottom"] * (here["pc"] / here["bottom"]) ** (k / BRANCH_GRID) for k in range(BRANCH_GRID + 1)]
                    lowest_between = min(here["star"].mass(p)[0] for p in span)
                    out["floor_lowest_mass_before_heaviest_" + label] = round(lowest_between, 4)
                    out["floor_branch_cut_off_" + label] = lowest_between < end - 1e-4
                    cut_off += lowest_between < end - 1e-4
                    traced += 1
            for word, factor in (("below", 1.0 - OFF_LINE), ("above", 1.0 + OFF_LINE)):
                off = [limit(nuc, f * ms0, factor * b4, a4, scaled)["mass"] for f in (1.0, 1.0 - CHANGE, 1.0 + CHANGE)]
                runs += 3
                out["change_lighter_bag_%s_%s" % (word, label)] = round(off[1] - off[0], 4)
                out["change_heavier_bag_%s_%s" % (word, label)] = round(off[2] - off[0], 4)
            if is_floor:
                found += 1
                reaching += here["mass"] >= MEASURED
                heights.append((a4, here["mass"]))
        # the a4 at which the floor is as high as a measured mass, by a straight line between neighbours
        label = "%s_%s_ms_%d" % (name, form, ms0)
        for word, level in (("measured", MEASURED), ("heavier_less_one_error", MEASURED_HEAVIER[0] - MEASURED_HEAVIER[1]),
                            ("heavier", MEASURED_HEAVIER[0])):
            for (a_hi, h_hi), (a_lo, h_lo) in zip(heights, heights[1:]):
                if h_hi < level <= h_lo:
                    out["a4_with_floor_at_%s_%s" % (word, label)] = round(a_hi + (a_lo - a_hi) * (level - h_hi) / (h_lo - h_hi), 3)
    out["floors_sought"] = sum(len(f[3]) for f in FLOORS)
    out["floors_found"] = found
    out["floors_found_reaching_measured"] = reaching
    out["floors_traced_for_a_cut_off_branch"] = traced
    out["floors_on_a_cut_off_branch"] = cut_off
    out["runs_part_three"] = runs
    out["runs_with_several_crossings_part_three"] = several

    # ---- part four: the rival convention, with the density of the nucleons at the transition held fixed
    tally = {"falls": 0, "rises": 0, "none": 0}
    rival_runs = rival_monotone = rival_curves = rival_points = rival_as_set = 0
    for name in RIVAL_SETS:
        nuc = nucleons[name]
        for a4 in RIVAL_A4:
            lowest = bag_at_energy(E_TWO_FLAVOUR_FLOOR, 0.0, a4, 2)
            for u in RIVAL_DENSITIES:
                label = "%s_a4_%s_density_%s" % (name, tag(a4), tag(u))

                def at(ms):
                    b4 = bag_for_transition(nuc, ms, a4, u)
                    return b4, (None if b4 is None else limit(nuc, ms, b4, a4))

                curve = []
                for ms in RIVAL_MS:
                    b4, r = at(ms)
                    rival_runs += 1
                    out["fixed_density_bag_%s_ms_%d" % (label, ms)] = None if b4 is None else round(b4, 2)
                    if r is None:
                        continue
                    out["fixed_density_bag_above_lowest_allowed_%s_ms_%d" % (label, ms)] = round(b4 - lowest, 2)
                    out["fixed_density_limit_%s_ms_%d" % (label, ms)] = round(r["mass"], 4)
                    out["fixed_density_kind_%s_ms_%d" % (label, ms)] = r["kind"]
                    first = nuc.baryon_density(r["p_transition"]) / SATURATION if "p_transition" in r else None
                    out["fixed_density_first_transition_at_%s_ms_%d" % (label, ms)] = None if first is None else round(first, 3)
                    # the point is as set when the first transition is at the density asked for and the bag
                    # constant is above the lowest allowed one
                    as_set = first is not None and abs(first / u - 1.0) < 2e-3 and b4 > lowest
                    out["fixed_density_as_set_%s_ms_%d" % (label, ms)] = as_set
                    rival_points += 1
                    rival_as_set += as_set
                    if as_set:
                        curve.append(r["mass"])
                rival_curves += 1
                rival_monotone += all(b >= a - FLAT for a, b in zip(curve, curve[1:]))
                for ms in MS_PRESENT:
                    (b0, base), (b1, lighter), (b2, heavier) = at(ms), at((1 - CHANGE) * ms), at((1 + CHANGE) * ms)
                    rival_runs += 3
                    if base is None or lighter is None or heavier is None:
                        continue
                    change = lighter["mass"] - base["mass"]
                    out["fixed_density_change_lighter_%s_ms_%d" % (label, ms)] = round(change, 4)
                    out["fixed_density_change_heavier_%s_ms_%d" % (label, ms)] = round(heavier["mass"] - base["mass"], 4)
                    out["fixed_density_bag_change_lighter_%s_ms_%d" % (label, ms)] = round(b1 - b0, 2)
                    tally["none" if abs(change) < FLAT else ("falls" if change < 0 else "rises")] += 1
    for word in ("falls", "rises", "none"):
        out["fixed_density_%s_when_lighter_points" % word] = tally[word]
    out["fixed_density_points"] = rival_points
    out["fixed_density_points_as_set"] = rival_as_set
    out["fixed_density_curves"] = rival_curves
    out["fixed_density_curves_never_falling_with_strange_quark_mass"] = rival_monotone
    out["runs_part_four"] = rival_runs

    # ---- part five: the bag constant above which the heaviest star holds no quark matter
    checked = sought = 0
    for name in RIVAL_SETS:
        nuc = nucleons[name]
        u = nuc.baryon_density(nuc.pc) / SATURATION
        out["central_baryon_density_heaviest_star_of_nucleons_" + name] = round(u * SATURATION, 3)
        for a4 in NO_QUARK_A4:
            for ms0 in MS_PRESENT:
                label = "%s_a4_%s_ms_%d" % (name, tag(a4), ms0)
                trio = [(1 - CHANGE) * ms0, ms0, (1 + CHANGE) * ms0]
                b4 = max(bag_for_transition(nuc, ms, a4, u) for ms in trio)
                out["no_quark_matter_above_bag_" + label] = round(b4, 1)
                above = [limit(nuc, ms, b4 + 1.0, a4) for ms in trio]
                ok = all(r["kind"] == "nucleons" and abs(r["mass"] - nuc.mass) < FLAT for r in above)
                out["no_quark_matter_checked_" + label] = ok
                sought, checked = sought + 1, checked + ok
    out["no_quark_matter_bags_sought"] = sought
    out["no_quark_matter_bags_checked"] = checked
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
