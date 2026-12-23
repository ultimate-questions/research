"""How many more black holes a lower upper mass limit of neutron stars would give.

Route "masses". Every neutron star whose mass is above the lower limit would
be a black hole instead. The share of neutron stars above the limit is read
from a normal distribution fitted to a sample of measured masses. The gain in
the number of black holes from massive stars is then
1 + share * (neutron stars / black holes).

Route "threshold". A lower limit moves down the lowest initial mass of a star
that leaves a black hole. The share of massive stars between the new and the
old threshold is read from a power-law mass function, and the gain is
1 + that share / (share of massive stars that leave black holes now).
Prints JSON.
"""
import json
import math

# (mean, dispersion) in solar masses
POPULATIONS = {
    "double": (1.33, 0.09),          # r-ozel-freire-mass-distributions
    "slow": (1.49, 0.19),            # r-ozel-freire-mass-distributions
    "recycled": (1.54, 0.23),        # r-ozel-freire-mass-distributions
    "near_birth_2012": (1.28, 0.24),  # r-ozel-2012-birth-masses
    "near_birth_2012_second": (1.24, 0.20),  # r-ozel-2012-second-fit, same class, other mass estimates
}

# r-heger-remnants-by-metallicity, Table 1: percentages of massive single stars
# that leave (neutron star, black hole), for two thresholds and two metallicities
REMNANTS = {"high": (87.0, 13.0), "low": (75.0, 25.0),
            "zero_high": (75.0, 23.0), "zero_low": (66.0, 32.0)}

# r-smolin-heavy-pulsar-1997 and r-brown-lee-rho-two-tests; r-smolin-2004-conditions
LIMITS = {"1p5": 1.5, "1p6": 1.6}

# Route "threshold". r-brown-lee-rho-lowest-limit: with a limit of 1.5, black
# holes form from an initial mass of about 18 solar masses.
# r-heger-remnants-by-metallicity: thresholds of 25 and 20 in the same table,
# and stars below about 9 solar masses do not collapse (Section 3 of the source).
# The slope is the one r-lee-park-brown-binary-mergers uses.
THRESHOLD_LOW = 18.0
THRESHOLD_NOW = {"high": 25.0, "low": 20.0}
MASSIVE_FROM = 9.0
SLOPE = 2.35


def share_above(limit, mean, sd):
    return 0.5 * (1.0 - math.erf((limit - mean) / (sd * math.sqrt(2.0))))


def massive_above(mass):
    return (mass / MASSIVE_FROM) ** -(SLOPE - 1.0)


if __name__ == "__main__":
    out = {}
    for limit_name, limit in LIMITS.items():
        for pop, (mean, sd) in POPULATIONS.items():
            share = share_above(limit, mean, sd)
            out["share_above_%s_%s" % (limit_name, pop)] = round(share, 4)
            gains = []
            for cut, (ns, bh) in REMNANTS.items():
                gain = 1.0 + share * ns / bh
                out["gain_%s_%s_%s" % (limit_name, pop, cut)] = round(gain, 3)
                if not cut.startswith("zero"):
                    gains.append(gain)
            out["gain_%s_%s_min" % (limit_name, pop)] = round(min(gains), 3)
            out["gain_%s_%s_max" % (limit_name, pop)] = round(max(gains), 3)
    gains = []
    for cut, now in THRESHOLD_NOW.items():
        moved = 100.0 * (massive_above(THRESHOLD_LOW) - massive_above(now))
        out["threshold_share_moved_%s" % cut] = round(moved, 2)
        for prefix in ("", "zero_"):
            bh = REMNANTS[prefix + cut][1]
            gain = 1.0 + moved / bh
            out["threshold_gain_%s%s" % (prefix, cut)] = round(gain, 3)
            gains.append(gain)
        out["threshold_implied_share_of_neutron_stars_%s" % cut] = round(moved / REMNANTS[cut][0], 3)
    out["threshold_gain_min"] = round(min(gains), 3)
    out["threshold_gain_max"] = round(max(gains), 3)
    print(json.dumps(out, sort_keys=True))
