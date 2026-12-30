import unittest
from fractions import Fraction

import aihumanbalance_lab as lab


class TestCensus(unittest.TestCase):
    def test_quant_share(self):
        self.assertEqual(lab.quant_share(), Fraction(69, 79))
        self.assertAlmostEqual(float(lab.quant_share()) * 100, 87.34, places=2)

    def test_nonquant(self):
        self.assertEqual(lab.nonquant_share(), Fraction(10, 79))
        self.assertEqual(lab.quant_share() + lab.nonquant_share(), 1)

    def test_obs_per_record_below_one(self):
        self.assertLess(lab.obs_per_record(), 1)
        self.assertAlmostEqual(float(lab.obs_per_record()), 0.8734, places=4)

    def test_comparative_per_trial(self):
        self.assertEqual(lab.comparative_per_trial(), 2)

    def test_cells_uniform_split(self):
        self.assertEqual(lab.cells(), 8)
        self.assertEqual(lab.trials_per_cell(), 3000)
        self.assertEqual(lab.comparative_per_cell(), 6000)
        self.assertEqual(lab.config_pairs(), 6)

    def test_pass_rate_and_ratio(self):
        self.assertEqual(lab.pass_rate(), Fraction(31, 200))
        self.assertAlmostEqual(float(lab.fail_pass_ratio()), 5.4516, places=4)

    def test_fail_count_if_full_denominator(self):
        # 84.5% của 48.000 nguyên, nhưng abstract không nói mẫu số là 48.000
        self.assertEqual(lab.fail_count_if_denominator(48_000), 40_560)

    def test_se_shrinks_with_n(self):
        self.assertAlmostEqual(lab.se_points(48_000), 0.1652, places=3)
        self.assertGreater(lab.se_points(1_000), lab.se_points(48_000))

    def test_retention_vs_quality(self):
        self.assertEqual(lab.retention_quality_ratio(), Fraction(12, 11))
        self.assertEqual(lab.breakeven_retention_weight(), Fraction(11, 12))
        self.assertEqual(lab.net_score(1), -1)
        self.assertEqual(lab.net_score(Fraction(1, 2)), 5)

    def test_veto_toy(self):
        self.assertAlmostEqual(lab.veto_pass_probability(0.8), 0.32768)
        self.assertAlmostEqual(lab.veto_pass_probability(0.9), 0.59049)
        self.assertAlmostEqual(lab.implied_p_each(), 0.6888, places=3)
        self.assertAlmostEqual(
            lab.veto_pass_probability(lab.implied_p_each()), 0.155, places=9)

    def test_quality_winner_can_fail_veto(self):
        scores = [
            {"quality": 90, "criteria": [True, True, True, True, False]},
            {"quality": 80, "criteria": [True] * 5},
        ]
        best, veto_ok = lab.quality_only_ranking(scores)
        self.assertEqual(best, 0)
        self.assertEqual(veto_ok, [1])


if __name__ == "__main__":
    unittest.main()
