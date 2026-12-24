"""The strange quark mass and the highest neutron star mass when the strange particles in the core are hyperons.

The three kaon calculations of this ledger leave hyperons out. A review (Gal,
Hungerford and Millener 2016) reports that with hyperons in the equation of state
kaon condensation is put off to higher densities and then matters little. So the
question is asked here of hyperons.

The model is the relativistic mean field model with the baryon octet, electrons and
muons, as used by Knorren, Prakash and Ellis (1995) and by Weissenborn, Chatterjee
and Schaffner-Bielich (2012). Baryons interact through a scalar meson, the omega and
the rho, and in some cases through the phi, which couples to hyperons only. Matter
is neutral and in equilibrium under the weak interaction. Hyperons come in
continuously, so there is no mixed phase and no choice of construction.

The script first rebuilds published cases and sets its highest masses beside the
printed ones. Then it makes the strange quark lighter and heavier. The rule is this
project's: the difference between each hyperon mass and the nucleon mass goes in
proportion to the strange quark mass, which is what the quark mass expansion gives
to first order. Couplings are left as they are.

A second rule is tried beside it. A lattice calculation gives, for each baryon of
the octet, how its mass responds to the strange quark mass (its strange sigma term).
Under that rule each mass moves by its own sigma term, with or without the nucleon's.

The 2012 paper also builds nucleon parts from the saturation properties of nuclear
matter. The script does the same, tests the procedure on the two published sets it
should give back, sets four more highest masses beside printed ones, and adds one
stiffer nucleon part whose star with hyperons is heavier than the heaviest measured.

Two further parts. A scan repeats the 1995 model with hyperons repelled more and
more strongly while the binding of the Lambda is kept, to see how the response to
the strange quark mass goes away. And the fall of the limit is turned into a gain
in the number of black holes with the method of calc/black_hole_gain_lower_limit.py:
every neutron star between the new limit and the old one is counted as a black hole.

Standard library only. No input, no clock, no randomness. Prints one JSON object.
"""
import bisect
import json
import math

# ---- r-knorren-hyperon-model-inputs: nucleon coupling constants of three published sets (coupling over
# meson mass for the scalar meson, the omega and the rho, in fm, and the two scalar self-couplings b and c),
# the nucleon mass, the saturation density, and the hyperon couplings as ratios to the nucleon's
HBARC = 197.327
M_NUCLEON = 939.0
SATURATION = 0.153                  # per cubic fm
SETS = {"gm1": (3.434, 2.674, 2.100, 0.002947, -0.001070),
        "gm2": (3.025, 2.195, 2.189, 0.003478, 0.01328),
        "gm3": (3.151, 2.195, 2.189, 0.008659, -0.002421)}
UNIVERSAL = {"gm1": (0.6, 0.653, 0.6), "gm2": (0.6, 0.659, 0.6), "gm3": (0.6, 0.659, 0.6)}   # scalar, omega, rho
LAMBDA_BINDING = 28.0               # MeV, the binding of the Lambda in nuclear matter that fixes the omega ratio
BY_MASS = {"L": 1.190, "S": 1.272, "X": 1.405}    # the paper's other choice: every coupling in proportion to the mass
# ---- r-knorren-hyperon-benchmarks: the paper's highest masses in solar masses and the central densities of
# those stars in units of the saturation density, without hyperons and with them
PRINTED_NUCLEONS = {"gm1": (2.346, 5.70), "gm2": (2.064, 6.58), "gm3": (2.005, 7.14)}
PRINTED_HYPERONS = {"gm1": (1.776, 6.53), "gm2": (1.655, 6.96), "gm3": (1.544, 7.98)}
PRINTED_BY_MASS_GM2 = 2.04
# ---- r-weissenborn-hyperon-phi-model: couplings of the hyperons to the vector mesons from the quark model
# (omega: Lambda and Sigma 2/3, Xi 1/3 of the nucleon's; rho in proportion to isospin; phi: Lambda and Sigma
# -sqrt(2)/3, Xi -2 sqrt(2)/3 of the nucleon's omega coupling), scalar couplings fixed by the depth of each
# hyperon's potential in nuclear matter in MeV (Lambda, Sigma, Xi), and the highest masses printed for the
# first nucleon set without the phi and with it
QUARK_OMEGA = {"L": 2.0 / 3.0, "S": 2.0 / 3.0, "X": 1.0 / 3.0}
QUARK_PHI = {"L": -math.sqrt(2.0) / 3.0, "S": -math.sqrt(2.0) / 3.0, "X": -2.0 * math.sqrt(2.0) / 3.0}
DEPTHS_FIGURE = (-30.0, 40.0, -28.0)     # the depths of the paper's first two figures
DEPTHS_ADOPTED = (-30.0, 30.0, -18.0)    # the paper's p. 7: about -30 for the Lambda, +30 and -18 "generally adopted"
PRINTED_QUARK_GM1 = 1.75
PRINTED_QUARK_PHI_GM1 = 1.96
# the same record, its body: with the Sigma potential at +30 MeV the paper prints 1.69 for a Xi potential of
# -40 MeV, 1.92 for +40 MeV, and 2.04 for +40 MeV with the phi, all for the first nucleon set
PRINTED_XI = {"quark_gm1_xi_minus_40": 1.69, "quark_gm1_xi_plus_40": 1.92, "quark_phi_gm1_xi_plus_40": 2.04}
# ---- r-weissenborn-effective-mass-scan: the 2012 paper derives nucleon couplings from the saturation density
# above, the binding energy per nucleon and the asymmetry coefficient (MeV), with the effective mass and the
# compression modulus (MeV) varied. GM1 is the member (0.70, 300) and GM3 the member (0.78, 240). At an
# effective mass of 0.8 it prints highest masses of 1.87 to 2.01 for nucleons and about 1.39 to 1.63 with
# hyperons, over compression moduli from 200 to 300. Which end goes with which modulus is this project's reading.
BINDING, ASYMMETRY = -16.3, 32.5
PUBLISHED_MEMBERS = {"gm1": (0.70, 300.0), "gm3": (0.78, 240.0)}
FAMILY = {"m80_k200": (0.80, 200.0), "m80_k300": (0.80, 300.0), "m65_k300": (0.65, 300.0)}
PRINTED_FAMILY_NUCLEONS = {"m80_k200": 1.87, "m80_k300": 2.01}
PRINTED_FAMILY_HYPERONS = {"m80_k200": 1.39, "m80_k300": 1.63}
# ---- r-shanahan-hyperon-sigma-terms: strange sigma term over the baryon mass, for the nucleon, Lambda, Sigma, Xi
SIGMA_S_LATTICE = {"N": 0.022, "L": 0.141, "S": 0.172, "X": 0.239}
# ---- r-alexandrou-strange-sigma-term: the part of the nucleon mass that comes from the strange quark, MeV
SIGMA_S = 45.6

