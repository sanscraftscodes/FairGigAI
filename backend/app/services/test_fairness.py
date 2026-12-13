import unittest
from fairness_service import calculate_gini_index, calculate_jain_index, compute_wafr_score


class AllocationTests(unittest.TestCase):
    def test_equal_exposure(self):
        self.assertAlmostEqual(calculate_jain_index([2, 2, 2]), 1)
        self.assertAlmostEqual(calculate_gini_index([2, 2, 2]), 0)

    def test_include_unassigned_workers(self):
        self.assertAlmostEqual(calculate_jain_index([6, 0, 0]), 1 / 3)
        self.assertAlmostEqual(calculate_gini_index([6, 0, 0]), 2 / 3)

    def test_zero_weight_keeps_efficiency(self):
        self.assertAlmostEqual(compute_wafr_score(.8, .6, 1, 0, 0), .74)

    def test_workload_penalty(self):
        self.assertAlmostEqual(compute_wafr_score(.8, .6, 0, 1, .08), .66)


if __name__ == "__main__":
    unittest.main()
