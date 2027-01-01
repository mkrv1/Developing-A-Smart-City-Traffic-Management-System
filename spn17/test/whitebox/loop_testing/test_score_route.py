"""White-box testing, loop testing.

Function: traffic_app.routes.score_route
Tool: unittest, coverage.py

Loop under test: for road_id in road_ids, n roads.
"""

import unittest

from testing_helpers import sample
from traffic_app.routes import score_route


class ScoreRouteLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Passes through the loop: 0, an empty route is rejected before the
        #   loop
        data = sample()
        # Expected: ValueError containing "at least one road"
        # Actual: ValueError: A route needs at least one road.
        with self.assertRaisesRegex(ValueError, "at least one road"):
            score_route(data, [])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Passes through the loop: 1
        data = sample(traffic=[], incidents=[])
        # Expected: 1.2
        # Actual: 1.2
        result = score_route(data, ["R1"])
        self.assertEqual(result, 1.2)

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Passes through the loop: 2
        data = sample(traffic=[], incidents=[])
        # Expected: 2.0
        # Actual: 2.0
        result = score_route(data, ["R1", "R2"])
        self.assertEqual(result, 2.0)

    def test_passes_stopped_early(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Passes through the loop: m = 2 of n = 3, the second road is unknown
        data = sample(traffic=[], incidents=[])
        # Expected: ValueError containing "R9 does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "R9 does not exist"):
            score_route(data, ["R1", "R9", "R2"])
        # Nothing was changed.
        self.assertEqual(data, sample(traffic=[], incidents=[]))

    def test_passes_all(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Passes through the loop: n = 4
        data = sample(traffic=[], incidents=[])
        # Expected: 6.5
        # Actual: 6.5
        result = score_route(data, ["R1", "R2", "R4", "R6"])
        self.assertEqual(result, 6.5)


if __name__ == "__main__":
    unittest.main()
