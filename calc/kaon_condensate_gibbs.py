"""The strange quark mass and the highest neutron star mass, with Gibbs conditions in place of the Maxwell construction.

Same model as calc/kaon_condensate_strange_quark.py: the kaon condensation model of
Thorsson, Prakash and Lattimer (1994), with the strange quark mass scaled and all
else fixed. What differs is how the transition is built. There the pressure is held
constant between two densities and each piece of matter is neutral by itself. Here
two phases with different charge sit side by side at the same pressure, the same
baryon chemical potential and the same charge chemical potential, and only the
mixture is neutral. Coulomb and surface energies are left out.

The mixed phase is built from two phases: matter without a condensate (angle 0)
and matter in which the condensate angle has gone all the way round (angle pi).
That choice is tested and not assumed. At the chemical potentials of every point
of the equation of state up to the centre of the heaviest star, matter at any
other angle and any density must not reach a higher pressure. At much higher
pressures it does, and there the construction is no longer the equilibrium.

A published analysis of this model (Kubis 2004) reports that no mixed phase can
be built in it under Gibbs conditions. That analysis keeps the condensate angle
strictly inside its range. For those angles this script finds the same. The mixed
phase here exists only because the state at the end of the range is admitted as a
phase, and whether that state is physical is doubtful: see the ledger entry.

No table has been published for this construction in this model, so the script
also tests its own arithmetic: along the mixed phase the pressure must change with
the baryon chemical potential at a rate equal to the baryon density.

Standard library only. No input, no clock, no randomness. Prints one JSON object.
"""
import bisect
import json
import math

# ---- r-thorsson-kaon-model-thresholds: constants of the model, in MeV
HBARC = 197.327
RHO0 = 0.16 * HBARC ** 3            # saturation density 0.16 per cubic fm, in MeV^3
F_PI = 93.0                         # pion decay constant
A1MS, A2MS = -67.0, 134.0           # baryon mass splittings
A3MS = {"134": -134.0, "222": -222.0}
# ---- r-alexandrou-strange-sigma-term: a lattice value of the strangeness content, 45.6 MeV, put into the
# model's own relation (content = -2 (a2 + a3) m_s) gives -134 - 45.6 / 2
A3MS["157"] = -(A2MS + 45.6 / 2.0)
S0 = 30.0                           # bulk symmetry energy
# ---- r-thorsson-kaon-benchmark-masses: force parameters A, B, B', sigma, C1, C2 of the paper's
# Table 2 for two stiffnesses (compression modulus in MeV)
FORCE = {"180": (440.94, -213.41, 0.0, 0.927, -83.84, 23.0),
         "240": (-46.65, 39.45, 0.3, 1.663, -83.84, 23.0)}
SYMMETRY = {"u": lambda u: u, "2u2": lambda u: 2 * u * u / (1 + u), "sqrt": lambda u: math.sqrt(u)}

# ---- not given in the paper: standard values
M_KAON, M_NUCLEON, M_MUON = 494.0, 939.0, 105.66
MEVFM3_TO_KM2 = 1.3234e-6           # G/c^4 times 1 MeV per cubic fm, in km^-2
MSUN_KM = 1.4766

# ---- this script's choices
SCALES = {"0p9": 0.9, "1p0": 1.0, "1p1": 1.1}      # strange quark mass over its present value
CASES = (("180", "u", "134"), ("240", "u", "134"), ("180", "2u2", "134"), ("240", "2u2", "134"),
         ("180", "sqrt", "134"), ("240", "sqrt", "134"), ("180", "u", "157"), ("240", "u", "157"))
STRONGER = (("180", "u", "222"), ("240", "u", "222"))   # tried, to see whether the construction exists
PARTS_CASES = (("180", "u", "134"), ("240", "u", "134"), ("240", "u", "157"))   # for the two inputs taken apart
CURVE = (0.5, 0.7, 0.9, 1.0, 1.1, 1.3, 1.5, 2.0)
CURVE_CASES = (("180", "u", "134"), ("240", "u", "134"), ("180", "u", "157"), ("240", "u", "157"))
# the test of the two phases: angles pi * i / TEST_ANGLES and densities from 0.3 to 60 saturation densities
TEST_ANGLES = 12
TEST_DENSITIES = [0.3 * (60.0 / 0.3) ** (i / 71) for i in range(72)]
TEST_BELOW_START = 6      # points of matter without a condensate tested below the start of the mixed phase
MU_END = -150.0        # the mixed phase is followed in MIXED_POINTS equal steps down to this charge chemical
MIXED_POINTS = 32      # potential, in MeV, and then in the same steps until the pressure passes PRESSURE_END
PRESSURE_END = 4000.0  # MeV per cubic fm
MAX_POINTS = 90
REALISTIC_FROM = 1.0   # a mixed phase that starts below nuclear density is called unrealistic, as in the paper

