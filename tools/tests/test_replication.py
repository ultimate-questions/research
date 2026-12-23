"""Independent controls for the second pass through the three investigations."""

import math
from pathlib import Path
import runpy
import unittest

from calc import ellis_curvature, stellar_window, target_benchmark, target_design


class CurvatureTests(unittest.TestCase):
    def test_from_time_derivative(self):
        # Differentiate Eq. (10) numerically, including non-unit initial radii.
        for radius in (0.25, 3):
            def scale(t):
                return radius * math.sqrt(1 + math.exp(math.sqrt(2) * t / radius))

            for ratio in (2, 10, 100):
                t = radius * math.log(ratio**2 - 1) / math.sqrt(2)
                dt = radius * 1e-5
                rate = (scale(t + dt) - scale(t - dt)) / (2 * dt)
                actual = ellis_curvature.compare(ratio)
                self.assertTrue(math.isclose(actual["from_scale_factor"], 1 / rate**2,
                                             rel_tol=1e-8))
                self.assertAlmostEqual(float(actual["printed_approximation"]),
                                       2 * math.exp(-math.log(scale(t) / radius)))

    def test_large_expansion(self):
        values = ellis_curvature.compare(10**6)
        self.assertTrue(math.isclose(values["leading_term"], values["from_scale_factor"],
                                     rel_tol=1e-10))
        self.assertGreater(values["printed_over_exact"], 999999)
        with self.assertRaises(ValueError):
            ellis_curvature.compare(1)


class TargetReplicationTests(unittest.TestCase):
    def test_benchmark_boundary(self):
        # Use the original study design's recurrence instead of integer counts.
        n = target_design.design()["per_site"]
        cumulative = list(target_design.cdf(n, target_design.EFFECT))
        k = target_benchmark.results()["benchmark_cutoff"]
        self.assertEqual(n, target_benchmark.N)
        self.assertEqual(k, 30)
        self.assertGreater(1 - cumulative[k - 2], target_design.SIZE)
        self.assertLessEqual(1 - cumulative[k - 1], target_design.SIZE)
        self.assertEqual(target_benchmark.cutoff(1, target_design.CHANCE), 2)

    def test_switching_the_null_changes_the_design(self):
        # The packet also tested the weaker rule that only guards against
        # two guessing sites. This can fail with just one guessing site.
        rows = target_benchmark.results()["sensitivity"]
        for rate, strong, weak in (("0.15", (466, 58), (258, 30)),
                                   ("0.2", (135, 20), (75, 10)),
                                   ("0.25", (69, 12), (39, 6))):
            row = rows[rate]
            self.assertEqual((row["per_site"], row["cutoff"]), strong)
            self.assertEqual((row["joint_null_only_per_site"],
                              row["joint_null_only_cutoff"]), weak)
            chance = row["joint_null_only_single_site_size"]
            self.assertGreater(chance, 0.05)
            self.assertLessEqual(chance**2, 0.05)

    def test_joint_minimum(self):
        # Test every attainable cutoff at every equal sample size through 135.
        feasible = []
        for n in range(1, 136):
            chance = target_design.cdf(n, target_design.CHANCE)
            effect = target_design.cdf(n, target_design.EFFECT)
            for k, (a, b) in enumerate(zip(chance, effect), start=1):
                if 1 - a <= target_design.SIZE and (1 - b)**2 >= target_design.POWER:
                    feasible.append((n, k, (1 - b)**2))
        self.assertEqual([(n, k) for n, k, _ in feasible], [(135, 20)])
        self.assertEqual(target_benchmark.joint_design(), feasible[0])
        result = target_benchmark.results()
        self.assertAlmostEqual(result["joint_power_original"], 0.81166216)
        self.assertAlmostEqual(result["one_at_chance_bound"], 0.04320808)
        self.assertAlmostEqual(result["both_at_chance"], 0.00186694)


class StellarReplicationTests(unittest.TestCase):
    def test_both_integrators_on_both_traces(self):
        packet = Path(__file__).resolve().parents[2] / "docs/replications/20261217-ea1f98/C"
        reviewer = runpy.run_path(str(packet / "measure.py"))
        reviewer["known_shapes"]()
        original = stellar_window.BOUNDARY
        fresh = reviewer["read_points"]()
        self.assertEqual((len(original), len(fresh)), (165, 174))
        for width, ratios, expected in ((10, False, 0.195915689795),
                                        (5, False, 0.382260803031),
                                        (10, True, 2.37777137309e-14)):
            integrate = stellar_window.linear_fraction if ratios else stellar_window.log_fraction
            for trace in (original, fresh):
                with self.subTest(points=len(trace), width=width, ratios=ratios):
                    measured = reviewer["fraction"](trace, -width, width, ratios)
                    self.assertTrue(math.isclose(integrate(trace, width), measured,
                                                 rel_tol=1e-12, abs_tol=0))
            self.assertTrue(math.isclose(integrate(fresh, width), expected,
                                         rel_tol=1e-11, abs_tol=0))
            # Compare the published precision separately from same-input arithmetic.
            self.assertEqual(format(integrate(original, width), ".3g"),
                             format(integrate(fresh, width), ".3g"))