# ---- what a lower limit is worth in black holes, with the inputs and the method of calc/black_hole_gain_lower_limit.py
# (mean, dispersion) of fitted normal distributions of neutron star masses, solar masses
POPULATIONS = {"double": (1.33, 0.09),                    # r-ozel-freire-mass-distributions
               "slow": (1.49, 0.19),                      # r-ozel-freire-mass-distributions
               "recycled": (1.54, 0.23),                  # r-ozel-freire-mass-distributions
               "near_birth_2012": (1.28, 0.24),           # r-ozel-2012-birth-masses
               "near_birth_2012_second": (1.24, 0.20)}    # r-ozel-2012-second-fit
# r-heger-remnants-by-metallicity: percentages of massive single stars that leave (neutron star, black hole)
REMNANTS = {"high": (87.0, 13.0), "low": (75.0, 25.0)}

# ---- not given in the papers: standard values, MeV
M_HYPERON = {"L": 1115.7, "S": 1193.2, "X": 1318.3}     # averages over charge states
M_MUON, M_OMEGA, M_PHI = 105.66, 782.7, 1019.5
MEVFM3_TO_KM2 = 1.32383e-6          # G/c^4 times 1 MeV per cubic fm, in km^-2
MSUN_KM = 1.4766

# ---- this script's choices
# name: nucleon set, hyperon couplings, phi meson, potential depths
CASES = {"universal_gm1": ("gm1", "universal", False, None),
         "universal_gm2": ("gm2", "universal", False, None),
         "universal_gm3": ("gm3", "universal", False, None),
         "by_mass_gm2": ("gm2", "by_mass", False, None),
         "quark_gm1": ("gm1", "quark", False, DEPTHS_FIGURE),
         "quark_phi_gm1": ("gm1", "quark", True, DEPTHS_FIGURE),
         "quark_phi_adopted_gm1": ("gm1", "quark", True, DEPTHS_ADOPTED),
         "quark_phi_adopted_gm3": ("gm3", "quark", True, DEPTHS_ADOPTED)}
PHI_CASES = ("quark_phi_gm1", "quark_phi_adopted_gm1", "quark_phi_adopted_gm3")
# the 2012 paper varies the depth of the Sigma potential and does not say which value its 1.75 belongs to
SIDE_CASES = {"quark_gm1_sigma_depth_0": ("gm1", "quark", False, (-30.0, 0.0, -28.0)),
              "quark_gm1_sigma_depth_minus_40": ("gm1", "quark", False, (-30.0, -40.0, -28.0))}
# a scan of how strongly hyperons are repelled: the scalar ratio of the 1995 paper, 0.6, is replaced by each of
# these, and the omega ratio follows from the binding of the Lambda, so every step keeps that binding
SCAN_RATIOS = (0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2)
SCAN_SETS = ("gm1", "gm3")
SCAN_CASES = {"scan_%s_%s" % (name, ("%.1f" % ratio).replace(".", "p")): (name, "bound", False, ratio)
              for name in SCAN_SETS for ratio in SCAN_RATIOS}
SCAN_FLAT = 5e-5                    # solar masses: a change smaller than this counts as none
# further cases of the 2012 paper that have a printed mass: the Xi potential at -40 and +40 MeV
XI_CASES = {"quark_gm1_xi_minus_40": ("gm1", "quark", False, (-30.0, 30.0, -40.0)),
            "quark_gm1_xi_plus_40": ("gm1", "quark", False, (-30.0, 30.0, 40.0)),
            "quark_phi_gm1_xi_plus_40": ("gm1", "quark", True, (-30.0, 30.0, 40.0))}
# members of the 2012 paper's family of nucleon parts. The paper does not name the hyperon potentials of that
# part of its study. The ones of its p. 7 are used here, which is this script's choice: the paper also works
# with -28 for the Xi. The last two are this script's stiffer case, without and with the phi.
FAMILY_CASES = {"quark_adopted_m80_k200": ("m80_k200", "quark", False, DEPTHS_ADOPTED),
                "quark_adopted_m80_k300": ("m80_k300", "quark", False, DEPTHS_ADOPTED),
                "quark_adopted_m65_k300": ("m65_k300", "quark", False, DEPTHS_ADOPTED),
                "quark_phi_adopted_m65_k300": ("m65_k300", "quark", True, DEPTHS_ADOPTED)}