NUCLEAR_GRID = {}      # filled on first use: the nuclear force on TEST_DENSITIES, one list per force and form
PI2 = math.pi ** 2
PF0 = (3 * PI2 * RHO0 / 2) ** (1 / 3)
EF0 = PF0 ** 2 / (2 * M_NUCLEON)
F2 = F_PI ** 2
H3 = HBARC ** 3


def potential(u, k0):
    a, b, bp, sig, c1, c2 = FORCE[k0]
    pf = u ** (1 / 3)
    tot = 0.5 * a * u * u + b * u ** (sig + 1) / (1 + bp * u ** (sig - 1))
    for c, lam in ((c1, 1.5), (c2, 3.0)):
        tot += 3 * u * c * lam ** 3 * (pf / lam - math.atan(pf / lam))
    return tot


def symmetry_energy(u, f):
    return (2 ** (2 / 3) - 1) * 0.6 * EF0 * (u ** (2 / 3) - f(u)) + S0 * f(u)


def lepton_charge(mu):
    """Electrons and muons, counted negative when mu is positive. A negative mu gives their antiparticles."""
    q = mu ** 3 / (3 * PI2)
    if abs(mu) > M_MUON:
        q += math.copysign((mu * mu - M_MUON ** 2) ** 1.5, mu) / (3 * PI2)
    return q


def lepton_pressure(mu):
    p = mu ** 4 / (12 * PI2)
    m = abs(mu)
    if m > M_MUON:
        pf = math.sqrt(m * m - M_MUON ** 2)
        t = pf / M_MUON
        energy = M_MUON ** 4 / (8 * PI2) * ((2 * t * t + 1) * t * math.sqrt(t * t + 1) - math.asinh(t))
        p += m * pf ** 3 / (3 * PI2) - energy
    return p


