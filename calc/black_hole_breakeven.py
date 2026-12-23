"""What share of its gas a universe without heavy elements must collapse
to make as many black holes as ours.

Our universe: black holes per solar mass of ordinary matter
  = (share of ordinary matter in stars) * (black holes per solar mass of stars).

Two comparison worlds, both with a mass spectrum of collapsed objects that is
flat in the logarithm of mass between M_LOW and M_HIGH:

"metal_free": stars burn but have no heavy elements. Stars between BH_FROM
  and PAIR_FROM and above PAIR_TO leave a black hole. Stars between PAIR_FROM
  and PAIR_TO are disrupted and leave nothing.
"no_nuclei": no nuclear bound states, so no burning. Every object above the
  largest mass that degeneracy pressure can hold becomes a black hole.

For a spectrum flat in log mass, the number of objects between a and b per
unit mass of all objects is ln(b/a) / (M_HIGH - M_LOW).
Prints JSON.
"""
import json
import math

# r-olejak-milky-way-black-holes
MW_BLACK_HOLES = 1.2e8 + 9.3e6
MW_STELLAR_MASS = 0.91e10 + 5.17e10

# r-fukugita-baryons-in-stars
SHARE_IN_STARS = 0.06

# A second route to our universe's count, used as an upper bound.
# r-sicilia-black-hole-density: stellar black holes hold at most about 1%
# of ordinary matter. r-olejak-milky-way-black-holes: average mass about 14.
SHARE_IN_BLACK_HOLES_MAX = 0.01
MEAN_BLACK_HOLE_MASS = 14.0

# r-klessen-primordial-mass-function, appendix: range of the flat spectrum
M_LOW, M_HIGH = 0.08, 500.0

# r-heger-remnants-by-metallicity, note to Table 1 and Section 2:
# lowest initial mass that leaves a black hole (two choices) and the
# range of initial masses disrupted by the pair instability
BH_FROM = {"high": 25.0, "low": 20.0}
PAIR_FROM, PAIR_TO = 140.0, 260.0

# r-smolin-early-stars-test says the largest stable mass is unlikely to fall
# much without nuclei. Two values near the measured neutron star masses.
DEGENERATE_LIMIT = {"2": 2.0, "3": 3.0}

# Other upper ends for the flat spectrum, to show the sensitivity.
OTHER_M_HIGH = {"100": 100.0, "1000": 1000.0}


def per_mass(a, b, m_high):
    if b <= a:
        return 0.0
    return math.log(b / a) / (m_high - M_LOW)


def metal_free(bh_from, m_high):
    return per_mass(bh_from, min(PAIR_FROM, m_high), m_high) + per_mass(PAIR_TO, m_high, m_high)


if __name__ == "__main__":
    out = {}
    ours_per_star_mass = MW_BLACK_HOLES / MW_STELLAR_MASS
    ours = SHARE_IN_STARS * ours_per_star_mass
    out["ours_per_1000_msun_of_stars"] = round(1000.0 * ours_per_star_mass, 3)
    out["ours_msun_of_matter_per_black_hole"] = round(1.0 / ours, 0)
    ours_max = SHARE_IN_BLACK_HOLES_MAX / MEAN_BLACK_HOLE_MASS
    out["ours_upper_route_ratio"] = round(ours_max / ours, 2)
    out["ours_upper_route_msun_of_matter_per_black_hole"] = round(1.0 / ours_max, 0)
    for cut, bh_from in BH_FROM.items():
        g = metal_free(bh_from, M_HIGH)
        out["metal_free_%s_per_1000_msun" % cut] = round(1000.0 * g, 3)
        out["metal_free_%s_ratio_to_ours" % cut] = round(g / ours_per_star_mass, 2)
        out["metal_free_%s_breakeven_share" % cut] = round(ours / g, 4)
        out["metal_free_%s_breakeven_share_upper_route" % cut] = round(ours_max / g, 4)
        for name, m_high in OTHER_M_HIGH.items():
            g2 = metal_free(bh_from, m_high)
            out["metal_free_%s_top%s_breakeven_share" % (cut, name)] = round(ours / g2, 4)
    for name, limit in DEGENERATE_LIMIT.items():
        g = per_mass(limit, M_HIGH, M_HIGH)
        out["no_nuclei_%s_per_1000_msun" % name] = round(1000.0 * g, 3)
        out["no_nuclei_%s_ratio_to_ours" % name] = round(g / ours_per_star_mass, 2)
        out["no_nuclei_%s_breakeven_share" % name] = round(ours / g, 4)
        out["no_nuclei_%s_breakeven_share_upper_route" % name] = round(ours_max / g, 4)
    # If all collapsed objects had one mass, the largest such mass at which a
    # world that collapses the same share of its matter as ours still matches us.
    out["single_mass_breakeven_msun_same_share"] = round(1.0 / ours_per_star_mass, 0)
    out["single_mass_breakeven_msun_all_matter"] = round(1.0 / ours, 0)
    print(json.dumps(out, sort_keys=True))
