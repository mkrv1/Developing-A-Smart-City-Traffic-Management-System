"""White-box testing, statement testing.

Function: traffic_app.routes.build_road_map
Tool: unittest, coverage.py

The function has 10 statements. Together the tests below execute all of them:
10 / 10 = 100% statement coverage.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import build_road_map


class BuildRoadMapStatementTest(unittest.TestCase):

    def test_connected(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Statements: 9 new, 9 of 10 covered so far (90%)
        data = sample(
            intersections=[
                {"id": "I1", "name": "A"},
                {"id": "I2", "name": "B"},
            ],
            roads=[road("R1", "I2", "I1")],
        )
        # Expected: {"I1": [("I2", "R1")], "I2": [("I1", "R1")]}
        # Actual: {"I1": [("I2", "R1")], "I2": [("I1", "R1")]}
        result = build_road_map(data)
        self.assertEqual(result, {"I1": [("I2", "R1")], "I2": [("I1", "R1")]})

    def test_skipped(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Statements: 1 new, 10 of 10 covered so far (100%)
        data = sample(
            intersections=[{"id": "I2", "name": "B"}], roads=[road("R1")]
        )
        # Expected: {"I2": []}
        # Actual: {"I2": []}
        result = build_road_map(data)
        self.assertEqual(result, {"I2": []})


if __name__ == "__main__":
    unittest.main()