class Model:
    def __init__(self, k0, form, a3, scale=1.0, shift=False, parts=None):
        """`scale` is the strange quark mass over its present value. `parts`, if given, scales the two places
        where it enters separately: (the square of the kaon mass, the three baryon mass coefficients)."""
        self.k0, self.f = k0, SYMMETRY[form]
        self.grid = NUCLEAR_GRID.setdefault((k0, form), [])
        kaon, baryon = parts or (scale, scale)
        self.mk2 = kaon * M_KAON ** 2
        self.a1, self.a2, self.a3 = baryon * A1MS, baryon * A2MS, baryon * A3MS[a3]
        # the model's own formula for how the nucleon mass moves with the strange quark mass
        self.mn = M_NUCLEON + ((scale - 1.0) * -2.0 * (A2MS + A3MS[a3]) if shift else 0.0)

    def nuclear(self, u):
        """Energy per unit of saturation density without the symmetry term, its slope, the symmetry energy, its slope."""
        d = 1e-4 * u
        e0 = [0.6 * EF0 * v ** (5 / 3) + potential(v, self.k0) for v in (u - d, u, u + d)]
        s = [symmetry_energy(v, self.f) for v in (u - d, u, u + d)]
        return e0[1], (e0[2] - e0[0]) / (2 * d), s[1], (s[2] - s[0]) / (2 * d)

    def phase(self, u, mu, angle, nuclear=None):
        """Bulk matter at density u (in saturation densities), charge chemical potential mu and condensate angle
        `angle`, not neutral by itself. The proton fraction is the one that minimises the energy. Returns the
        baryon chemical potential, the pressure, the charge density and the energy density less mu times the
        charge density, in MeV units. The two phases of the construction are angle 0 and angle pi."""
        e0, de0, s, ds = nuclear or self.nuclear(u)
        s2 = math.sin(angle / 2) ** 2
        sin2 = 0.0 if angle in (0.0, math.pi) else math.sin(angle) ** 2
        x = min(max(0.5 * (1 - (mu * (1 - s2) + 2 * self.a1 * s2) / (4 * s)), 0.0), 1.0)
        c = 2 * self.a1 * x + 2 * self.a2 + 4 * self.a3
        slope = de0 + (1 - 2 * x) ** 2 * (s + u * ds)
        energy = e0 + u * (1 - 2 * x) ** 2 * s
        pl = lepton_pressure(mu)
        mub = self.mn + slope + mu * x - mu * (1 + x) * s2 + c * s2
        p = RHO0 * (u * slope - energy) + F2 * mu * mu / 2 * sin2 - 2 * self.mk2 * F2 * s2 + pl
        q = RHO0 * u * (x - (1 + x) * s2) - F2 * mu * sin2 - lepton_charge(mu)
        et = (self.mn * u * RHO0 + RHO0 * energy - F2 * mu * mu / 2 * sin2 + 2 * self.mk2 * F2 * s2
              + mu * u * RHO0 * x - mu * u * RHO0 * (1 + x) * s2 + c * u * RHO0 * s2 - pl)
        return {"u": u, "x": x, "mub": mub, "p": p, "q": q, "et": et}

    def best_pressure(self, mub, mu, angle):
        """The highest pressure matter at this angle can reach at these two chemical potentials, over all
        densities, in MeV^4. The pressure at given potentials is the largest value of mub * n - energy."""
        if not self.grid:
            self.grid.extend(self.nuclear(u) for u in TEST_DENSITIES)
        f = [mub * u * RHO0 - self.phase(u, mu, angle, nuc)["et"] for u, nuc in zip(TEST_DENSITIES, self.grid)]
        i = max(range(len(f)), key=lambda j: f[j])
        lo, hi = TEST_DENSITIES[max(i - 1, 0)], TEST_DENSITIES[min(i + 1, len(f) - 1)]
        best = f[i]
        for _ in range(26):                            # golden section between the neighbours of the best point
            a, b = lo + 0.382 * (hi - lo), lo + 0.618 * (hi - lo)
            fa = mub * a * RHO0 - self.phase(a, mu, angle)["et"]
            fb = mub * b * RHO0 - self.phase(b, mu, angle)["et"]
            best = max(best, fa, fb)
            if fa > fb:
                hi = b
            else:
                lo = a
        return best

    def other_angle_excess(self, mub, mu, p, angles):
        """How far the best other state lies above the pressure p of the construction, in MeV per cubic fm."""
        return max(self.best_pressure(mub, mu, math.pi * i / TEST_ANGLES) - p for i in angles) / H3

    def neutral_state(self, u):
        """Matter without a condensate that is neutral by itself, and its charge chemical potential."""
        s = self.nuclear(u)[2]
        lo, hi = 0.0, 0.5
        for _ in range(40):
            x = 0.5 * (lo + hi)
            if u * RHO0 * x < lepton_charge(4 * (1 - 2 * x) * s):
                lo = x
            else:
                hi = x
        mu = 4 * (1 - 2 * x) * s
        return self.phase(u, mu, 0.0), mu

    def normal_at(self, mub, mu, lo=0.05, hi=60.0):
        """The phase without a condensate that has this baryon chemical potential."""
        if self.phase(lo, mu, 0.0)["mub"] > mub or self.phase(hi, mu, 0.0)["mub"] < mub:
            return None
        for _ in range(44):
            mid = math.sqrt(lo * hi)
            if self.phase(mid, mu, 0.0)["mub"] < mub:
                lo = mid
            else:
                hi = mid
        return self.phase(math.sqrt(lo * hi), mu, 0.0)

    def mismatch(self, u2, mu):
        """Pressure of the rotated phase at density u2 minus that of matter without a condensate at the same
        chemical potentials. Where the baryon chemical potential is too low for any such matter, the comparison
        is with empty space, which holds only the leptons: a number comes back but no partner."""
        b = self.phase(u2, mu, math.pi)
        a = self.normal_at(b["mub"], mu)
        if a is None:
            if b["mub"] < self.phase(0.05, mu, 0.0)["mub"]:
                return b["p"] - lepton_pressure(mu), None, b
            return None, None, b
        return b["p"] - a["p"], a, b

    def coexist(self, mu, hint=None):
        """The two phases with equal pressure and equal baryon chemical potential at this mu, and their mixture."""
        bracket = None
        if hint is not None:
            lo, hi = 0.9 * hint, 1.1 * hint
            dlo, dhi = self.mismatch(lo, mu)[0], self.mismatch(hi, mu)[0]
            if dlo is not None and dhi is not None and dlo < 0 <= dhi:
                bracket = (lo, hi)
        if bracket is None:
            prev = None
            for i in range(61):
                u2 = 60.0 ** (i / 60)
                d = self.mismatch(u2, mu)[0]
                if d is not None and prev is not None and prev[1] < 0 <= d:
                    bracket = (prev[0], u2)
                    break
                prev = (u2, d) if d is not None else None
        if bracket is None:
            return None
        lo, hi = bracket
        for _ in range(44):
            mid = 0.5 * (lo + hi)
            d = self.mismatch(mid, mu)[0]
            if d is None or d < 0:
                lo = mid
            else:
                hi = mid
        _, a, b = self.mismatch(hi, mu)
        if a is None:
            return None
        chi = a["q"] / (a["q"] - b["q"])              # share of the volume in the rotated phase
        return {"mu": mu, "chi": chi, "normal": a, "rotated": b, "p": a["p"], "mub": a["mub"],
                "nb": ((1 - chi) * a["u"] + chi * b["u"]) * RHO0, "e": (1 - chi) * a["et"] + chi * b["et"]}

    def mixed_phase(self):
        """Where the mixed phase starts (no volume yet in the rotated phase) and the points that follow."""
        prev = None
        for mu in range(400, -1, -20):
            r = self.coexist(float(mu), prev and prev["rotated"]["u"])
            if r is None:
                prev = None
                continue
            if prev is None and r["chi"] >= 0:
                return None                           # already mixed at the top of the search
            if prev is not None and prev["chi"] < 0 <= r["chi"]:
                lo, hi, hint = r["mu"], prev["mu"], r["rotated"]["u"]
                for _ in range(34):
                    mid = 0.5 * (lo + hi)
                    if self.coexist(mid, hint)["chi"] < 0:
                        hi = mid
                    else:
                        lo = mid
                points = [self.coexist(lo, hint)]
                step = (MU_END - lo) / MIXED_POINTS
                while len(points) < MAX_POINTS:
                    r = self.coexist(lo + step * len(points), points[-1]["rotated"]["u"])
                    if r is None or r["p"] <= points[-1]["p"]:
                        break
                    points.append(r)
                    if len(points) > MIXED_POINTS and r["p"] > PRESSURE_END * H3:
                        break
                return points
            prev = r
        return None

    def neutral_normal(self, u):
        """Matter without a condensate that is neutral by itself: energy density and pressure, in MeV^4."""
        r = self.neutral_state(u)[0]
        return r["et"], r["p"]

    def table(self, n=200):
        points = self.mixed_phase()
        if points is None:
            return None, None
        u_start = points[0]["normal"]["u"]
        low = [self.neutral_normal(0.5 * (u_start / 0.5) ** (i / (n - 1))) for i in range(n - 1)]
        pairs = [(e / H3, p / H3) for e, p in low if p > 0] + [(r["e"] / H3, r["p"] / H3) for r in points]
        keep = [pairs[0]]
        for e, p in pairs[1:]:
            if p > keep[-1][1] and e > keep[-1][0]:
                keep.append((e, p))
        return keep, points

    # ---- matter neutral by itself with a condensate at an angle in between, as in the other script.
    # Used only to compare energies.
    def charge_balance(self, u, th, s_u):
        s2 = math.sin(th / 2) ** 2
        sec2 = 1.0 / (1.0 - s2)
        sin2 = math.sin(th) ** 2
        lo, hi = -0.2, 1.2
        for _ in range(36):
            x = 0.5 * (lo + hi)
            mu = 4 * (1 - 2 * x) * s_u * sec2 - 2 * self.a1 * s2 * sec2
            if F2 * mu * sin2 + u * RHO0 * ((1 + x) * s2 - x) + lepton_charge(mu) > 0:
                lo = x
            else:
                hi = x
        return x, mu

    def gap(self, u, th, s_u):
        x, mu = self.charge_balance(u, th, s_u)
        mass2 = (self.mk2 - mu / (2 * F2) * u * RHO0 * (1 + x)
                 + u * RHO0 / (2 * F2) * (2 * self.a1 * x + 2 * self.a2 + 4 * self.a3))
        return mu * mu * math.cos(th) - mass2

    def uniform_energy(self, u):
        """Energy density, in MeV^4, of matter that is neutral by itself, with whatever condensate it prefers."""
        e0, _, s_u, _ = self.nuclear(u)
        th = 0.0
        if self.gap(u, 0.0, s_u) > 0:
            lo, hi = 0.0, math.pi - 1e-6
            step = 0.02
            while lo + step < hi and self.gap(u, lo + step, s_u) > 0:
                lo += step
            hi = min(lo + step, hi)
            for _ in range(30):
                mid = 0.5 * (lo + hi)
                if self.gap(u, mid, s_u) > 0:
                    lo = mid
                else:
                    hi = mid
            th = 0.5 * (lo + hi)
        x, mu = self.charge_balance(u, th, s_u)
        s2, sin2 = math.sin(th / 2) ** 2, math.sin(th) ** 2
        kaon = (-F2 * mu * mu / 2 * sin2 + 2 * self.mk2 * F2 * s2 + mu * u * RHO0 * x
                - mu * u * RHO0 * (1 + x) * s2 + (2 * self.a1 * x + 2 * self.a2 + 4 * self.a3) * u * RHO0 * s2)
        return self.mn * u * RHO0 + RHO0 * (e0 + u * (1 - 2 * x) ** 2 * s_u) + kaon - lepton_pressure(mu)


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

    def maximum(self, ngrid=22):
        """The largest mass over all central pressures, and the central pressure of that star."""
        lo, hi = self.p[60], self.p[-1]
        grid = [lo * (hi / lo) ** (i / (ngrid - 1)) for i in range(ngrid)]
        vals = [self.mass(p) for p in grid]
        i = max(range(ngrid), key=lambda j: vals[j])
        best, where = vals[i], grid[i]
        lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, ngrid - 1)]
        for _ in range(12):
            a, b = lo + 0.382 * (hi - lo), lo + 0.618 * (hi - lo)
            ma, mb = self.mass(a), self.mass(b)
            if max(ma, mb) > best:
                best, where = (ma, a) if ma > mb else (mb, b)
            if ma > mb:
                hi = b
            else:
                lo = a
        return best, where, i == ngrid - 1


