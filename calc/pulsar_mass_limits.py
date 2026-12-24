"""How far measured neutron star masses lie from three stated upper limits.

Masses in solar masses with the quoted uncertainty, read as one standard error.
Each limit is a level that one paper names for the upper mass of neutron stars.
A measured star is a lower bound on the true upper limit.
Prints JSON.
"""
import json
import math

# j1614: radio timing, as reported in r-romani-2025-mass-bound
# j0740: radio timing, r-psr-j0740-mass
# j0952: optical modelling of the companion, r-romani-2025-mass-bound
# j0952_2022: the earlier measurement of the same star, r-psr-j0952-mass
MASSES = {
    "j1614": (1.937, 0.014),
    "j0740": (2.08, 0.07),
    "j0952": (2.35, 0.11),
    "j0952_2022": (2.35, 0.17),
}

# r-smolin-mass-limit-2006 and r-smolin-2004-conditions,
# r-smolin-mass-limit-2012 and r-brown-lee-rho-two-tests,
# r-lattimer-prakash-two-solar-mass,
# r-smolin-heavy-pulsar-1997
LIMITS = {"1p6": 1.6, "2p0": 2.0, "2p4": 2.4, "2p5": 2.5}

# Lower bounds on the maximum mass that the authors give themselves,
# r-romani-2025-mass-bound: (1 sigma, 3 sigma)
BOUNDS = {"radio_only": (2.0, 1.93), "all_pulsars": (2.27, 2.12)}


def above(z):
    """Share of a normal distribution that lies above the limit."""
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


if __name__ == "__main__":
    out = {}
    for limit_name, limit in LIMITS.items():
        for star, (mass, error) in MASSES.items():
            z = (mass - limit) / error
            out["%s_vs_%s_sigma" % (star, limit_name)] = round(z, 3)
            out["%s_above_%s_normal" % (star, limit_name)] = round(above(z), 4)
        for name, (one_sigma, three_sigma) in BOUNDS.items():
            out["%s_3sigma_bound_minus_%s" % (name, limit_name)] = round(three_sigma - limit, 3)
            out["%s_1sigma_bound_minus_%s" % (name, limit_name)] = round(one_sigma - limit, 3)
    print(json.dumps(out, sort_keys=True))