STIFF_CASES = ("quark_adopted_m65_k300", "quark_phi_adopted_m65_k300")
# the cases with plentiful hyperons whose limit is not below the 1.937 measured by radio timing, and the samples
# that stand for masses at birth; the other two samples hold stars that have gained mass since
GAIN_CASES = ("quark_phi_gm1", "quark_phi_adopted_gm1", "quark_phi_adopted_m65_k300")
BIRTH_SAMPLES = ("double", "near_birth_2012", "near_birth_2012_second")
CURVE = (0.5, 0.7, 0.9, 1.0, 1.1, 1.3, 1.5, 2.0, 3.0)     # strange quark mass over its present value
DENSITIES = [0.1 * (12.0 / 0.1) ** (i / 259) for i in range(260)]   # in saturation densities
PRESENT = 1e-4                      # a species counts as present above this share of the saturation density

PI2 = math.pi ** 2
H3 = HBARC ** 3
N0 = SATURATION * H3                # MeV^3
# name, family, charge, isospin projection, strangeness
BARYONS = (("n", "N", 0, -0.5, 0), ("p", "N", 1, 0.5, 0), ("lambda", "L", 0, 0.0, 1),
           ("sigma_plus", "S", 1, 1.0, 1), ("sigma_zero", "S", 0, 0.0, 1), ("sigma_minus", "S", -1, -1.0, 1),
           ("xi_zero", "X", 0, 0.5, 2), ("xi_minus", "X", -1, -0.5, 2))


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
    """Number density, pressure and energy density of electrons and muons at chemical potential mu."""
    n, p, e = mu ** 3 / (3 * PI2), mu ** 4 / (12 * PI2), mu ** 4 / (4 * PI2)
    if abs(mu) > M_MUON:
        f = fermi(math.sqrt(mu * mu - M_MUON ** 2), M_MUON)
        n, p, e = n + math.copysign(f[3], mu), p + f[1], e + f[0]
    return n, p, e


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


def derive(mstar, compression):
    """Nucleon couplings in the form of SETS from the saturation properties: density, binding energy,
    effective mass, compression modulus and asymmetry coefficient. The conditions are the scalar field
    equation, the energy, zero pressure and the compression modulus, all at the saturation density. With the
    effective mass given they are linear in the three constants of the scalar potential."""
    kf = (1.5 * PI2 * N0) ** (1 / 3)
    ms = mstar * M_NUCLEON
    x = M_NUCLEON - ms
    ef = math.sqrt(kf * kf + ms * ms)
    gom = (M_NUCLEON + BINDING - ef) / N0                   # zero pressure: the chemical potential is the energy per nucleon
    f = fermi(kf, ms)
    potential = N0 * (M_NUCLEON + BINDING) - 2 * f[0] - 0.5 * gom * N0 * N0
    grho = 8 * (ASYMMETRY - kf * kf / (6 * ef)) / N0
    h = 1e-5
    drs_dk = 2 * (fermi(kf * (1 + h), ms)[2] - fermi(kf * (1 - h), ms)[2]) / (2 * h * kf)
    drs_dm = 2 * (fermi(kf, ms * (1 + h))[2] - fermi(kf, ms * (1 - h))[2]) / (2 * h * ms)
    dk_dn = kf / (3 * N0)
    dx_dn = (kf * dk_dn - ef * (compression / (9 * N0) - gom)) / ms     # from the compression modulus
    slope = drs_dk * dk_dn / dx_dn - drs_dm                             # derivative of the scalar potential's slope
    a, bm, c = linear([[x, x * x, x ** 3], [x * x / 2, x ** 3 / 3, x ** 4 / 4], [1.0, 2 * x, 3 * x * x]],
                      [2 * f[2], potential, slope])
    return (HBARC / math.sqrt(a), HBARC * math.sqrt(gom), HBARC * math.sqrt(grho), bm / M_NUCLEON, c)


