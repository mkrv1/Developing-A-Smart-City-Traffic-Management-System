"""White-box testing, branch testing.

Function: traffic_app.routes.score_route
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] road_ids is empty
    [2] road 1 does not exist
    [3] road 1 is blocked
    [4] road 1 has no traffic data
    [5] there is a road 2
    [6] road 2 does not exist
    [7] roads 1 and 2 do not share an intersection

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F, 5T, 5F, 6T, 6F, 7T, 7F.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.routes import score_route


class ScoreRouteBranchTest(unittest.TestCase):

    def test_not_joined(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # New branches: 1F, 2F, 3F, 4F, 5T, 6F, 7T
        data = sample()
        # Expected: ValueError containing "do not connect"
        # Actual: ValueError: Roads R2 and R6 do not connect.
        with self.assertRaisesRegex(ValueError, "do not connect"):
            score_route(data, ["R2", "R6"])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_data(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # New branches: 4T, 5F
        data = sample()
        # Expected: 3.5
        # Actual: 3.5
        result = score_route(data, ["R6"])
        self.assertEqual(result, 3.5)

    def test_empty(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "at least one road"
        # Actual: ValueError: A route needs at least one road.
        with self.assertRaisesRegex(ValueError, "at least one road"):
            score_route(data, ())
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_road(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # New branches: 2T
        data = sample()
        # Expected: ValueError containing "R8 does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "R8 does not exist"):
            score_route(data, ["R8"])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_blocked(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # New branches: 3T
        data = sample(incidents=[incident("N1", "R2", "high")])
        # Expected: ValueError containing "blocked by an incident"
        # Actual: ValueError: Road R2 is blocked by an incident.
        with self.assertRaisesRegex(ValueError, "blocked by an incident"):
            score_route(data, ["R2"])
        # Nothing was changed.
        self.assertEqual(
            data, sample(incidents=[incident("N1", "R2", "high")])
        )

    def test_second_missing(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # New branches: 6T
        data = sample()
        # Expected: ValueError containing "R8 does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "R8 does not exist"):
            score_route(data, ["R3", "R8"])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_two_roads(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # New branches: 7F
        data = sample()
        # Expected: 4.55
        # Actual: 4.55
        result = score_route(data, ["R3", "R2"])
        self.assertEqual(result, 4.55)


if __name__ == "__main__":
    unittest.main()
