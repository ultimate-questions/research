"""How far two measured neutron star masses lie from three stated upper limits.

Masses in solar masses with the quoted uncertainty, read as one standard error.
Each limit is a level that one paper names for the upper mass of neutron stars.
A measured star is a lower bound on the true upper limit.
Prints JSON.
"""
import json
import math

# r-psr-j0740-mass, r-psr-j0952-mass
MASSES = {"j0740": (2.08, 0.07), "j0952": (2.35, 0.17)}

# r-smolin-mass-limit-2006, r-smolin-mass-limit-2012, r-smolin-heavy-pulsar-1997
LIMITS = {"1p6": 1.6, "2p0": 2.0, "2p5": 2.5}


def above(z):
    """Share of a normal distribution that lies above the limit."""
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


if __name__ == "__main__":
    out = {}
    for limit_name, limit in LIMITS.items():
        none_above = 1.0
        for star, (mass, error) in MASSES.items():
            z = (mass - limit) / error
            out["%s_vs_%s_sigma" % (star, limit_name)] = round(z, 3)
            out["%s_above_%s_normal" % (star, limit_name)] = round(above(z), 4)
            none_above *= 1.0 - above(z)
        out["either_above_%s_normal" % limit_name] = round(1.0 - none_above, 4)
    print(json.dumps(out, sort_keys=True))