class Matter:
    """Neutral matter of the baryon octet and leptons in equilibrium. The unknowns of a state are the neutron
    and electron chemical potentials and the potentials x (scalar), v (omega), rr (rho) and ph (phi), in MeV."""

    def __init__(self, case, scale=1.0, hyperons=True, nucleon_moves=False, phi_moves=False, rule="difference",
                 couplings_follow=False):
        name, scheme, phi, depths = (CASES.get(case) or SIDE_CASES.get(case) or SCAN_CASES.get(case)
                                     or XI_CASES.get(case) or FAMILY_CASES[case])
        gs, gw, gr, b, c = SETS[name] if name in SETS else derive(*FAMILY[name])
        self.a = (HBARC / gs) ** 2                  # scalar meson: (mass over coupling)^2, in MeV^2
        self.bm, self.c = b * M_NUCLEON, c
        self.gom = (gw / HBARC) ** 2                # omega: (coupling over mass)^2
        self.grho = (gr / HBARC) ** 2               # rho
        m_phi = M_OMEGA + (scale if phi_moves else 1.0) * (M_PHI - M_OMEGA)
        self.gphi = self.gom * (M_OMEGA / m_phi) ** 2
        self.phi = phi
        self.sat = self.saturation()
        if rule == "lattice":
            # the second rule: each mass moves by its own strange sigma term, the nucleon's only if asked
            sigma = {"N": SIGMA_S_LATTICE["N"] * M_NUCLEON}
            sigma.update({fam: SIGMA_S_LATTICE[fam] * M_HYPERON[fam] for fam in "LSX"})
            shift = sigma["N"] * (scale - 1.0) if nucleon_moves else 0.0
            self.mass = {"N": M_NUCLEON + shift}
            for fam in "LSX":
                self.mass[fam] = M_HYPERON[fam] + shift + (sigma[fam] - sigma["N"]) * (scale - 1.0)
        else:
            shift = SIGMA_S * (scale - 1.0) if nucleon_moves else 0.0
            self.mass = {"N": M_NUCLEON + shift}
            for fam in "LSX":
                # the rule: the hyperon's mass above the nucleon's goes in proportion to the strange quark mass
                self.mass[fam] = M_NUCLEON + shift + scale * (M_HYPERON[fam] - M_NUCLEON)
        one = {"N": 1.0}
        self.xs, self.xw, self.xr, self.yp = dict(one), dict(one), dict(one), {"N": 0.0, "L": 0.0, "S": 0.0, "X": 0.0}
        for i, fam in enumerate("LSX"):
            if scheme == "universal":
                self.xs[fam], self.xw[fam], self.xr[fam] = UNIVERSAL[name]
            elif scheme == "by_mass":
                # the printed ratios, or ratios that follow the masses as the masses are moved
                ratio = BY_MASS[fam] * (self.mass[fam] / self.mass["N"]) / (M_HYPERON[fam] / M_NUCLEON) if couplings_follow else BY_MASS[fam]
                self.xs[fam] = self.xw[fam] = self.xr[fam] = ratio
            elif scheme == "bound":
                # another scalar ratio, with the omega ratio set by the 28 MeV binding of the Lambda as in the 1995 paper
                self.xs[fam] = self.xr[fam] = depths
                self.xw[fam] = (depths * self.sat["x"] - LAMBDA_BINDING) / self.sat["v"]
            else:
                self.xw[fam], self.xr[fam] = QUARK_OMEGA[fam], 1.0
                self.yp[fam] = QUARK_PHI[fam] if phi else 0.0
                self.xs[fam] = (self.xw[fam] * self.sat["v"] - depths[i]) / self.sat["x"]
        self.depth = {fam: self.xw[fam] * self.sat["v"] - self.xs[fam] * self.sat["x"] for fam in "LSX"}
        self.species = [bb for bb in BARYONS if hyperons or bb[1] == "N"]

    def scalar(self, x):
        return self.a * x + self.bm * x * x + self.c * x ** 3

    def potential(self, x):
        return 0.5 * self.a * x * x + self.bm * x ** 3 / 3 + self.c * x ** 4 / 4

    def symmetric(self, nb):
        """Symmetric nuclear matter at baryon density nb: scalar potential, pressure and energy density."""
        kf = (1.5 * PI2 * nb) ** (1 / 3)
        x = 250.0
        for _ in range(100):
            h = 1e-4
            fx = self.scalar(x) - 2 * fermi(kf, M_NUCLEON - x)[2]
            d = (self.scalar(x + h) - 2 * fermi(kf, M_NUCLEON - x - h)[2] - fx) / h
            x -= fx / d
        f = fermi(kf, M_NUCLEON - x)
        v = self.gom * nb
        return x, 2 * f[1] - self.potential(x) + 0.5 * v * v / self.gom, 2 * f[0] + self.potential(x) + 0.5 * v * v / self.gom

    def saturation(self):
        x, p, e = self.symmetric(N0)
        kf = (1.5 * PI2 * N0) ** (1 / 3)
        ef = math.sqrt(kf * kf + (M_NUCLEON - x) ** 2)
        d = 1e-4
        return {"x": x, "v": self.gom * N0, "mstar": (M_NUCLEON - x) / M_NUCLEON, "binding": e / N0 - M_NUCLEON,
                "symmetry": kf * kf / (6 * ef) + self.grho * N0 / 8, "pressure": p / H3,
                "compression": 9 * (self.symmetric(N0 * (1 + d))[1] - self.symmetric(N0 * (1 - d))[1]) / (2 * d * N0)}

    def sums(self, mun, mue, x, v, rr, ph):
        dens = {}
        rs = nv = nr = nph = q = nb = strange = ekin = pkin = 0.0
        for name, fam, ch, t3, s in self.species:
            ms = self.mass[fam] - self.xs[fam] * x
            ef = mun - ch * mue - self.xw[fam] * v - self.xr[fam] * t3 * rr - self.yp[fam] * ph
            k2 = ef * ef - ms * ms
            if k2 > 0 and ef > 0:
                f = fermi(math.sqrt(k2), ms)
                dens[name] = f[3]
                rs += self.xs[fam] * f[2]
                nv += self.xw[fam] * f[3]
                nr += self.xr[fam] * t3 * f[3]
                nph += self.yp[fam] * f[3]
                q += ch * f[3]
                nb += f[3]
                strange += s * f[3]
                ekin += f[0]
                pkin += f[1]
        return dens, rs, nv, nr, nph, q, nb, strange, ekin, pkin

    def solve(self, nbt, guess):
        """The neutral state in equilibrium at baryon density nbt, or None."""
        def fun(z):
            ph = z[5] if self.phi else 0.0
            dens, rs, nv, nr, nph, q, nb, strange, ekin, pkin = self.sums(z[0], z[1], z[2], z[3], z[4], ph)
            out = [(self.scalar(z[2]) - rs) / N0, (z[3] - self.gom * nv) / 100.0, (z[4] - self.grho * nr) / 100.0,
                   (q - leptons(z[1])[0]) / N0, (nb - nbt) / N0]
            if self.phi:
                out.append((ph - self.gphi * nph) / 100.0)
            return out

        z = newton(fun, guess, [50.0, 50.0, 50.0, 50.0, 30.0] + ([30.0] if self.phi else []))
        if z is None:
            return None
        mun, mue, x, v, rr = z[:5]
        ph = z[5] if self.phi else 0.0
        dens, rs, nv, nr, nph, q, nb, strange, ekin, pkin = self.sums(mun, mue, x, v, rr, ph)
        nl, pl, el = leptons(mue)
        vector = 0.5 * v * v / self.gom + 0.5 * rr * rr / self.grho + (0.5 * ph * ph / self.gphi if self.phi else 0.0)
        p = vector - self.potential(x) + pkin + pl
        return {"z": z, "mun": mun, "nb": nb, "p": p, "e": self.potential(x) + vector + ekin + el,
                "e_identity": mun * nb - p, "dens": dens, "strange": strange / nb,
                "mstar": (self.mass["N"] - x) / self.mass["N"]}

    def table(self):
        """States on the grid of densities, up to where the nucleon's effective mass nears zero or no state is found."""
        guess = [M_NUCLEON + 5.0, 100.0, 30.0, 20.0, -10.0] + ([0.0] if self.phi else [])
        out = []
        for u in DENSITIES:
            s = self.solve(u * N0, guess)
            if s is None or s["mstar"] < 0.02:
                break
            guess = s["z"]
            s["u"] = u
            out.append(s)
        return out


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