def solve(k0, form, a3, scale, shift=False, parts=None):
    model = Model(k0, form, a3, scale, shift, parts)
    pairs, points = model.table()
    if pairs is None:
        return None
    best, where, at_edge = Star([e for e, p in pairs], [p for e, p in pairs]).maximum()
    return {"mass": best, "centre_p": where, "at_edge": at_edge, "points": points, "model": model}


def two_phase_test(r):
    """Is the construction the equilibrium, from below the start of the mixed phase to the centre of the heaviest
    star? Returns whether anything beats ordinary matter below the start, the pressure up to which no other
    angle beats the two phases over the pressure at the centre, the margins found and the routine's own error."""
    model, pts, pc = r["model"], r["points"], r["centre_p"] * H3
    inner = range(1, TEST_ANGLES)                      # the angles strictly between 0 and pi
    u0 = pts[0]["normal"]["u"]
    below = []
    for j in range(1, TEST_BELOW_START + 1):
        state, mu = model.neutral_state(0.5 + (u0 - 0.5) * 0.999 * j / TEST_BELOW_START)
        below.append(model.other_angle_excess(state["mub"], mu, state["p"], range(1, TEST_ANGLES + 1)))
    passes_to, margin, noise, excess, q = 0.0, [], [], 0.0, None
    for q in pts:
        excess = model.other_angle_excess(q["mub"], q["mu"], q["p"], inner)
        if excess > 0:
            break
        passes_to = q["p"]
        if q["p"] <= pc:
            margin.append(excess)
            # the same routine applied to the two phases themselves must give back their own pressure
            noise.append(abs(model.other_angle_excess(q["mub"], q["mu"], q["p"], (0, TEST_ANGLES))))
        if q["p"] > 2.5 * pc:
            break
    if passes_to < pc and excess > 0:
        # the first failing point lies beyond the centre and the last passing one below it: look in between
        lo, hi = q["mu"], pts[pts.index(q) - 1]["mu"]
        for _ in range(7):
            mid = model.coexist(0.5 * (lo + hi), q["rotated"]["u"])
            if model.other_angle_excess(mid["mub"], mid["mu"], mid["p"], inner) > 0:
                lo = mid["mu"]
            else:
                hi, passes_to = mid["mu"], mid["p"]
    return {"below": max(below) > 0, "ratio": passes_to / pc, "margin": margin, "noise": noise}


