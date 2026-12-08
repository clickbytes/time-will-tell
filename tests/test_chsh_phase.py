"""The phase model of iteration I-0001: the bound for local rules, the quantum value, the two escapes and the saved table."""

import math
import os
import random
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
import chsh_phase as M  # noqa: E402


def rule_exact(a, b, k, c):
    """E for the local rule A = sign cos(k (phi - a) + c), B = sign cos(k (phi + pi - b) + c), common phase."""
    grid = 6000
    total = 0
    for i in range(grid):
        phi = (i + 0.5) * 2 * math.pi / grid
        total += (1 if math.cos(k * (phi - a) + c) >= 0 else -1) * (1 if math.cos(k * (phi + math.pi - b) + c) >= 0 else -1)
    return total / grid


class LocalRules(unittest.TestCase):
    def test_the_standard_rule_gives_two_in_modulus_at_the_usual_settings(self):
        self.assertAlmostEqual(M.chsh(M.e_common_phase_formula), -2.0, places=12)

    def test_the_formula_equals_the_integral_over_the_phase(self):
        for a, b in [(0, M.PI / 4), (0.3, 2.9), (1.0, 1.0)]:
            self.assertAlmostEqual(M.e_common_phase(a, b, grid=20000), M.e_common_phase_formula(a, b), places=3)

    def test_no_choice_of_settings_takes_the_standard_rule_above_two(self):
        rng = random.Random(1)
        for _ in range(500):
            a, a1, b, b1 = (rng.random() * 2 * math.pi for _ in range(4))
            e = M.e_common_phase_formula
            s = e(a, b) - e(a, b1) + e(a1, b) + e(a1, b1)
            self.assertLessEqual(abs(s), 2 + 1e-9)

    def test_other_local_rules_stay_below_two_too(self):
        rng = random.Random(2)
        for k, c in [(1, 0.0), (1, 0.7), (2, 0.0), (3, 0.4)]:
            for _ in range(6):
                a, a1, b, b1 = (rng.random() * 2 * math.pi for _ in range(4))
                s = (rule_exact(a, b, k, c) - rule_exact(a, b1, k, c) + rule_exact(a1, b, k, c) + rule_exact(a1, b1, k, c))
                self.assertLessEqual(abs(s), 2 + 5e-3, "k=%d c=%.1f" % (k, c))

    def test_independent_phases_give_no_correlation(self):
        self.assertEqual(M.chsh(M.e_independent), 0.0)
        rng = random.Random(3)
        self.assertLess(abs(M.mc_local(rng, 0.0, M.PI / 4, 40000, common=False)), 0.02)


class Quantum(unittest.TestCase):
    def test_the_singlet_correlation_is_minus_the_cosine_of_the_angle(self):
        rng = random.Random(4)
        for _ in range(20):
            a, b = rng.random() * 6, rng.random() * 6
            self.assertAlmostEqual(M.singlet_expectation(a, b), -math.cos(a - b), places=12)

    def test_the_singlet_reaches_two_root_two(self):
        self.assertAlmostEqual(M.chsh(M.singlet_expectation), -2 * math.sqrt(2), places=12)


class Escapes(unittest.TestCase):
    N = 40000

    def s_of(self, f):
        rng = random.Random(M.SEED)
        es = [f(rng, a, b, self.N) for a, b, _ in M.SETTINGS]
        se = math.sqrt(sum((1 - e * e) / self.N for e in es))
        return sum(sign * e for (_, _, sign), e in zip(M.SETTINGS, es)), se

    def test_a_rule_that_sees_the_far_setting_reaches_the_quantum_value(self):
        s, se = self.s_of(M.mc_nonlocal)
        self.assertLess(abs(s + 2 * math.sqrt(2)), 4 * se)
        self.assertGreater(abs(s), 2.5)

    def test_a_phase_that_depends_on_the_settings_reaches_the_quantum_value(self):
        s, se = self.s_of(M.mc_dependent)
        self.assertLess(abs(s + 2 * math.sqrt(2)), 4 * se)

    def test_the_local_rule_with_the_same_samples_does_not(self):
        s, se = self.s_of(lambda r, a, b, n: M.mc_local(r, a, b, n, True))
        self.assertLess(abs(s), 2 + 4 * se)

    def test_the_cost_of_the_second_escape_is_the_same_on_a_finer_grid_and_is_below_one_bit(self):
        coarse, fine = M.mutual_information_bits(8), M.mutual_information_bits(800)
        self.assertAlmostEqual(coarse, fine, places=9)
        self.assertGreater(coarse, 0.0)
        self.assertLess(coarse, 1.0)

    def test_the_density_of_the_second_escape_integrates_to_one(self):
        cells = 800
        for a, b, _ in M.SETTINGS:
            total = sum(M.rho((i + 0.5) * 2 * math.pi / cells, a, b) for i in range(cells)) * 2 * math.pi / cells
            self.assertAlmostEqual(total, 1.0, places=9)


class SavedTable(unittest.TestCase):
    def test_the_table_in_the_repository_is_what_the_script_writes(self):
        with open(M.OUT, encoding="utf-8") as f:
            saved = f.read().replace("\r\n", "\n")
        self.assertEqual(saved, M.table())


if __name__ == "__main__":
    unittest.main()
