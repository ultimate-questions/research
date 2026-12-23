"""What share of its gas a universe without heavy elements must form into
objects to make as many black holes as ours.

Everything is counted per solar mass formed into objects, not per solar mass
still in them, because stars shed mass.

Our universe, black holes per solar mass of ordinary matter, by three routes:
  "galaxy"    (share of ordinary matter ever formed into stars)
              * (black holes per solar mass formed, from a model of the Milky Way)
  "inventory" (mass density in stellar black holes / mass per black hole)
              / (mass density of ordinary matter), from one cosmic inventory
  "upper"     an upper bound from another model's mass density in black holes

Comparison populations. Two fates:
  "first_stars"  stars that burn and start with no heavy elements, as the
      first generation in our universe did. Stars between BH_FROM and
      PAIR_FROM and above PAIR_TO leave a black hole. Stars between PAIR_FROM
      and PAIR_TO are disrupted and leave nothing.
  "no_nuclei"  no nuclear bound states, so no burning. Every object above the
      largest mass that degeneracy pressure can hold becomes a black hole.
Two shapes of mass spectrum:
  flat in the logarithm of mass between M_LOW and an upper end
  a power law of slope SALPETER between SALPETER_LOW and SALPETER_HIGH
Prints JSON.
"""
import json
import math

# r-olejak-milky-way-black-holes. The counts cover disk, bulge and halo, so
# the mass does too (halo from Section 2.5.3 of the source, in the body of the
# record). The model forms these masses in stars over its history, so the
# count is per solar mass formed.
MW_BLACK_HOLES = 1.2e8 + 9.3e6
MW_MASS_FORMED = 0.91e10 + 5.17e10 + 0.2e10

# r-fukugita-baryons-in-stars: share of ordinary matter now in stars
SHARE_IN_STARS = 0.06
# r-fukugita-black-hole-inventory
FORMED_OVER_PRESENT = 1.616          # gas consumed per unit of mass now in stars
OMEGA_BARYONS = 0.045
OMEGA_BLACK_HOLES = 0.00007
INVENTORY_BLACK_HOLE_MASS = 7.5

# Upper bound. r-sicilia-black-hole-density: stellar black holes hold at most
# about 1% of ordinary matter. r-olejak-milky-way-black-holes: average mass 14.
SHARE_IN_BLACK_HOLES_MAX = 0.01
MEAN_BLACK_HOLE_MASS = 14.0

# r-klessen-primordial-mass-function, appendix: range of the flat spectrum
M_LOW, M_HIGH = 0.08, 500.0
# Other upper ends for the flat spectrum, to show the sensitivity.
OTHER_M_HIGH = {"top100": 100.0, "top1000": 1000.0}
# A spectrum shaped like the present-day one, to show the sensitivity. The
# slope is the one r-lee-park-brown-binary-mergers uses. The range is a choice.
SALPETER, SALPETER_LOW, SALPETER_HIGH = 2.35, 0.1, 100.0

# r-heger-remnants-by-metallicity, note to Table 1 and Section 2:
# lowest initial mass that leaves a black hole (two choices) and the
# range of initial masses disrupted by the pair instability
BH_FROM = {"high": 25.0, "low": 20.0}
PAIR_FROM, PAIR_TO = 140.0, 260.0

# r-smolin-early-stars-test says the largest stable mass is unlikely to fall
# much without nuclei. Two values near measured neutron star masses and a
# higher one to show the sensitivity.
DEGENERATE_LIMIT = {"2": 2.0, "3": 3.0, "6": 6.0}

# r-gurian-worked-examples: stellar mass and halo mass, in solar masses, and
# the halo-scale efficiency the source tabulates for each case.
MODEL_EXAMPLES = {
    "hd_cooling": (59.0, 1.0e5, 0.013),
    "h2_fiducial": (480.0, 5.0e5, 0.022),
    "h2_fast_rotation": (370.0, 5.0e5, 0.017),
    "h2_turbulent": (1200.0, 5.0e5, 0.055),
    "h2_delayed": (490.0, 5.0e6, 2.2e-3),
    "h_cooling": (6.5e5, 1.0e7, 1.5),
}
# Same record: baryon mass of the 1e7 halo given as 1.5e6.
MODEL_BARYON_FRACTION = 1.5e6 / 1.0e7
# r-gurian-metal-free-efficiency: range of the tabulated efficiency.
MODEL_RANGE = (0.001, 0.5)


def flat(a, b, m_high):
    """Objects between a and b per solar mass formed, flat spectrum."""
    b = min(b, m_high)
    if b <= a:
        return 0.0
    return math.log(b / a) / (m_high - M_LOW)


