"""How many more black holes a lower upper mass limit of neutron stars would give.

Model. Every neutron star whose mass is above the lower limit would be a
black hole instead. The share of neutron stars above the limit is read from a
normal distribution fitted to measured masses. The gain in the number of black
holes from massive stars is then 1 + share * (neutron stars / black holes).
Prints JSON.
"""
import json
import math

# r-ozel-freire-mass-distributions: (mean, dispersion) in solar masses
POPULATIONS = {
    "double": (1.33, 0.09),
    "slow": (1.49, 0.19),
    "recycled": (1.54, 0.23),
}

# r-heger-remnants-by-metallicity, Table 1, solar metallicity:
# percentages of massive single stars that leave (neutron star, black hole)
REMNANTS = {"high": (87.0, 13.0), "low": (75.0, 25.0)}

# r-smolin-heavy-pulsar-1997 and r-brown-lee-rho-two-tests; r-smolin-2004-conditions
LIMITS = {"1p5": 1.5, "1p6": 1.6}


def share_above(limit, mean, sd):
    return 0.5 * (1.0 - math.erf((limit - mean) / (sd * math.sqrt(2.0))))


if __name__ == "__main__":
    out = {}
    for limit_name, limit in LIMITS.items():
        gains = []
        for pop, (mean, sd) in POPULATIONS.items():
            share = share_above(limit, mean, sd)
            out["share_above_%s_%s" % (limit_name, pop)] = round(share, 4)
            for cut, (ns, bh) in REMNANTS.items():
                gain = 1.0 + share * ns / bh
                gains.append(gain)
                out["gain_%s_%s_%s" % (limit_name, pop, cut)] = round(gain, 3)
        out["gain_%s_min" % limit_name] = round(min(gains), 3)
        out["gain_%s_max" % limit_name] = round(max(gains), 3)
    print(json.dumps(out, sort_keys=True))
