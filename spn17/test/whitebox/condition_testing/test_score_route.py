"""White-box testing, condition testing.

Function: traffic_app.routes.score_route
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] road_ids
    a=T: test_second_missing
    a=F: test_empty

Condition 2:
    [a] road is None
    a=T: test_second_missing
    a=F: test_second_missing

Condition 3:
    [a] previous is not None
    [b] {previous["start"], previous["end"]} & {road["start"], road["end"]}
    a=T b=T: test_two_roads
    a=T b=F: test_no_data_not_joined
    a=F b=T: impossible, there is no previous road, so there are no ends to
        compare
    a=F b=F: impossible, there is no previous road, so there are no ends to
        compare

Condition 4:
    [a] penalty is None
    a=T: test_blocked
    a=F: test_second_missing

Condition 5:
    [a] latest is None
    a=T: test_no_data_not_joined
    a=F: test_second_missing
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.routes import score_route


class ScoreRouteConditionTest(unittest.TestCase):

    def test_second_missing(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Conditions: 1: a=T; 2: a=F; 2: a=T; 4: a=F; 5: a=F
        data = sample()
        # Expected: ValueError containing "R8 does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "R8 does not exist"):
            score_route(data, ["R3", "R8"])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_data_not_joined(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Conditions: 3: a=T b=F; 5: a=T
        data = sample()
        # Expected: ValueError containing "do not connect"
        # Actual: ValueError: Roads R7 and R2 do not connect.
        with self.assertRaisesRegex(ValueError, "do not connect"):
            score_route(data, ["R7", "R2"])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_empty(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Conditions: 1: a=F
        data = sample()
        # Expected: ValueError containing "at least one road"
        # Actual: ValueError: A route needs at least one road.
        with self.assertRaisesRegex(ValueError, "at least one road"):
            score_route(data, ())
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_blocked(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Conditions: 4: a=T
        data = sample(incidents=[incident("N1", "R2", "high")])
        # Expected: ValueError containing "blocked by an incident"
        # Actual: ValueError: Road R2 is blocked by an incident.
        with self.assertRaisesRegex(ValueError, "blocked by an incident"):
            score_route(data, ["R2"])
        # Nothing was changed.
        self.assertEqual(
            data, sample(incidents=[incident("N1", "R2", "high")])
        )

    def test_two_roads(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Conditions: 3: a=T b=T
        data = sample()
        # Expected: 4.55
        # Actual: 4.55
        result = score_route(data, ["R3", "R2"])
        self.assertEqual(result, 4.55)


if __name__ == "__main__":
    unittest.main()
