"""Black-box testing, equivalence partitioning.

Function: traffic_app.routes.score_route
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Route: empty / one road / several joined / several not joined.
    Road: known / unknown / blocked.
    Traffic: none / low / medium / high.
    Penalty: none / some.
"""

import unittest

from testing_helpers import sample
from traffic_app.routes import score_route


class ScoreRouteEquivalencePartitioningTest(unittest.TestCase):

    def test_low_traffic(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Class: valid, one road, low, no penalty: 2.0 x 1.0
        data = sample()
        # Expected: 2.0
        # Actual: 2.0
        result = score_route(data, ["R5"])
        self.assertEqual(result, 2.0)

    def test_medium_and_penalty(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Class: valid, one road, medium, medium incident: 1.2 x 1.5 + 1.0
        data = sample()
        # Expected: 2.8
        # Actual: 2.8
        result = score_route(data, ["R1"])
        self.assertEqual(result, 2.8)

    def test_no_data(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Class: valid, one road, no traffic data: 6.5 x 1.0
        data = sample()
        # Expected: 6.5
        # Actual: 6.5
        result = score_route(data, ["R7"])
        self.assertEqual(result, 6.5)

    def test_high_traffic(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Class: valid, one road, high: 1.5 x 2.0
        data = sample(incidents=[])
        # Expected: 3.0
        # Actual: 3.0
        result = score_route(data, ["R4"])
        self.assertEqual(result, 3.0)

    def test_several(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Class: valid, several joined: 2.8 + 0.8
        data = sample()
        # Expected: 3.6
        # Actual: 3.6
        result = score_route(data, ["R1", "R2"])
        self.assertEqual(result, 3.6)

    def test_not_joined(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Class: invalid, several not joined
        data = sample()
        # Expected: ValueError containing "R1 and R6 do not connect"
        # Actual: ValueError: Roads R1 and R6 do not connect.
        with self.assertRaisesRegex(ValueError, "R1 and R6 do not connect"):
            score_route(data, ["R1", "R6"])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_empty(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Class: invalid, empty route
        data = sample()
        # Expected: ValueError containing "at least one road"
        # Actual: ValueError: A route needs at least one road.
        with self.assertRaisesRegex(ValueError, "at least one road"):
            score_route(data, [])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unknown_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Class: invalid, road unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            score_route(data, ["R9"])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_blocked_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Class: invalid, road blocked
        data = sample()
        # Expected: ValueError containing "blocked by an incident"
        # Actual: ValueError: Road R4 is blocked by an incident.
        with self.assertRaisesRegex(ValueError, "blocked by an incident"):
            score_route(data, ["R4"])
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
