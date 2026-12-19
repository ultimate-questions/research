"""Which energy conditions hold in the closed radiation example of arXiv:gr-qc/0211082v4?"""

import json
from fractions import Fraction

# r-ellis-curvature-formulas, Eq. (10) with K = +1. Units with a_i = 1.
# Write x = exp(sqrt(2) t). Then a^2 = 1 + x and (da/dt)^2 = x^2 / (2 (1 + x)).
K = 1
LAMBDA = Fraction(3, 2)  # The value for which Eq. (10) solves the field equations.
X = 1  # Illustrative time t = 0, where a^2 = 2. Chosen here. No observational input.


def terms(x):
    """Read each term off the scale factor and the closed Friedmann equations."""
    x = Fraction(x)
    if x <= 0:
        raise ValueError("x = exp(sqrt(2) t) is positive at every finite time")
    a2 = 1 + x
    hubble2 = x**2 / (2 * a2**2)
    # Friedmann: H^2 = (8 pi G / 3) rho_r + Lambda / 3 - K / a^2.
    radiation = hubble2 - LAMBDA / 3 + K / a2  # (8 pi G / 3) rho_r
    # Radiation has p = rho / 3 and the constant has rho + p = 0.
    null_sum = 2 * radiation  # 4 pi G (rho + p), all matter together
    # dH/dt from differentiating the scale factor twice.
    hubble_dot = x / a2**2
    # (d2a/dt2) / a = H^2 + dH/dt = -(4 pi G / 3)(rho + 3 p).
    strong_sum = -3 * (hubble2 + hubble_dot)  # 4 pi G (rho + 3 p)
    return {
        "radiation_times_a4": radiation * a2**2,
        "null_sum": null_sum,
        "hubble_dot": hubble_dot,
        "raychaudhuri_gap": hubble_dot - (K / a2 - null_sum),
        "strong_sum": strong_sum,
    }


if __name__ == "__main__":
    out = {key: float(value) for key, value in terms(X).items()}
    # The same signs hold at very early and very late times.
    for label, x in (("early", Fraction(1, 10**6)), ("late", 10**6)):
        t = terms(x)
        out[f"signs_hold_{label}"] = int(t["null_sum"] > 0 and t["hubble_dot"] > 0
                                         and t["strong_sum"] < 0 and t["raychaudhuri_gap"] == 0)
    print(json.dumps(out))
