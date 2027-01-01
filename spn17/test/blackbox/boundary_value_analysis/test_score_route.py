"""Black-box testing, boundary value analysis.

Function: traffic_app.routes.score_route
Tool: unittest, coverage.py

Range: number of roads in the route, valid range 1 or more (a = 1), and road
distance (0.01 to 100 km).
"""

import unittest

from testing_helpers import record, road, sample
from traffic_app.routes import score_route


class ScoreRouteBoundaryValueAnalysisTest(unittest.TestCase):

    def test_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Boundary value: just below a: 0 roads
        data = sample()
        # Expected: ValueError containing "at least one road"
        # Actual: ValueError: A route needs at least one road.
        with self.assertRaisesRegex(ValueError, "at least one road"):
            score_route(data, [])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Boundary value: a itself: 1 road
        data = sample(roads=[road("R1")], traffic=[], incidents=[])
        # Expected: 1.0
        # Actual: 1.0
        result = score_route(data, ["R1"])
        self.assertEqual(result, 1.0)

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Boundary value: just above a: 2 roads
        data = sample(
            roads=[road("R1"), road("R2", "I2", "I3")],
            traffic=[],
            incidents=[],
        )
        # Expected: 2.0
        # Actual: 2.0
        result = score_route(data, ["R1", "R2"])
        self.assertEqual(result, 2.0)

    def test_middle(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Boundary value: 3 roads
        data = sample(
            roads=[road("R1"), road("R2", "I2", "I3"), road("R3", "I3", "I4")],
            traffic=[],
            incidents=[],
        )
        # Expected: 3.0
        # Actual: 3.0
        result = score_route(data, ["R1", "R2", "R3"])
        self.assertEqual(result, 3.0)

    def test_shortest_road(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Boundary value: smallest distance: 0.01 km
        data = sample(
            roads=[road("R1", distance=0.01)], traffic=[], incidents=[]
        )
        # Expected: 0.01
        # Actual: 0.01
        result = score_route(data, ["R1"])
        self.assertEqual(result, 0.01)

    def test_longest_road(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Boundary value: largest distance: 100 km in high traffic
        data = sample(
            roads=[road("R1", distance=100)],
            traffic=[record("R1", "high")],
            incidents=[],
        )
        # Expected: 200.0
        # Actual: 200.0
        result = score_route(data, ["R1"])
        self.assertEqual(result, 200.0)


if __name__ == "__main__":
    unittest.main()
