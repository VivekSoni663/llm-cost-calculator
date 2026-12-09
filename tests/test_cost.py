import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from cost_calculator import estimate  # noqa: E402


class CostTest(unittest.TestCase):
    def test_basic(self):
        r = estimate(1000, 1000, 500, 3.0, 15.0)
        self.assertAlmostEqual(r["cost_per_request"], 0.0105)
        self.assertAlmostEqual(r["monthly_cost"], 315.0)

    def test_cache_reduces_cost(self):
        base = estimate(1000, 1000, 500, 3.0, 15.0)
        cached = estimate(1000, 1000, 500, 3.0, 15.0, cache_hit_rate=0.5)
        self.assertLess(cached["monthly_cost"], base["monthly_cost"])


if __name__ == "__main__":
    unittest.main()
