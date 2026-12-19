"""How long is the near-static past if the closed radiation example is slightly detuned?"""

import json
from math import asinh, cosh, log, sinh, sqrt

# r-ellis-curvature-formulas, Eq. (10): K = +1, radiation and Lambda = 3 / (2 a_i^2).
# Units with a_i = 1. The Friedmann equation is a^2 (da/dt)^2 = C - a^2 + a^4 / 2.
# Eq. (10) has C = 1/2 exactly. Take C = (1 + delta) / 2 with delta > 0: more radiation.
DELTAS = (1e-2, 1e-4, 1e-6, 1e-8, 1e-10)  # Illustrative. No observational input.
A_END = 2.0  # Follow each history from a = 0 to twice the static radius.


def closed_form(delta, a_end=A_END):
    """With u = a^2, dt = du / (sqrt(2) sqrt((u - 1)^2 + delta)), integrated exactly."""
    root = sqrt(delta)
    return (asinh((a_end**2 - 1) / root) + asinh(1 / root)) / sqrt(2)


def by_quadrature(delta, a_end=A_END, steps=200000):
    """Check the algebra: Simpson's rule on dt/ds with u - 1 = sqrt(delta) sinh(s).

    The speed comes straight from the Friedmann equation. Only if completing the
    square in closed_form is right does the integrand come out flat.
    """
    root = sqrt(delta)
    lo, hi = asinh(-1 / root), asinh((a_end**2 - 1) / root)
    h = (hi - lo) / steps
    total = 0.0
    for i in range(steps + 1):
        s = lo + i * h
        u = max(1 + root * sinh(s), 1e-300)  # u = a^2
        speed2 = ((1 + delta) / 2 - u + u * u / 2) / u  # (da/dt)^2
        f = root * cosh(s) / (2 * sqrt(u) * sqrt(max(speed2, 1e-300)))  # dt/ds
        total += f * (1 if i in (0, steps) else 4 if i % 2 else 2)
    return total * h / 3


if __name__ == "__main__":
    out = {f"time_delta_1e-{int(round(-log(d, 10)))}": closed_form(d) for d in DELTAS}
    out["gain_per_factor_100"] = closed_form(1e-10) - closed_form(1e-8)
    out["predicted_gain"] = log(100) / sqrt(2)
    out["quadrature_minus_closed_1e-4"] = by_quadrature(1e-4) - closed_form(1e-4)
    out["quadrature_minus_closed_1e-10"] = by_quadrature(1e-10) - closed_form(1e-10)
    print(json.dumps(out))
