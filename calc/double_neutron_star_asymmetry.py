"""Mass differences in two double neutron star systems against a criterion.

r-brown-lee-rho-two-tests: a well measured double neutron star binary whose
stars differ in mass by more than 4%, apart from a small shift from a late
stage of accretion, would put the Brown-Bethe scenario in serious doubt or
falsify it. r-lee-park-brown-binary-mergers: the 4% is on the initial masses
of the two progenitor stars, and the shift is 0.1 to 0.2 solar masses.

The allowed difference used here is 4% of the heavier neutron star plus the
shift. Taking 4% of the neutron star's mass is more generous than the source,
whose own table maps a 4% difference in initial mass to a smaller difference
in neutron star mass. A shift of zero is the bare reading and is shown only
for comparison.

The quoted errors of the two masses are combined in two ways. "independent"
adds them in quadrature. "anticorrelated" adds them linearly, as when the
total mass is known much better than either star's share of it.

The last output is a different comparison: how far the heavier star of each
system lies above the scenario's own upper limit for a neutron star.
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
SHIFTS = {"0": 0.0, "0p1": 0.1, "0p2": 0.2}  # r-lee-park-brown-binary-mergers
SCENARIO_LIMIT = 1.5                          # r-brown-lee-rho-two-tests

if __name__ == "__main__":
    out = {}
    for name, (m1, e1, m2, e2) in SYSTEMS.items():
        diff = m1 - m2
        out["%s_difference" % name] = round(diff, 3)
        out["%s_percent_of_heavier" % name] = round(100.0 * diff / m1, 1)
        for tag, shift in SHIFTS.items():
            excess = diff - CRITERION * m1 - shift
            out["%s_shift_%s_sigma_independent" % (name, tag)] = round(excess / math.hypot(e1, e2), 1)
            out["%s_shift_%s_sigma_anticorrelated" % (name, tag)] = round(excess / (e1 + e2), 1)
        out["%s_heavier_sigma_above_limit" % name] = round((m1 - SCENARIO_LIMIT) / e1, 1)
    print(json.dumps(out, sort_keys=True))
