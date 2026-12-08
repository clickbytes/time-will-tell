"""The statistic of the plan for candidate B, on synthetic data: its null distribution, its false alarms, its recovery
of an injected line, its upper limit, and that a plan file still has the hash that was recorded for it."""

import cmath
import hashlib
import math
import os
import random
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
import line_search as L  # noqa: E402


class Transform(unittest.TestCase):
    def test_the_fft_equals_the_direct_sum(self):
        rng = random.Random(1)
        a = [complex(rng.random(), rng.random()) for _ in range(32)]
        fast = L.fft(a)
        for k in range(32):
            direct = sum(a[i] * cmath.exp(-2j * math.pi * k * i / 32) for i in range(32))
            self.assertAlmostEqual(abs(fast[k] - direct), 0.0, places=9)

    def test_a_length_that_is_not_a_power_of_two_is_refused(self):
        with self.assertRaises(ValueError):
            L.fft([0j] * 12)


class Null(unittest.TestCase):
    def test_the_statistic_is_exponential_with_mean_one_under_the_null(self):
        rng = random.Random(L.SEED)
        t = L.power(L.draw(rng, 2 ** 14))
        m = len(t)
        self.assertLess(abs(sum(t) / m - 1), 4 / math.sqrt(m))
        frac = sum(1 for v in t if v > 3) / m
        self.assertLess(abs(frac - math.exp(-3)), 4 * math.sqrt(math.exp(-3) * (1 - math.exp(-3)) / m))

    def test_the_global_p_and_the_threshold_are_inverses(self):
        for p in (0.05, 0.001):
            self.assertAlmostEqual(L.global_p(L.threshold(p, 8191), 8191), p, places=9)

    def test_the_false_alarm_rate_of_the_global_test_is_its_nominal_one(self):
        rng = random.Random(2)
        n, runs, p = 1024, 300, 0.05
        cut = L.threshold(p, n // 2 - 1)
        alarms = sum(1 for _ in range(runs) if max(L.power(L.draw(rng, n))) > cut)
        self.assertLess(abs(alarms / runs - p), 4 * math.sqrt(p * (1 - p) / runs))

    def test_the_mean_over_a_band_of_bins_has_mean_one_and_variance_one_over_the_width(self):
        rng = random.Random(3)
        t = L.power(L.draw(rng, 2 ** 15))
        b = L.band_statistic(t, 8)
        mean = sum(b) / len(b)
        var = sum((v - mean) ** 2 for v in b) / len(b)
        self.assertLess(abs(mean - 1), 4 * math.sqrt(1 / 8 / len(b)))
        self.assertLess(abs(var - 1 / 8), 0.25 * (1 / 8))


class Signal(unittest.TestCase):
    def test_an_injected_line_is_found_at_its_bin_with_its_amplitude(self):
        # eps = 0.2 at N = 4096 gives E[T] = 42 against a noise maximum of about 8 over 2047 bins; at eps = 0.12
        # (E[T] = 16) a run finds its bin only about nine times in ten, which is the signal to noise and not a defect.
        rng = random.Random(4)
        n, eps, runs, hits, err, mean_t = 4096, 0.2, 40, 0, 0.0, 0.0
        for _ in range(runs):
            j = rng.randrange(50, n // 2 - 50)
            x = L.draw(rng, n, eps=eps, j=j, delta=rng.random() * 6)
            t = L.power(x)
            peak = max(range(len(t)), key=t.__getitem__) + 1
            hits += peak == j
            err += abs(L.amplitude_and_phase(x, j)[0] - eps)
            mean_t += t[j - 1]
        self.assertGreaterEqual(hits / runs, 0.95)
        self.assertLess(err / runs, 0.03)
        self.assertLess(abs(mean_t / runs / (1 + n * eps ** 2 / 4) - 1), 0.15)

    def test_the_phase_is_recovered_within_its_standard_error(self):
        rng = random.Random(5)
        n, bad = 8192, 0
        for _ in range(40):
            delta = rng.random() * 2 * math.pi - math.pi
            x = L.draw(rng, n, eps=0.15, j=300, delta=delta)
            t_obs = L.power(x)[299]
            sigma = 1 / math.sqrt(2 * (t_obs - 1))
            _, got = L.amplitude_and_phase(x, 300)
            diff = abs((got - delta + math.pi) % (2 * math.pi) - math.pi)
            bad += diff > 3 * sigma
        self.assertLessEqual(bad, 2)

    def test_the_upper_limit_has_the_stated_coverage_on_real_draws(self):
        rng = random.Random(6)
        n, t_obs, runs = 2048, 3.0, 300
        eps = L.upper_limit(t_obs, n, rng, draws=4000)
        hit = 0
        for _ in range(runs):
            x = L.draw(rng, n, eps=eps, j=100, delta=rng.random() * 6)
            hit += L.power(x)[99] >= t_obs
        self.assertLess(abs(hit / runs - 0.95), 4 * math.sqrt(0.95 * 0.05 / runs))


class PlanFiles(unittest.TestCase):
    def test_every_plan_still_has_the_hash_recorded_for_it(self):
        folder = os.path.join(ROOT, "analysis", "plans")
        names = [n for n in os.listdir(folder) if n.endswith(".md")]
        self.assertTrue(names, "no plan file")
        for name in names:
            with open(os.path.join(folder, name), "rb") as f:
                digest = hashlib.sha256(f.read().replace(b"\r\n", b"\n")).hexdigest()
            with open(os.path.join(folder, name[:-3] + ".sha256"), encoding="utf-8") as f:
                self.assertEqual(f.read().split()[0], digest, "%s changed after its hash was recorded" % name)


if __name__ == "__main__":
    unittest.main()
