"""White-box testing, branch testing.

Function: traffic_app.routes.alternative_route
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] start or end is invalid
    [2] there are fewer than two routes

Branches to cover: 1T, 1F, 2T, 2F.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import alternative_route


class AlternativeRouteBranchTest(unittest.TestCase):

    def test_too_few(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # New branches: 1F, 2T
        data = sample(roads=[road("R1", "I1", "I3")])
        # Expected: None
        # Actual: None
        result = alternative_route(data, "I1", "I3")
        self.assertIsNone(result)

    def test_invalid(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "are the same"
        # Actual: ValueError: Start and end are the same.
        with self.assertRaisesRegex(ValueError, "are the same"):
            alternative_route(data, "I2", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_found(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # New branches: 2F
        data = sample(
            roads=[road("R1", distance=3), road("R2", distance=2)],
            traffic=[],
            incidents=[],
        )
        # Expected: {"roads": ["R1"], "score": 3.0}
        # Actual: {"roads": ["R1"], "score": 3.0}
        result = alternative_route(data, "I1", "I2")
        self.assertEqual(result, {"roads": ["R1"], "score": 3.0})


if __name__ == "__main__":
    unittest.main()
