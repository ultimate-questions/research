"""Mass differences in two double neutron star systems against a 4% criterion.

r-brown-lee-rho-two-tests: a well measured double neutron star binary whose
stars differ in mass by more than 4% would falsify the Brown-Bethe scenario.

The criterion does not say which mass the 4% is taken of. The heavier star is
used here, which gives the largest allowed difference and so is the choice
least favourable to a violation.

The quoted errors of the two masses are combined in two ways. "independent"
adds them in quadrature. "anticorrelated" adds them linearly, as when the
total mass is known much better than either star's share of it.
Prints JSON.
"""
import json
import math

# (heavier mass, its error, lighter mass, its error) in solar masses
SYSTEMS = {
    "j1913": (1.62, 0.03, 1.27, 0.03),      # r-ferdman-asymmetric-binary
    "j0453": (1.559, 0.005, 1.174, 0.004),  # r-martinez-asymmetric-binary
}
CRITERION = 0.04

if __name__ == "__main__":
    out = {}
    for name, (m1, e1, m2, e2) in SYSTEMS.items():
        diff = m1 - m2
        allowed = CRITERION * m1
        out["%s_difference" % name] = round(diff, 3)
        out["%s_percent_of_heavier" % name] = round(100.0 * diff / m1, 1)
        out["%s_percent_of_lighter" % name] = round(100.0 * diff / m2, 1)
        out["%s_excess_sigma_independent" % name] = round((diff - allowed) / math.hypot(e1, e2), 1)
        out["%s_excess_sigma_anticorrelated" % name] = round((diff - allowed) / (e1 + e2), 1)
    print(json.dumps(out, sort_keys=True))
