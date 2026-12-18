"""Test the large-expansion approximation in arXiv:gr-qc/0211082v4."""

import json
from fractions import Fraction

# r-ellis-curvature-formulas, Eqs. (1), (10)–(12) in the closed example.
K = 1
R = 100  # Illustrative ratio a_e/a_i, chosen here. No observational input.


def compare(r):
    """Set a_i = 1. Then x = exp(sqrt(2) t_e) and r = sqrt(1 + x)."""
    if r <= 1:
        raise ValueError("The finite-time scale factor must exceed the initial radius")
    x = r**2 - 1
    # Differentiate a(t) before substituting the final time.
    a_dot_squared = Fraction(x**2, 2 * (1 + x))
    exact = K / a_dot_squared
    printed = Fraction(2, r)
    return {
        "from_scale_factor": exact,
        "printed_approximation": printed,
        "leading_term": Fraction(2, r**2),
        "printed_over_exact": printed / exact,
    }


if __name__ == "__main__":
    print(json.dumps({key: float(value) for key, value in compare(R).items()}))
