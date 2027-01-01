"""White-box testing, condition testing.

Function: traffic_app.roads.find_road
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] _is_text(road_id)
    a=T: test_second_matches
    a=F: test_invalid_id

Condition 2:
    [a] road["id"] == road_id
    a=T: test_second_matches
    a=F: test_second_matches
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import find_road


class FindRoadConditionTest(unittest.TestCase):

    def test_second_matches(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Conditions: 1: a=T; 2: a=F; 2: a=T
        data = sample(roads=[road("R1"), road("R2")])
        # Expected: result["id"] is "R2"
        # Actual: result["id"] is "R2"
        result = find_road(data, "R2")
        self.assertEqual(result["id"], "R2")

    def test_invalid_id(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Conditions: 1: a=F
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            find_road(data, "  ")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