def run(case, scale=1.0, **options):
    """Highest mass and what the heaviest star is made of, for one case and one strange quark mass."""
    matter = Matter(case, scale, **options)
    table = matter.table()
    # the pressure must rise along the table for a star to be built on it
    rising = all(table[i + 1]["p"] > table[i]["p"] for i in range(len(table) - 1))
    star = Star([s["e"] / H3 for s in table], [s["p"] / H3 for s in table])
    best, where, at_edge = star.maximum()
    centre = min(table, key=lambda s: abs(s["p"] / H3 - where))
    onset = {}
    for s in table:
        for name, n in s["dens"].items():
            if name not in onset and n > PRESENT * N0:
                onset[name] = s["u"]
    slope_dev = 0.0
    for i in range(1, len(table) - 1):
        d = (table[i + 1]["p"] - table[i - 1]["p"]) / (table[i + 1]["mun"] - table[i - 1]["mun"])
        slope_dev = max(slope_dev, abs(d / table[i]["nb"] - 1.0))
    why = None
    if not rising:
        why = "pressure not rising"
    elif at_edge:
        why = "nucleon effective mass reaches zero" if len(table) < len(DENSITIES) else "end of the density grid"
    return {"mass": best, "usable": rising and not at_edge, "why": why, "centre": centre, "onset": onset, "matter": matter,
            "table_end": table[-1]["u"], "ended_early": len(table) < len(DENSITIES),
            "identity_dev": max(abs(s["e"] / s["e_identity"] - 1.0) for s in table), "slope_dev": slope_dev}


def tag(scale):
    return ("%.1f" % scale).replace(".", "p")


