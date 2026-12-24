"""How does the highest mass of a neutron star respond to the strange quark mass, in one published model?

The model is the kaon condensation model of Thorsson, Prakash and Lattimer (1994):
a chiral Lagrangian for kaons and nucleons at lowest order, a parametrised nuclear
force, electrons and muons in beta equilibrium, a Maxwell construction where the
pressure would fall, and the equations of relativistic hydrostatic equilibrium.

What this script adds is one knob, the strange quark mass over its present value.
The model sets the light quark masses to zero, so the square of the kaon mass and
the three baryon mass splittings are each proportional to the strange quark mass.
Scaling the strange quark mass by a factor scales those four numbers by it. The
nuclear force, the pion decay constant and the nucleon mass are held fixed, except
in the rows marked "shift", which move the nucleon mass as the model's own formula
says.

Where the pressure is held constant the stars come in two families: those whose
heaviest member sits where the condensate sets in ("onset") and those with a large
condensed core ("dense"). The highest mass is the larger of the two family maxima.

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
A3MS = {"134": -134.0, "222": -222.0, "310": -310.0}   # range set by the proton's strangeness
# ---- r-alexandrou-strange-sigma-term: a lattice value of the strangeness content, 45.6 MeV, put into the
# model's own relation (content = -2 (a2 + a3) m_s) gives -134 - 45.6 / 2
A3MS["157"] = -(A2MS + 45.6 / 2.0)
S0 = 30.0                           # bulk symmetry energy
# ---- r-thorsson-kaon-benchmark-masses: force parameters A, B, B', sigma, C1, C2 of the paper's
# Table 2 for two stiffnesses (compression modulus in MeV)
FORCE = {"180": (440.94, -213.41, 0.0, 0.927, -83.84, 23.0),
         "240": (-46.65, 39.45, 0.3, 1.663, -83.84, 23.0)}
SYMMETRY = {"u": lambda u: u, "2u2": lambda u: 2 * u * u / (1 + u), "sqrt": lambda u: math.sqrt(u)}
# ---- r-thorsson-kaon-model-thresholds: published threshold densities, in units of the saturation density
PUBLISHED_THRESHOLD = {("u", "134"): 4.18, ("u", "222"): 3.08, ("u", "310"): 2.42,
                       ("2u2", "134"): 3.80, ("2u2", "222"): 2.88, ("2u2", "310"): 2.30,
                       ("sqrt", "134"): 4.95, ("sqrt", "222"): 3.41, ("sqrt", "310"): 2.57}
# ---- r-thorsson-kaon-benchmark-masses and r-thorsson-kaon-other-forms: published constant-pressure
# region, and published maximum masses in solar masses with the central density of that star
PUBLISHED_MAXWELL_K240_A222 = (2.26, 5.47)
PUBLISHED_NORMAL = {"180": 1.723, "240": 1.937}
PUBLISHED_NORMAL_CENTRAL = {"180": 8.855, "240": 7.283}   # central density of those two stars
PUBLISHED_CONDENSED = {   # (stiffness, symmetry form, coupling): (mass, central density over saturation density)
    ("180", "u", "134"): (1.428, 14.063), ("240", "u", "134"): (1.752, 5.882),
    ("180", "2u2", "134"): (1.418, 13.906), ("240", "2u2", "134"): (1.741, 5.213),
    ("180", "sqrt", "134"): (1.448, 12.813), ("240", "sqrt", "134"): (1.782, 6.719),
    ("180", "u", "222"): (1.441, 16.25), ("240", "u", "222"): (1.576, 13.13)}

# ---- not given in the paper: standard values
M_KAON, M_NUCLEON, M_MUON = 494.0, 939.0, 105.66
MEVFM3_TO_KM2 = 1.3234e-6           # G/c^4 times 1 MeV per cubic fm, in km^-2
MSUN_KM = 1.4766

# ---- this script's choices
SCALES = {"0p9": 0.9, "1p0": 1.0, "1p1": 1.1}      # strange quark mass over its present value
WIDE = {"0p5": 0.5, "1p5": 1.5}                   # thresholds only
CURVE = [round(0.3 + 0.1 * i, 1) for i in range(18)]     # 0.3 to 2.0, for the four cases with symmetry form "u"
CURVE_CASES = (("180", "134"), ("240", "134"), ("180", "222"), ("240", "222"))
FINE = {"0p95": 0.95, "0p98": 0.98, "0p99": 0.99}     # small steps, for the one case where the families cross
DENSE_ABOVE = 9.0      # a published central density above this marks a star of the dense family
REALISTIC_FROM = 1.0   # the paper's rule: a constant-pressure region that starts below this is unrealistic

PI2 = math.pi ** 2
PF0 = (3 * PI2 * RHO0 / 2) ** (1 / 3)
EF0 = PF0 ** 2 / (2 * M_NUCLEON)


def potential(u, k0):
    a, b, bp, sig, c1, c2 = FORCE[k0]
    pf = u ** (1 / 3)
    tot = 0.5 * a * u * u + b * u ** (sig + 1) / (1 + bp * u ** (sig - 1))
    for c, lam in ((c1, 1.5), (c2, 3.0)):
        tot += 3 * u * c * lam ** 3 * (pf / lam - math.atan(pf / lam))
    return tot


def symmetry_energy(u, f):
    return (2 ** (2 / 3) - 1) * 0.6 * EF0 * (u ** (2 / 3) - f(u)) + S0 * f(u)


def lepton_charge(mu, muons=True):
    q = mu ** 3 / (3 * PI2)
    if muons and abs(mu) > M_MUON:
        q += math.copysign((mu * mu - M_MUON ** 2) ** 1.5, mu) / (3 * PI2)
    return q


def lepton_pressure(mu, muons=True):
    p = mu ** 4 / (12 * PI2)
    m = abs(mu)
    if muons and m > M_MUON:
        pf = math.sqrt(m * m - M_MUON ** 2)
        t = pf / M_MUON
        energy = M_MUON ** 4 / (8 * PI2) * ((2 * t * t + 1) * t * math.sqrt(t * t + 1) - math.asinh(t))
        p += m * pf ** 3 / (3 * PI2) - energy
    return p


class Matter:
    def __init__(self, k0, form, a3, scale=1.0, condensate=True, shift=False, muons=True):
        self.k0, self.f, self.condensate, self.muons = k0, SYMMETRY[form], condensate, muons
        self.mk2 = scale * M_KAON ** 2
        self.a1, self.a2, self.a3 = scale * A1MS, scale * A2MS, scale * A3MS[a3]
        # the model's own formula for how the nucleon mass moves with the strange quark mass
        self.mn = M_NUCLEON + ((scale - 1.0) * -2.0 * (A2MS + A3MS[a3]) if shift else 0.0)

    def charge_balance(self, u, th, s_u):
        """Proton fraction and charge chemical potential at given condensate angle."""
        s2 = math.sin(th / 2) ** 2
        sec2 = 1.0 / (1.0 - s2)
        sin2 = math.sin(th) ** 2
        lo, hi = -0.2, 1.2
        for _ in range(36):
            x = 0.5 * (lo + hi)
            mu = 4 * (1 - 2 * x) * s_u * sec2 - 2 * self.a1 * s2 * sec2
            if F_PI ** 2 * mu * sin2 + u * RHO0 * ((1 + x) * s2 - x) + lepton_charge(mu, self.muons) > 0:
                lo = x
            else:
                hi = x
        return x, mu

    def gap(self, u, th, s_u):
        """Positive when a larger condensate angle lowers the energy."""
        x, mu = self.charge_balance(u, th, s_u)
        mass2 = (self.mk2 - mu / (2 * F_PI ** 2) * u * RHO0 * (1 + x)
                 + u * RHO0 / (2 * F_PI ** 2) * (2 * self.a1 * x + 2 * self.a2 + 4 * self.a3))
        return mu * mu * math.cos(th) - mass2

    def state(self, u, th_prev=0.0):
        s_u = symmetry_energy(u, self.f)
        if not self.condensate or self.gap(u, 0.0, s_u) <= 0:
            return (0.0,) + self.charge_balance(u, 0.0, s_u)
        th = max(th_prev - 0.2, 0.0)
        if th > 0 and self.gap(u, th, s_u) <= 0:
            th = 0.0
        lo, hi = th, None
        while th < math.pi - 1e-9:
            nxt = min(th + 0.02, math.pi - 1e-9)
            if self.gap(u, nxt, s_u) <= 0:
                lo, hi = th, nxt
                break
            th = nxt
        if hi is not None:
            for _ in range(30):
                mid = 0.5 * (lo + hi)
                if self.gap(u, mid, s_u) > 0:
                    lo = mid
                else:
                    hi = mid
            th = 0.5 * (lo + hi)
        return (th,) + self.charge_balance(u, th, s_u)

    def nucleons(self, u, x):
        return (0.6 * EF0 * u ** (5 / 3) + potential(u, self.k0) + u * (1 - 2 * x) ** 2 * symmetry_energy(u, self.f)) * RHO0

    def energy_pressure(self, u, th, x, mu):
        s2 = math.sin(th / 2) ** 2
        sin2 = math.sin(th) ** 2
        nuc = self.nucleons(u, x)
        leptons = lepton_pressure(mu, self.muons)
        kaon_e = (-F_PI ** 2 * mu * mu / 2 * sin2 + 2 * self.mk2 * F_PI ** 2 * s2 + mu * u * RHO0 * x
                  - mu * u * RHO0 * (1 + x) * s2 + (2 * self.a1 * x + 2 * self.a2 + 4 * self.a3) * u * RHO0 * s2)
        d = 1e-4 * u
        slope = (self.nucleons(u + d, x) - self.nucleons(u - d, x)) / (2 * d)
        pressure = u * slope - nuc + F_PI ** 2 * mu * mu / 2 * sin2 - 2 * self.mk2 * F_PI ** 2 * s2 + leptons
        return self.mn * u * RHO0 + nuc + kaon_e - leptons, pressure

    def threshold(self):
        lo, hi = 0.5, 0.5
        while self.gap(hi, 0.0, symmetry_energy(hi, self.f)) <= 0 and hi < 30:
            lo, hi = hi, hi + 0.05
        for _ in range(40):
            mid = 0.5 * (lo + hi)
            if self.gap(mid, 0.0, symmetry_energy(mid, self.f)) <= 0:
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi)

    def table(self, n=360, umin=0.5, umax=30.0):
        us, es, ps = [], [], []
        th = 0.0
        for i in range(n):
            u = umin * (umax / umin) ** (i / (n - 1))
            th, x, mu = self.state(u, th)
            e, p = self.energy_pressure(u, th, x, mu)
            us.append(u)
            es.append(e / HBARC ** 3)
            ps.append(p / HBARC ** 3)
        return us, es, ps


def maxwell(us, es, ps):
    """Where the pressure would fall with density, hold it constant between two densities
    that have the same pressure and the same baryon chemical potential."""
    n = len(us)
    i1 = next((i - 1 for i in range(1, n) if ps[i] < ps[i - 1]), None)
    if i1 is None:
        return us, es, ps, None
    i2 = i1
    while i2 + 1 < n and ps[i2 + 1] < ps[i2]:
        i2 += 1
    chem = [(es[i] + ps[i]) / us[i] for i in range(n)]

    def at(p, first, last):
        j = min(max(bisect.bisect_left(ps, p, first, last + 1), first + 1), last)
        t = (p - ps[j - 1]) / (ps[j] - ps[j - 1])
        return j, t

    def mismatch(p):
        j, t = at(p, 0, i1)
        k, s = at(p, i2, n - 1)
        return chem[j - 1] + t * (chem[j] - chem[j - 1]) - chem[k - 1] - s * (chem[k] - chem[k - 1])

    a, b = max(ps[i2], ps[0] * 1.0001), ps[i1]
    da = mismatch(a)
    if da * mismatch(b) > 0:
        return us, es, ps, "none"
    for _ in range(60):
        m = 0.5 * (a + b)
        dm = mismatch(m)
        if da * dm <= 0:
            b = m
        else:
            a, da = m, dm
    p_flat = 0.5 * (a + b)
    j, t = at(p_flat, 0, i1)
    k, s = at(p_flat, i2, n - 1)
    ua, ea = us[j - 1] + t * (us[j] - us[j - 1]), es[j - 1] + t * (es[j] - es[j - 1])
    ub, eb = us[k - 1] + s * (us[k] - us[k - 1]), es[k - 1] + s * (es[k] - es[k - 1])
    return us[:j] + [ua, ub] + us[k:], es[:j] + [ea, eb] + es[k:], ps[:j] + [p_flat, p_flat] + ps[k:], (ua, ub, p_flat)


class Star:
    def __init__(self, es, ps):
        self.e, self.p = es, ps
        self.le = [math.log(e) for e in es]
        self.lp = [math.log(p) for p in ps]

    def density(self, p):
        if p <= self.p[0]:
            return self.e[0] * (p / self.p[0]) ** 0.75     # a crust with adiabatic index 4/3
        j = min(bisect.bisect_right(self.p, p), len(self.p) - 1)
        if self.p[j] == self.p[j - 1]:
            return self.e[j]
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

    def refine(self, lo, hi):
        best = 0.0
        for _ in range(12):
            a, b = lo + 0.382 * (hi - lo), lo + 0.618 * (hi - lo)
            ma, mb = self.mass(a), self.mass(b)
            best = max(best, ma, mb)
            if ma > mb:
                hi = b
            else:
                lo = a
        return best

    def maximum(self, p_flat=None, ngrid=26):
        """Largest mass over all central pressures, then the largest in the onset family and in the
        dense family. Without a constant-pressure region there is one family and the last two are None."""
        lo, hi = self.p[60], self.p[-1]
        grid = [lo * (hi / lo) ** (i / (ngrid - 1)) for i in range(ngrid)]
        vals = [self.mass(p) for p in grid]
        peaks = []
        for i in range(ngrid):
            if (i == 0 or vals[i] >= vals[i - 1]) and (i == ngrid - 1 or vals[i] >= vals[i + 1]):
                peaks.append((max(vals[i], self.refine(grid[max(i - 1, 0)], grid[min(i + 1, ngrid - 1)])), grid[i]))
        if p_flat is None:
            return max(m for m, p in peaks), None, None
        onset = max(self.mass(p_flat * 1.0000001), self.refine(p_flat, p_flat * 1.3))
        beyond = [m for m, p in peaks if p > p_flat * 1.3]
        dense = max(beyond) if beyond else None
        return max([m for m, p in peaks] + [onset]), onset, dense


def maximum_mass(k0, a3, scale=1.0, condensate=True, shift=False, form="u"):
    """(highest mass, onset family maximum, dense family maximum, constant-pressure region)."""
    us, es, ps = Matter(k0, form, a3, scale, condensate, shift).table()
    us, es, ps, flat = maxwell(us, es, ps)
    keep = [(e, p) for i, (e, p) in enumerate(zip(es, ps)) if p > 0 and (i == 0 or p >= max(ps[:i]))]
    star = Star([e for e, p in keep], [p for e, p in keep])
    best, onset, dense = star.maximum(flat[2] if isinstance(flat, tuple) else None)
    return best, onset, dense, flat


def tag(scale):
    return ("%.1f" % scale).replace(".", "p")


def main():
    out = {}
    # ---- threshold density, nine published cases
    deviations, changes_light, changes_heavy, elasticities, changes_half = [], [], [], [], []
    for (form, a3), published in sorted(PUBLISHED_THRESHOLD.items()):
        u = {name: Matter("240", form, a3, s).threshold() for name, s in SCALES.items()}
        out["threshold_%s_a%s" % (form, a3)] = round(u["1p0"], 3)
        out["threshold_%s_a%s_scale_0p9" % (form, a3)] = round(u["0p9"], 3)
        out["threshold_%s_a%s_scale_1p1" % (form, a3)] = round(u["1p1"], 3)
        deviations.append(abs(u["1p0"] - published))
        changes_light.append(100.0 * (u["0p9"] / u["1p0"] - 1.0))
        changes_heavy.append(100.0 * (u["1p1"] / u["1p0"] - 1.0))
        elasticities.append(math.log(u["1p1"] / u["0p9"]) / math.log(1.1 / 0.9))
        for name, scale in sorted(WIDE.items()):
            wide = Matter("240", form, a3, scale).threshold()
            out["threshold_%s_a%s_scale_%s" % (form, a3, name)] = round(wide, 3)
            if name == "0p5":
                changes_half.append(100.0 * (wide / u["1p0"] - 1.0))
    out["threshold_published_max_abs_dev"] = round(max(deviations), 3)
    out["threshold_change_pct_lighter_10pc_smallest"] = round(max(changes_light), 1)
    out["threshold_change_pct_lighter_10pc_largest"] = round(min(changes_light), 1)
    out["threshold_change_pct_heavier_10pc_smallest"] = round(min(changes_heavy), 1)
    out["threshold_change_pct_heavier_10pc_largest"] = round(max(changes_heavy), 1)
    out["threshold_falls_when_lighter_cases"] = sum(1 for c in changes_light if c < 0)
    out["threshold_cases"] = len(changes_light)
    out["threshold_elasticity_min"] = round(min(elasticities), 2)
    out["threshold_elasticity_max"] = round(max(elasticities), 2)
    out["threshold_change_pct_halved_smallest"] = round(max(changes_half), 1)
    out["threshold_change_pct_halved_largest"] = round(min(changes_half), 1)
    out["threshold_electrons_only_u_a134"] = round(Matter("240", "u", "134", muons=False).threshold(), 3)
    # the threshold stops rising when the strange quark is made very heavy
    for a3 in ("134", "222", "310"):
        out["threshold_u_a%s_heavy_limit" % a3] = round(Matter("240", "u", a3, 1e6).threshold(), 2)

    # how heavy the strange quark must be before the threshold passes the centre of the heaviest
    # star without a condensate (weakest coupling only: at the others the threshold never gets there)
    for k0, central in sorted(PUBLISHED_NORMAL_CENTRAL.items()):
        lo, hi = 1.0, 1e3
        for _ in range(40):
            mid = math.sqrt(lo * hi)
            if Matter(k0, "u", "134", mid).threshold() < central:
                lo = mid
            else:
                hi = mid
        out["scale_threshold_reaches_normal_centre_k%s_u_a134" % k0] = round(math.sqrt(lo * hi), 1)
        out["heavy_limit_below_normal_centre_k%s_u_a222" % k0] = out["threshold_u_a222_heavy_limit"] < central

    # ---- maximum mass without a condensate
    deviations, signed = [], []
    for k0, published in sorted(PUBLISHED_NORMAL.items()):
        m = maximum_mass(k0, "134", condensate=False)[0]
        out["mmax_normal_k%s" % k0] = round(m, 3)
        deviations.append(abs(m - published))
        signed.append(m - published)

    # ---- maximum mass with a condensate: the eight published cases at the two stiffer forces,
    # three strange quark masses, both families
    done = {}

    def limit(k0, form, a3, scale):
        if (k0, form, a3, scale) not in done:
            done[(k0, form, a3, scale)] = maximum_mass(k0, a3, scale, form=form)
        return done[(k0, form, a3, scale)]

    lighter_all, heavier_all = {}, {}
    for (k0, form, a3), (published, central) in sorted(PUBLISHED_CONDENSED.items()):
        name = "k%s_%s_a%s" % (k0, form, a3)
        m = {}
        for label, s in SCALES.items():
            best, onset, dense, flat = limit(k0, form, a3, s)
            m[label] = best
            out["mmax_%s_%s" % (name, label)] = round(best, 3)
            if onset is not None:
                out["onset_family_%s_%s" % (name, label)] = round(onset, 3)
            if dense is not None:
                out["dense_family_%s_%s" % (name, label)] = round(dense, 3)
            if isinstance(flat, tuple):
                out["region_start_%s_%s" % (name, label)] = round(flat[0], 3)
            if label == "1p0":
                if onset is not None and dense is not None:
                    out["onset_minus_dense_%s" % name] = round(onset - dense, 3)
                # compare with the published star: the dense family if its central density is high
                if central > DENSE_ABOVE:
                    mine = dense
                else:
                    mine = onset if onset is not None else best
                out["benchmark_dev_%s" % name] = round(mine - published, 3)
                deviations.append(abs(mine - published))
                signed.append(mine - published)
                if (k0, form, a3) == ("240", "u", "222"):
                    out["maxwell_k240_a222_low"] = round(flat[0], 2)
                    out["maxwell_k240_a222_high"] = round(flat[1], 2)
        lighter_all[(k0, form, a3)] = m["0p9"] - m["1p0"]
        heavier_all[(k0, form, a3)] = m["1p1"] - m["1p0"]
        out["mmax_change_lighter_10pc_%s" % name] = round(lighter_all[(k0, form, a3)], 3)
        out["mmax_change_heavier_10pc_%s" % name] = round(heavier_all[(k0, form, a3)], 3)
    weakest = [c for c in lighter_all if c[2] == "134"]
    stronger = [c for c in lighter_all if c[2] == "222"]
    out["mmax_published_max_abs_dev"] = round(max(deviations), 3)
    out["mmax_published_min_dev"] = round(min(signed), 3)
    out["mmax_published_max_dev"] = round(max(signed), 3)
    out["mmax_cases"] = len(lighter_all)
    out["mmax_falls_when_lighter_cases"] = sum(1 for v in lighter_all.values() if v < 0)
    out["mmax_rises_when_lighter_cases"] = sum(1 for v in lighter_all.values() if v > 0)
    out["mmax_falls_when_heavier_cases"] = sum(1 for v in heavier_all.values() if v < 0)
    out["mmax_rises_when_heavier_cases"] = sum(1 for v in heavier_all.values() if v > 0)
    out["weakest_cases"] = len(weakest)
    out["weakest_falls_when_lighter_cases"] = sum(1 for c in weakest if lighter_all[c] < 0)
    out["weakest_rises_when_heavier_cases"] = sum(1 for c in weakest if heavier_all[c] > 0)
    out["stronger_cases"] = len(stronger)
    out["stronger_rises_when_lighter_cases"] = sum(1 for c in stronger if lighter_all[c] > 0)
    out["stronger_falls_when_heavier_cases"] = sum(1 for c in stronger if heavier_all[c] < 0)
    out["mmax_change_lighter_10pc_min"] = round(min(lighter_all.values()), 3)
    out["mmax_change_lighter_10pc_max"] = round(max(lighter_all.values()), 3)
    out["mmax_change_heavier_10pc_min"] = round(min(heavier_all.values()), 3)
    out["mmax_change_heavier_10pc_max"] = round(max(heavier_all.values()), 3)
    out["mmax_largest_move_10pc"] = round(max(abs(v) for v in list(lighter_all.values()) + list(heavier_all.values())), 3)
    drops = [out["mmax_normal_k%s" % k0] - limit(k0, "u", a3, 1.0)[0] for k0, a3 in CURVE_CASES]
    out["mmax_drop_from_condensate_min"] = round(min(drops), 3)
    out["mmax_drop_from_condensate_max"] = round(max(drops), 3)

    # ---- small steps in the one case where the two families lie within 0.01 of each other
    present = limit("180", "u", "134", 1.0)[0]
    for label, s in sorted(FINE.items()):
        best, onset, dense, flat = limit("180", "u", "134", s)
        out["mmax_k180_u_a134_%s" % label] = round(best, 4)
        out["mmax_change_k180_u_a134_%s" % label] = round(best - present, 4)
        out["onset_minus_dense_k180_u_a134_%s" % label] = round(onset - dense, 4)

    # ---- the coupling that a lattice value of the proton's strangeness content implies
    out["a3ms_from_lattice"] = round(A3MS["157"], 1)
    for k0 in ("180", "240"):
        m = {label: limit(k0, "u", "157", s)[0] for label, s in SCALES.items()}
        for label in SCALES:
            out["mmax_k%s_u_a157_%s" % (k0, label)] = round(m[label], 3)
        out["mmax_change_lighter_10pc_k%s_u_a157" % k0] = round(m["0p9"] - m["1p0"], 3)
        out["mmax_change_heavier_10pc_k%s_u_a157" % k0] = round(m["1p1"] - m["1p0"], 3)

    # ---- the stronger coupling again with the nucleon mass moved as the model's formula implies
    # (the formula gives no change at the weakest coupling)
    for k0 in ("180", "240"):
        present = limit(k0, "u", "222", 1.0)[0]
        for label, s in (("0p9", 0.9), ("1p1", 1.1)):
            shifted = maximum_mass(k0, "222", s, shift=True)[0]
            out["mmax_k%s_u_a222_%s_shift" % (k0, label)] = round(shifted, 3)
            out["mmax_change_%s_10pc_k%s_u_a222_shift" % ("lighter" if s < 1 else "heavier", k0)] = round(shifted - present, 3)

    # ---- a wide scan for the four cases with symmetry form "u"
    lowest_at, excess, valid_to, steps = [], [], [], []
    lighter_lower = lighter_higher = heavier_lower = heavier_higher = 0
    for k0, a3 in CURVE_CASES:
        name = "k%s_a%s" % (k0, a3)
        curve = []
        for s in CURVE:
            best, onset, dense, flat = limit(k0, "u", a3, s)
            if flat == "none" or (isinstance(flat, tuple) and flat[0] < REALISTIC_FROM):
                break                      # from here on the model's own rule calls the solution unrealistic
            curve.append((s, best))
            out["curve_%s_%s" % (name, tag(s))] = round(best, 3)
        present = dict(curve)[1.0]
        low_s, low_m = min(curve, key=lambda r: r[1])
        out["curve_valid_to_%s" % name] = curve[-1][0]
        out["curve_lowest_at_%s" % name] = low_s
        out["curve_lowest_%s" % name] = round(low_m, 3)
        out["curve_excess_at_present_%s" % name] = round(present - low_m, 3)
        out["curve_change_halved_%s" % name] = round(dict(curve)[0.5] - present, 3)
        out["curve_change_at_0p3_%s" % name] = round(dict(curve)[0.3] - present, 3)
        out["curve_change_at_end_%s" % name] = round(curve[-1][1] - present, 3)
        lowest_at.append(low_s)
        excess.append(present - low_m)
        valid_to.append(curve[-1][0])
        steps.extend(abs(b[1] - a[1]) for a, b in zip(curve, curve[1:]))
        below = [m for s, m in curve if s < 1.0]
        above = [m for s, m in curve if s > 1.0]
        lighter_lower += all(m < present for m in below)
        lighter_higher += all(m > present for m in below)
        heavier_lower += all(m < present for m in above)
        heavier_higher += all(m > present for m in above)
    out["curve_lowest_at_min"] = min(lowest_at)
    out["curve_lowest_at_max"] = max(lowest_at)
    out["curve_excess_at_present_min"] = round(min(excess), 3)
    out["curve_excess_at_present_max"] = round(max(excess), 3)
    out["curve_valid_to_min"] = min(valid_to)
    out["curve_largest_step"] = round(max(steps), 3)
    out["curve_lighter_always_lower_cases"] = lighter_lower
    out["curve_lighter_always_higher_cases"] = lighter_higher
    out["curve_heavier_always_lower_cases"] = heavier_lower
    out["curve_heavier_always_higher_cases"] = heavier_higher
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
