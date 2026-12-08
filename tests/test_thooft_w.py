"""The setting-dependent phase distribution of 't Hooft: normalised, reproduces cos 2(a-b), reaches 2 sqrt 2."""
import math
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "analysis"))
import thooft_w as T  # noqa: E402


class W(unittest.TestCase):
    def test_normalised(self):
        self.assertAlmostEqual(T.norm(.3, 1.1), 1.0, places=5)

    def test_correlation_is_cos_2_a_minus_b(self):
        for a, b in ((0, .4), (.3, 1.1), (1.0, .2)):
            self.assertAlmostEqual(T.e(a, b), math.cos(2 * (a - b)), places=3)

    def test_chsh_reaches_tsirelson(self):
        self.assertAlmostEqual(T.chsh(), 2 * math.sqrt(2), places=3)

    def test_a_setting_free_density_does_not(self):
        # the same sign rule with W uniform gives the local value, |S| <= 2: the dependence on a, b is what matters
        n, h = 20000, math.pi / 20000
        def e(a, b):
            return sum(T.sgn(math.cos(2 * ((i + .5) * h - a))) * T.sgn(math.cos(2 * ((i + .5) * h - b))) * h for i in range(n)) / math.pi
        a, a2, b, b2 = 0, math.pi / 4, math.pi / 8, 3 * math.pi / 8
        self.assertLessEqual(abs(e(a, b) - e(a, b2) + e(a2, b) + e(a2, b2)), 2 + 1e-3)


if __name__ == "__main__":
    unittest.main()