def main():
    out = {}
    runs = unusable = 0
    identity = slope = 0.0

    def do(case, scale=1.0, **options):
        nonlocal runs, unusable, identity, slope
        r = run(case, scale, **options)
        runs += 1
        unusable += 0 if r["usable"] else 1
        identity, slope = max(identity, r["identity_dev"]), max(slope, r["slope_dev"])
        return r

    # ---- the nucleon sets: what the published constants give at saturation
    for name in SETS:
        sat = Matter("universal_" + name).sat
        out["%s_binding" % name] = round(sat["binding"], 2)
        out["%s_effective_mass" % name] = round(sat["mstar"], 3)
        out["%s_symmetry_energy" % name] = round(sat["symmetry"], 2)
        out["%s_compression" % name] = round(sat["compression"], 1)
        out["%s_scalar_potential" % name] = round(sat["x"], 1)
        out["%s_vector_potential" % name] = round(sat["v"], 1)
        out["%s_pressure_at_saturation" % name] = round(sat["pressure"], 3)

    # ---- the derivation of nucleon parts from saturation properties: does it give back the two published sets,
    # and do the derived sets have the properties they were derived from
    for name, (mstar, compression) in PUBLISHED_MEMBERS.items():
        mine = derive(mstar, compression)
        out["derived_couplings_largest_relative_gap_" + name] = round(max(abs(a / b - 1.0) for a, b in zip(mine, SETS[name])), 4)
    for name, (mstar, compression) in FAMILY.items():
        sat = Matter("quark_adopted_" + name).sat
        out["%s_binding" % name] = round(sat["binding"], 2)
        out["%s_effective_mass" % name] = round(sat["mstar"], 3)
        out["%s_symmetry_energy" % name] = round(sat["symmetry"], 2)
        out["%s_compression" % name] = round(sat["compression"], 1)
        out["%s_pressure_at_saturation" % name] = round(sat["pressure"], 3)

    # ---- the rebuilt model against the printed masses
    gaps, gaps_2012 = [], []

    def beside(key, mine, printed, paper=1995):
        out["printed_" + key], out["rebuilt_" + key] = printed, round(mine, 3)
        (gaps if paper == 1995 else gaps_2012).append(mine - printed)

    without = {}
    for name in SETS:
        r = do("universal_" + name, hyperons=False)
        without[name] = r["mass"]
        beside("without_hyperons_" + name, r["mass"], PRINTED_NUCLEONS[name][0])
        out["printed_centre_density_without_hyperons_" + name] = PRINTED_NUCLEONS[name][1]
        out["rebuilt_centre_density_without_hyperons_" + name] = round(r["centre"]["u"], 2)
    base = {case: do(case) for case in CASES}
    for name in SETS:
        r = base["universal_" + name]
        beside("universal_" + name, r["mass"], PRINTED_HYPERONS[name][0])
        out["printed_centre_density_universal_" + name] = PRINTED_HYPERONS[name][1]
        out["rebuilt_centre_density_universal_" + name] = round(r["centre"]["u"], 2)
    beside("by_mass_gm2", base["by_mass_gm2"]["mass"], PRINTED_BY_MASS_GM2)
    beside("quark_gm1", base["quark_gm1"]["mass"], PRINTED_QUARK_GM1, 2012)
    beside("quark_phi_gm1", base["quark_phi_gm1"]["mass"], PRINTED_QUARK_PHI_GM1, 2012)
    for case, printed in PRINTED_XI.items():
        beside(case, do(case)["mass"], printed, 2012)
    family = {case: do(case) for case in FAMILY_CASES}
    for name in PRINTED_FAMILY_NUCLEONS:
        r = do("quark_adopted_" + name, hyperons=False)
        beside("without_hyperons_" + name, r["mass"], PRINTED_FAMILY_NUCLEONS[name], 2012)
        beside("quark_adopted_" + name, family["quark_adopted_" + name]["mass"], PRINTED_FAMILY_HYPERONS[name], 2012)
        out["usable_family_" + name] = r["usable"] and family["quark_adopted_" + name]["usable"]
    for case in SIDE_CASES:
        out["rebuilt_" + case] = round(do(case)["mass"], 3)
    out["printed_masses_compared_1995"], out["printed_masses_compared_2012"] = len(gaps), len(gaps_2012)
    out["rebuilt_minus_printed_1995_smallest"] = round(min(gaps), 3)
    out["rebuilt_minus_printed_1995_largest"] = round(max(gaps), 3)
    out["rebuilt_minus_printed_2012_smallest"] = round(min(gaps_2012), 3)
    out["rebuilt_minus_printed_2012_largest"] = round(max(gaps_2012), 3)

    # ---- every case at the present strange quark mass
    for case, r in base.items():
        out["mmax_" + case] = round(r["mass"], 3)
        out["mmax_without_hyperons_" + case] = round(without[CASES[case][0]], 3)
        out["centre_density_" + case] = round(r["centre"]["u"], 2)
        out["centre_strangeness_per_baryon_" + case] = round(r["centre"]["strange"], 3)
        out["centre_effective_mass_" + case] = round(r["centre"]["mstar"], 2)
        first = min((u, name) for name, u in r["onset"].items() if name not in ("n", "p")) if len(r["onset"]) > 2 else None
        out["first_hyperon_" + case] = first[1] if first else "none"
        out["first_hyperon_density_" + case] = round(first[0], 2) if first else None
        for fam, label in (("L", "lambda"), ("S", "sigma"), ("X", "xi")):
            out["potential_depth_%s_%s" % (label, case)] = round(r["matter"].depth[fam], 1)

    # ---- the strange quark 10% lighter and 10% heavier
    lighter, heavier = [], []
    for case in CASES:
        lo, hi = do(case, 0.9), do(case, 1.1)
        dl, dh = lo["mass"] - base[case]["mass"], hi["mass"] - base[case]["mass"]
        out["change_lighter_10pc_" + case], out["change_heavier_10pc_" + case] = round(dl, 4), round(dh, 4)
        lighter.append(dl)
        heavier.append(dh)
        lo_first = min((u, name) for name, u in lo["onset"].items() if name not in ("n", "p"))
        out["first_hyperon_density_lighter_10pc_" + case] = round(lo_first[0], 2)
    out["cases"] = len(CASES)
    out["falls_when_lighter_cases"] = sum(1 for d in lighter if d < 0)
    out["rises_when_heavier_cases"] = sum(1 for d in heavier if d > 0)
    out["change_lighter_10pc_smallest"] = round(max(lighter), 4)
    out["change_lighter_10pc_largest"] = round(min(lighter), 4)
    out["change_heavier_10pc_smallest"] = round(min(heavier), 4)
    out["change_heavier_10pc_largest"] = round(max(heavier), 4)

    # ---- the same with the nucleon mass moved as well, and with the mass of the phi moved
    moved = []
    for case in CASES:
        lo, hi = do(case, 0.9, nucleon_moves=True), do(case, 1.1, nucleon_moves=True)
        mid = do(case, 1.0, nucleon_moves=True)
        out["change_lighter_10pc_%s_with_nucleon_mass" % case] = round(lo["mass"] - mid["mass"], 4)
        out["change_heavier_10pc_%s_with_nucleon_mass" % case] = round(hi["mass"] - mid["mass"], 4)
        moved.append(lo["mass"] - mid["mass"])
    out["falls_when_lighter_cases_with_nucleon_mass"] = sum(1 for d in moved if d < 0)
    for name in SETS:           # what the nucleon mass alone does, in stars without hyperons
        lo = do("universal_" + name, 0.9, hyperons=False, nucleon_moves=True)
        out["change_lighter_10pc_without_hyperons_with_nucleon_mass_" + name] = round(lo["mass"] - without[name], 4)
    phi = []
    for case in PHI_CASES:
        lo, hi = do(case, 0.9, phi_moves=True), do(case, 1.1, phi_moves=True)
        out["change_lighter_10pc_%s_phi_moves" % case] = round(lo["mass"] - base[case]["mass"], 4)
        out["change_heavier_10pc_%s_phi_moves" % case] = round(hi["mass"] - base[case]["mass"], 4)
        phi.append(lo["mass"] - base[case]["mass"])
    out["phi_cases"] = len(PHI_CASES)
    out["falls_when_lighter_cases_phi_moves"] = sum(1 for d in phi if d < 0)

    # ---- the second rule: every baryon moves by its own strange sigma term from the lattice
    lattice, lattice_moved = [], []
    for case in CASES:
        lo, hi = do(case, 0.9, rule="lattice"), do(case, 1.1, rule="lattice")
        lo_moved = do(case, 0.9, rule="lattice", nucleon_moves=True)
        out["change_lighter_10pc_%s_lattice_rule" % case] = round(lo["mass"] - base[case]["mass"], 4)
        out["change_heavier_10pc_%s_lattice_rule" % case] = round(hi["mass"] - base[case]["mass"], 4)
        out["change_lighter_10pc_%s_lattice_rule_with_nucleon_mass" % case] = round(lo_moved["mass"] - base[case]["mass"], 4)
        lattice.append(lo["mass"] - base[case]["mass"])
        lattice_moved.append(lo_moved["mass"] - base[case]["mass"])
    out["falls_when_lighter_cases_lattice_rule"] = sum(1 for d in lattice if d < -SCAN_FLAT)
    out["no_change_when_lighter_cases_lattice_rule"] = sum(1 for d in lattice if abs(d) <= SCAN_FLAT)
    out["falls_when_lighter_cases_lattice_rule_with_nucleon_mass"] = sum(1 for d in lattice_moved if d < -SCAN_FLAT)
    out["rises_when_lighter_cases_lattice_rule_with_nucleon_mass"] = sum(1 for d in lattice_moved if d > SCAN_FLAT)
    for name in SETS:           # what the nucleon mass alone does under this rule, in stars without hyperons
        lo = do("universal_" + name, 0.9, hyperons=False, nucleon_moves=True, rule="lattice")
        out["change_lighter_10pc_without_hyperons_lattice_rule_with_nucleon_mass_" + name] = round(lo["mass"] - without[name], 4)
    for fam, label in (("L", "lambda"), ("S", "sigma"), ("X", "xi")):
        out["lattice_slope_over_first_rule_" + label] = round(
            (SIGMA_S_LATTICE[fam] * M_HYPERON[fam] - SIGMA_S_LATTICE["N"] * M_NUCLEON) / (M_HYPERON[fam] - M_NUCLEON), 3)
    out["lattice_nucleon_sigma_term"] = round(SIGMA_S_LATTICE["N"] * M_NUCLEON, 1)

    # ---- couplings in proportion to the mass, taken at their word: the couplings follow the masses
    for label, s in (("lighter_10pc", 0.9), ("half_mass", 0.5)):
        r = do("by_mass_gm2", s, couplings_follow=True)
        out["change_%s_by_mass_gm2_couplings_follow" % label] = round(r["mass"] - base["by_mass_gm2"]["mass"], 4) if r["usable"] else None

    # ---- the stiffer nucleon part
    for case in STIFF_CASES:
        r = family[case]
        nuc = do(case, hyperons=False)
        lo, hi, half = do(case, 0.9), do(case, 1.1), do(case, 0.5)
        lo_moved = do(case, 0.9, nucleon_moves=True)
        lo_lattice, lo_lattice_moved = do(case, 0.9, rule="lattice"), do(case, 0.9, rule="lattice", nucleon_moves=True)
        out["mmax_" + case] = round(r["mass"], 3)
        out["mmax_without_hyperons_" + case] = round(nuc["mass"], 3)
        out["usable_" + case] = all(x["usable"] for x in (r, nuc, lo, hi, lo_moved, lo_lattice, lo_lattice_moved))
        out["centre_density_" + case] = round(r["centre"]["u"], 2)
        out["table_end_" + case] = round(r["table_end"], 2)
        out["centre_strangeness_per_baryon_" + case] = round(r["centre"]["strange"], 3)
        out["change_lighter_10pc_" + case] = round(lo["mass"] - r["mass"], 4)
        out["change_heavier_10pc_" + case] = round(hi["mass"] - r["mass"], 4)
        out["change_half_mass_" + case] = round(half["mass"] - r["mass"], 4) if half["usable"] else None
        out["change_lighter_10pc_%s_with_nucleon_mass" % case] = round(lo_moved["mass"] - r["mass"], 4)
        out["change_lighter_10pc_%s_lattice_rule" % case] = round(lo_lattice["mass"] - r["mass"], 4)
        out["change_lighter_10pc_%s_lattice_rule_with_nucleon_mass" % case] = round(lo_lattice_moved["mass"] - r["mass"], 4)

    # ---- a wide range of strange quark masses
    always = kept = dropped = 0
    for case in CASES:
        pts = []
        for s in CURVE:
            r = base[case] if s == 1.0 else do(case, s)
            if r["usable"]:
                pts.append((s, r["mass"]))
                out["curve_%s_%s" % (case, tag(s))] = round(r["mass"], 3)
                out["curve_strangeness_%s_%s" % (case, tag(s))] = round(r["centre"]["strange"], 3)
                out["curve_centre_density_%s_%s" % (case, tag(s))] = round(r["centre"]["u"], 2)
                out["curve_centre_effective_mass_%s_%s" % (case, tag(s))] = round(r["centre"]["mstar"], 3)
                kept += 1
            else:
                out["curve_dropped_%s_%s" % (case, tag(s))] = r["why"]
                dropped += 1
        out["curve_from_" + case], out["curve_to_" + case] = pts[0][0], pts[-1][0]
        out["curve_range_" + case] = round(pts[-1][1] - pts[0][1], 3)
        always += 1 if all(pts[i + 1][1] > pts[i][1] - 5e-5 for i in range(len(pts) - 1)) else 0
        out["curve_end_below_without_hyperons_" + case] = round(without[CASES[case][0]] - pts[-1][1], 4)
    out["curve_never_falling_with_strange_mass_cases"] = always
    out["curve_runs_kept"], out["curve_runs_dropped"] = kept, dropped

    # ---- the scan of how strongly hyperons are repelled
    falls = flat = rises = falls_moved = rises_moved = half_falls = half_rises = half_dropped = 0
    for name in SCAN_SETS:
        for ratio in SCAN_RATIOS:
            key = "%s_%s" % (name, tag(ratio))
            case = "scan_" + key
            mid, lo, half = do(case), do(case, 0.9), do(case, 0.5)
            mid_moved, lo_moved = do(case, 1.0, nucleon_moves=True), do(case, 0.9, nucleon_moves=True)
            change = lo["mass"] - mid["mass"]
            out["scan_omega_ratio_" + key] = round(mid["matter"].xw["L"], 3)
            out["scan_mmax_" + key] = round(mid["mass"], 3)
            out["scan_lowering_by_hyperons_" + key] = round(without[name] - mid["mass"], 3)
            out["scan_centre_strangeness_per_baryon_" + key] = round(mid["centre"]["strange"], 3)
            out["scan_change_lighter_10pc_" + key] = round(change, 4)
            out["scan_change_lighter_10pc_with_nucleon_mass_" + key] = round(lo_moved["mass"] - mid_moved["mass"], 4)
            out["scan_change_half_mass_" + key] = round(half["mass"] - mid["mass"], 4) if half["usable"] else None
            falls += 1 if change < -SCAN_FLAT else 0
            rises += 1 if change > SCAN_FLAT else 0
            flat += 1 if abs(change) <= SCAN_FLAT else 0
            falls_moved += 1 if lo_moved["mass"] - mid_moved["mass"] < -SCAN_FLAT else 0
            rises_moved += 1 if lo_moved["mass"] - mid_moved["mass"] > SCAN_FLAT else 0
            half_dropped += 0 if half["usable"] else 1
            half_falls += 1 if half["usable"] and half["mass"] - mid["mass"] < -SCAN_FLAT else 0
            half_rises += 1 if half["usable"] and half["mass"] - mid["mass"] > SCAN_FLAT else 0
    out["scan_cases"] = len(SCAN_SETS) * len(SCAN_RATIOS)
    out["scan_falls_when_lighter_cases"] = falls
    out["scan_no_change_cases"] = flat
    out["scan_rises_when_lighter_cases"] = rises
    out["scan_falls_when_lighter_cases_with_nucleon_mass"] = falls_moved
    out["scan_rises_when_lighter_cases_with_nucleon_mass"] = rises_moved
    out["scan_falls_at_half_mass_cases"] = half_falls
    out["scan_rises_at_half_mass_cases"] = half_rises
    out["scan_not_usable_at_half_mass_cases"] = half_dropped

    # ---- what the fall of the limit is worth in black holes: every neutron star between the new and the old limit
    # becomes a black hole, so the number of black holes from massive stars grows by 1 + share * (neutron stars / black holes)
    def share_above(limit, mean, sd):
        return 0.5 * (1.0 - math.erf((limit - mean) / (sd * math.sqrt(2.0))))

    every = dict(base)
    every.update(family)
    for label, scale in (("lighter_10pc", 0.9), ("half_mass", 0.5)):
        for case in GAIN_CASES:
            birth, later = [], []
            now, new = every[case]["mass"], do(case, scale)["mass"]
            out["limit_%s_%s" % (label, case)] = round(new, 3)
            for pop, (mean, sd) in POPULATIONS.items():
                share = share_above(new, mean, sd) - share_above(now, mean, sd)
                out["limit_dispersions_above_mean_%s_%s_%s" % (label, case, pop)] = round((new - mean) / sd, 2)
                for cut, (ns, bh) in REMNANTS.items():
                    gain = 100.0 * share * ns / bh
                    out["more_black_holes_percent_%s_%s_%s_%s" % (label, case, pop, cut)] = round(gain, 3)
                    (birth if pop in BIRTH_SAMPLES else later).append(gain)
            out["more_black_holes_percent_%s_%s_birth_samples_min" % (label, case)] = round(min(birth), 3)
            out["more_black_holes_percent_%s_%s_birth_samples_max" % (label, case)] = round(max(birth), 3)
            out["more_black_holes_percent_%s_%s_other_samples_min" % (label, case)] = round(min(later), 3)
            out["more_black_holes_percent_%s_%s_other_samples_max" % (label, case)] = round(max(later), 3)

    # ---- tests of the arithmetic
    out["runs"] = runs
    out["runs_not_usable"] = unusable
    out["self_test_energy_sum_max_dev"] = float("%.1e" % identity)
    out["self_test_pressure_slope_max_dev"] = round(slope, 4)
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