def tag(scale):
    return ("%.1f" % scale).replace(".", "p")


def main():
    out = {}
    done = {}

    def run(k0, form, a3, scale, shift=False, parts=None):
        key = (k0, form, a3, scale, shift, parts)
        if key not in done:
            done[key] = solve(k0, form, a3, scale, shift, parts)
            if done[key] is not None:
                done[key]["test"] = two_phase_test(done[key])
        return done[key]

    lighter, heavier, duhem, main_runs = {}, {}, [], []
    for k0, form, a3 in CASES:
        name = "k%s_%s_a%s" % (k0, form, a3)
        m = {}
        for label, s in SCALES.items():
            r = run(k0, form, a3, s)
            main_runs.append(r)
            m[label] = r["mass"]
            out["gibbs_mmax_%s_%s" % (name, label)] = round(r["mass"], 3)
            out["gibbs_start_density_%s_%s" % (name, label)] = round(r["points"][0]["normal"]["u"], 2)
        lighter[name] = m["0p9"] - m["1p0"]
        heavier[name] = m["1p1"] - m["1p0"]
        out["gibbs_change_lighter_10pc_%s" % name] = round(lighter[name], 4)
        out["gibbs_change_heavier_10pc_%s" % name] = round(heavier[name], 4)
        out["gibbs_slope_per_log_%s" % name] = round((m["1p1"] - m["0p9"]) / math.log(1.1 / 0.9), 3)
        # the star of highest mass at the present strange quark mass: what its centre is made of
        r = run(k0, form, a3, 1.0)
        pts = r["points"]
        centre = min(pts, key=lambda q: abs(q["p"] / H3 - r["centre_p"]))
        out["gibbs_start_pressure_%s" % name] = round(pts[0]["p"] / H3, 1)
        out["gibbs_start_mu_%s" % name] = round(pts[0]["mu"])
        out["gibbs_rotated_density_at_start_%s" % name] = round(pts[0]["rotated"]["u"], 2)
        out["gibbs_centre_pressure_%s" % name] = round(r["centre_p"])
        out["gibbs_centre_density_%s" % name] = round(centre["nb"] / RHO0, 1)
        out["gibbs_centre_share_rotated_%s" % name] = round(centre["chi"], 2)
        out["gibbs_centre_mu_%s" % name] = round(centre["mu"])
        out["gibbs_energy_minus_uniform_at_centre_%s" % name] = round(
            (centre["e"] - r["model"].uniform_energy(centre["nb"] / RHO0)) / H3, 1)
        out["two_phase_passes_to_over_centre_pressure_%s" % name] = round(r["test"]["ratio"], 2)
        # the script's test of its arithmetic: the pressure must rise with the baryon chemical potential
        # at a rate equal to the baryon density
        for a, b in zip(pts, pts[1:]):
            duhem.append(abs((b["p"] - a["p"]) / (0.5 * (a["nb"] + b["nb"]) * (b["mub"] - a["mub"])) - 1.0))
    out["gibbs_cases"] = len(CASES)
    out["gibbs_rises_when_lighter_cases"] = sum(1 for v in lighter.values() if v > 0)
    out["gibbs_falls_when_lighter_cases"] = sum(1 for v in lighter.values() if v < 0)
    out["gibbs_falls_when_heavier_cases"] = sum(1 for v in heavier.values() if v < 0)
    out["gibbs_rises_when_heavier_cases"] = sum(1 for v in heavier.values() if v > 0)
    out["gibbs_change_lighter_10pc_min"] = round(min(lighter.values()), 4)
    out["gibbs_change_lighter_10pc_max"] = round(max(lighter.values()), 4)
    out["gibbs_change_heavier_10pc_min"] = round(min(heavier.values()), 4)
    out["gibbs_change_heavier_10pc_max"] = round(max(heavier.values()), 4)
    out["gibbs_largest_move_10pc"] = round(max(abs(v) for v in list(lighter.values()) + list(heavier.values())), 4)
    out["gibbs_start_density_min"] = min(out["gibbs_start_density_k%s_%s_a%s_1p0" % c] for c in CASES)
    out["gibbs_start_density_max"] = max(out["gibbs_start_density_k%s_%s_a%s_1p0" % c] for c in CASES)
    out["gibbs_self_test_max_dev"] = round(max(duhem), 4)

    # ---- the lattice coupling again with the nucleon mass moved as the model's formula implies
    for k0 in ("180", "240"):
        present = run(k0, "u", "157", 1.0)["mass"]
        for label, s in (("lighter", 0.9), ("heavier", 1.1)):
            r = run(k0, "u", "157", s, shift=True)
            main_runs.append(r)
            out["gibbs_change_%s_10pc_k%s_u_a157_shift" % (label, k0)] = round(r["mass"] - present, 4)

    # ---- the two places where the strange quark mass enters, each made 10% lighter with the other held
    for k0, form, a3 in PARTS_CASES:
        present = run(k0, form, a3, 1.0)["mass"]
        for label, parts in (("kaon_mass_only", (0.9, 1.0)), ("baryon_terms_only", (1.0, 0.9))):
            r = run(k0, form, a3, 1.0, parts=parts)
            main_runs.append(r)
            out["gibbs_change_lighter_10pc_%s_k%s_%s_a%s" % (label, k0, form, a3)] = round(r["mass"] - present, 4)
    kaon_only = [out["gibbs_change_lighter_10pc_kaon_mass_only_k%s_%s_a%s" % c] for c in PARTS_CASES]
    out["gibbs_parts_cases"] = len(PARTS_CASES)
    out["gibbs_kaon_mass_only_rises_cases"] = sum(1 for v in kaon_only if v > 0)
    out["gibbs_kaon_mass_only_falls_cases"] = sum(1 for v in kaon_only if v < 0)

    # ---- the tests on the runs above: is the heaviest star inside the table, and is the construction the
    # equilibrium from below the start of the mixed phase to the centre of that star
    out["main_runs"] = len(main_runs)
    out["main_runs_maximum_at_table_edge"] = sum(1 for r in main_runs if r["at_edge"])
    out["two_phase_test_fails_below_start_runs"] = sum(1 for r in main_runs if r["test"]["below"])
    out["two_phase_test_fails_up_to_centre_runs"] = sum(1 for r in main_runs if r["test"]["ratio"] < 1)
    out["two_phase_test_closest_other_state"] = round(max(max(r["test"]["margin"]) for r in main_runs), 2)
    out["two_phase_test_arithmetic_noise"] = round(max(max(r["test"]["noise"]) for r in main_runs), 4)
    out["two_phase_passes_to_over_centre_pressure_min"] = round(min(r["test"]["ratio"] for r in main_runs), 2)

    # ---- the stronger coupling: does the construction exist at all
    for k0, form, a3 in STRONGER:
        name = "k%s_%s_a%s" % (k0, form, a3)
        model = Model(k0, form, a3)
        out["gibbs_start_found_%s" % name] = model.mixed_phase() is not None
        # ordinary neutral matter at nuclear density against the rotated phase at the same chemical potentials
        state, mu = model.neutral_state(1.0)
        out["gibbs_nuclear_density_pressure_%s" % name] = round(state["p"] / H3, 1)
        out["gibbs_nuclear_density_rotated_pressure_%s" % name] = round(
            model.best_pressure(state["mub"], mu, math.pi) / H3)

    # ---- a wide range. A run is kept only if the mixed phase starts above nuclear density, the heaviest star
    # lies inside the table and the construction passes the test up to that star's centre.
    falling = kept = dropped = 0
    for k0, form, a3 in CURVE_CASES:
        name = "k%s_a%s" % (k0, a3)
        curve = []
        for s in CURVE:
            r = run(k0, form, a3, s)
            if (r is None or r["points"][0]["normal"]["u"] < REALISTIC_FROM or r["at_edge"]
                    or r["test"]["below"] or r["test"]["ratio"] < 1):
                dropped += 1
                continue
            kept += 1
            curve.append((s, r["mass"]))
            out["gibbs_curve_%s_%s" % (name, tag(s))] = round(r["mass"], 3)
        out["gibbs_curve_from_%s" % name] = curve[0][0]
        out["gibbs_curve_to_%s" % name] = curve[-1][0]
        out["gibbs_curve_range_%s" % name] = round(curve[0][1] - curve[-1][1], 3)
        falling += all(b[1] < a[1] for a, b in zip(curve, curve[1:]))
        # no gap inside the kept range
        out["gibbs_curve_unbroken_%s" % name] = [s for s in CURVE if curve[0][0] <= s <= curve[-1][0]] == [
            s for s, _ in curve]
    out["gibbs_curve_cases"] = len(CURVE_CASES)
    out["gibbs_curve_always_falling_cases"] = falling
    out["gibbs_curve_runs_kept"] = kept
    out["gibbs_curve_runs_dropped"] = dropped
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
