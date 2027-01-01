"""White-box testing, branch testing.

Function: traffic_app.routes.best_route
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] start or end is invalid
    [2] there is no route

Branches to cover: 1T, 1F, 2T, 2F.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import best_route


class BestRouteBranchTest(unittest.TestCase):

    def test_no_route(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # New branches: 1F, 2T
        data = sample(roads=[])
        # Expected: None
        # Actual: None
        result = best_route(data, "I1", "I2")
        self.assertIsNone(result)

    def test_invalid(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "Unknown intersection"
        # Actual: ValueError: Unknown intersection: X.
        with self.assertRaisesRegex(ValueError, "Unknown intersection"):
            best_route(data, "X", "I1")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_found(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # New branches: 2F
        data = sample(roads=[road("R1")], traffic=[], incidents=[])
        # Expected: {"roads": ["R1"], "score": 1.0}
        # Actual: {"roads": ["R1"], "score": 1.0}
        result = best_route(data, "I1", "I2")
        self.assertEqual(result, {"roads": ["R1"], "score": 1.0})


if __name__ == "__main__":
    unittest.main()
