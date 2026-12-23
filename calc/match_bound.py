"""A source decision with a worst-case guarantee using rounded moments alone."""
import json
from fractions import Fraction as F

# Raw percentages converted to fractions. The spread is across people.
H, SD_H = F("0.7953"), F("0.0865")  # r-park-retest-spread
M, SD_M = F("0.6944"), F("0.0681")  # r-park-interview-spread
HALF_UNIT = F("0.00005")  # half a rounding unit for both records
N = 150  # r-park-items, used only to check all possible count scores


def certificate():
    # Shrink the gap and inflate both SDs to allow for rounding.
    h, m = H - HALF_UNIT, M + HALF_UNIT
    a, b = SD_H + HALF_UNIT, SD_M + HALF_UNIT
    gap, spread = h - m, a + b
    assert gap > 0 and a > 0 and b > 0
    u, v = h + a * spread / gap, m - b * spread / gap
    assert u >= H + HALF_UNIT and v <= M - HALF_UNIT
    left, right = spread / (a * (u - v)**2), spread / (b * (u - v)**2)
    # At any score x the two quadratic error allowances sum to at least 1.
    assert left * right * (u - v)**2 == left + right
    for k in range(N + 1):
        x = F(k, N)
        retest_weight = max(0, 1 - left * max(0, u - x)**2)
        assert 0 <= retest_weight <= 1
        assert 1 - retest_weight <= left * (x - u)**2
        assert retest_weight <= right * (x - v)**2
    error_h = left * (a**2 + (h - u)**2)
    error_m = right * (b**2 + (m - v)**2)
    guaranteed = 1 - (error_h + error_m) / 2
    assert guaranteed == (1 + gap**2 / (gap**2 + spread**2)) / 2
    return dict(balanced_floor=float(guaranteed), u=float(u), v=float(v),
                left=float(left), right=float(right))


if __name__ == "__main__":
    print(json.dumps(certificate(), sort_keys=True))