def power(a, b):
    """Objects between a and b per solar mass formed, power-law spectrum."""
    b = min(b, SALPETER_HIGH)
    if b <= a:
        return 0.0
    k = SALPETER - 1.0
    number = (a ** -k - b ** -k) / k
    mass = (SALPETER_LOW ** -(k - 1.0) - SALPETER_HIGH ** -(k - 1.0)) / (k - 1.0)
    return number / mass


def first_stars(bh_from, spectrum):
    if spectrum == "salpeter":
        return power(bh_from, PAIR_FROM) + power(PAIR_TO, float("inf"))
    return flat(bh_from, PAIR_FROM, spectrum) + flat(PAIR_TO, spectrum, spectrum)


def no_nuclei(limit, spectrum):
    if spectrum == "salpeter":
        return power(limit, float("inf"))
    return flat(limit, spectrum, spectrum)


if __name__ == "__main__":
    out = {}
    share_formed = SHARE_IN_STARS * FORMED_OVER_PRESENT
    per_formed = MW_BLACK_HOLES / MW_MASS_FORMED
    ours = {
        "galaxy": share_formed * per_formed,
        "inventory": OMEGA_BLACK_HOLES / INVENTORY_BLACK_HOLE_MASS / OMEGA_BARYONS,
        "upper": SHARE_IN_BLACK_HOLES_MAX / MEAN_BLACK_HOLE_MASS,
    }
    out["ours_share_formed"] = round(share_formed, 4)
    out["ours_galaxy_per_1000_msun_formed"] = round(1000.0 * per_formed, 3)
    for route, value in ours.items():
        out["ours_%s_msun_of_matter_per_black_hole" % route] = round(1.0 / value, 0)
        out["ours_%s_per_1000_msun_formed" % route] = round(1000.0 * value / share_formed, 3)
    out["ours_upper_ratio_to_galaxy"] = round(ours["upper"] / ours["galaxy"], 2)

    spectra = {"flat": M_HIGH, "salpeter": "salpeter"}
    spectra.update(OTHER_M_HIGH)
    worlds = {}
    for cut, bh_from in BH_FROM.items():
        worlds["first_stars_%s" % cut] = lambda s, m=bh_from: first_stars(m, s)
    for name, limit in DEGENERATE_LIMIT.items():
        worlds["no_nuclei_%s" % name] = lambda s, m=limit: no_nuclei(m, s)
    ratios = {"first_stars": [], "no_nuclei": []}
    for world, yield_of in worlds.items():
        for spec_name, spec in spectra.items():
            g = yield_of(spec)
            tag = world if spec_name == "flat" else "%s_%s" % (world, spec_name)
            out["%s_per_1000_msun" % tag] = round(1000.0 * g, 3)
            for route in ("galaxy", "upper"):
                ratio = g * share_formed / ours[route]
                suffix = "" if route == "galaxy" else "_upper_route"
                out["%s_ratio_to_ours%s" % (tag, suffix)] = round(ratio, 2)
                out["%s_breakeven_share%s" % (tag, suffix)] = round(ours[route] / g, 4)
                if not world.endswith("_6"):
                    ratios[world.rsplit("_", 1)[0]].append(ratio)
    for world, values in ratios.items():
        out["%s_ratio_min" % world] = round(min(values), 2)
        out["%s_ratio_max" % world] = round(max(values), 2)

    # If all collapsed objects had one mass, the largest such mass at which a
    # world that forms the same share of its matter into objects still matches us.
    out["single_mass_breakeven_msun_same_share"] = round(share_formed / ours["galaxy"], 0)
    out["single_mass_breakeven_msun_all_matter"] = round(1.0 / ours["galaxy"], 0)

    # The model's worked examples as a share of the halo's ordinary matter,
    # and the divisor its tabulated efficiencies imply.
    divisors = []
    for name, (m_star, m_halo, eff) in MODEL_EXAMPLES.items():
        out["model_%s_share" % name] = round(m_star / (MODEL_BARYON_FRACTION * m_halo), 5)
        divisors.append(m_star / (eff * m_halo))
    out["model_implied_divisor_min"] = round(min(divisors), 3)
    out["model_implied_divisor_max"] = round(max(divisors), 3)
    scale = (sum(divisors) / len(divisors)) / MODEL_BARYON_FRACTION
    out["model_range_rescaled_low"] = round(MODEL_RANGE[0] * scale, 5)
    out["model_range_rescaled_high"] = round(MODEL_RANGE[1] * scale, 3)
    print(json.dumps(out, sort_keys=True))
