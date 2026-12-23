"""Numerical cross-checks for the first three research comparisons."""

import math
import unittest

from calc import dhca_overlap, stellar_window, target_design


class ExposureTests(unittest.TestCase):
    def test_all_joint_counts(self):
        # Marginal overlap bounds from inclusion-exclusion. All combinations
        # can coexist here, because the three guessers fit in either group.
        self.assertEqual(set(dhca_overlap.feasible_counts()),
                         {(n, g) for n in (28, 29) for g in range(4)})


class TargetTests(unittest.TestCase):
    @staticmethod
    def tails(n, denominator):
        """Integer numerators of P(X >= k) for p=1/denominator."""
        total = 0
        for k in range(n, -1, -1):
            total += math.comb(n, k) * (denominator - 1) ** (n - k)
            yield total

    def test_smallest_design_by_direct_counts(self):
        # Search every (n, k) up to the proposed solution without the script's
        # recurrence or its optimization over hit thresholds.
        feasible = []
        for n in range(1, 110):
            for k, null, effect in zip(range(n, -1, -1), self.tails(n, 10), self.tails(n, 5)):
                if 20 * null <= 10**n and 10 * effect >= 9 * 5**n:
                    feasible.append((n, k))
        self.assertEqual(feasible, [(109, 17)])
        design = target_design.design()
        self.assertEqual((design["per_site"], design["high_cutoff"]), feasible[0])
        self.assertEqual(design["low_cutoff"], 14)
        self.assertAlmostEqual(design["chance_high"], 0.0432080762)
        self.assertAlmostEqual(design["effect_low"], 0.0352455031)
        for rate in (15, 20, 25):
            p = rate / 100
            tail = math.fsum(math.comb(109, k) * p**k * (1 - p)**(109 - k) for k in range(17, 110))
            self.assertAlmostEqual(design[f"both_high_at_{rate}"], tail**2)


class StellarWindowTests(unittest.TestCase):
    def test_full_trace_by_polygon_area(self):
        points = stellar_window.BOUNDARY
        self.assertEqual(len(points), 165)
        self.assertEqual(points[0][1], -10)
        self.assertEqual(points[-1][1], -10)
        twice_area = sum(x * v - u * y for (x, y), (u, v)
                         in zip(points, points[1:] + points[:1]))
        self.assertAlmostEqual(stellar_window.log_fraction(points, 10), abs(twice_area) / 800)

    def test_clip_and_vertical_edges(self):
        # A vertical jump at the center fills exactly the right half in log space.
        steps = [(-2, -2), (0, -2), (0, 2), (2, 2)]
        self.assertEqual(stellar_window.log_fraction(steps, 1), 0.5)
        self.assertAlmostEqual(stellar_window.linear_fraction(steps, 1), 9 / 9.9)
        # The diagonal through a clipped square bisects it under both measures.
        for measure in (stellar_window.log_fraction, stellar_window.linear_fraction):
            self.assertAlmostEqual(measure([(-2, -2), (2, 2)], 1), 0.5)
            with self.assertRaises(ValueError):
                measure([(1, 0), (0, 1)], 1)

    def test_reciprocal_boundary(self):
        # y = -x makes v = 1/u. The analytic integral is log(u) minus
        # the rectangle below v_min. This exercises the zero exponent.
        expected = (math.log(100) - 0.1 * 9.9) / 9.9**2
        self.assertAlmostEqual(stellar_window.linear_fraction([(-1, 1), (1, -1)], 1), expected)

    def test_trace_by_midpoint_quadrature(self):
        # Integrate narrow rectangles, independently of the closed form.
        points = stellar_window.BOUNDARY
        total = 0
        for (a, ya), (b, yb) in zip(points, points[1:]):
            for i in range(200):
                u0 = 10 ** (a + (b - a) * i / 200)
                u1 = 10 ** (a + (b - a) * (i + 1) / 200)
                v = 10 ** (ya + (yb - ya) * (i + 0.5) / 200)
                total += (u1 - u0) * (v - 1e-10)
        expected = total / (1e10 - 1e-10)**2
        # A default absolute tolerance would accept zero on this scale.
        self.assertTrue(math.isclose(stellar_window.linear_fraction(points, 10), expected, rel_tol=1e-5))
