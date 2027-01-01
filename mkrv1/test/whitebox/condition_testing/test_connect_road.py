"""White-box testing, condition testing.

Function: traffic_app.roads.connect_road
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] road is None
    a=T: test_no_road
    a=F: test_same

Condition 2:
    [a] _intersection_exists(data, start)
    a=T: test_same
    a=F: test_no_start

Condition 3:
    [a] _intersection_exists(data, end)
    a=T: test_same
    a=F: test_no_end

Condition 4:
    [a] start == end
    a=T: test_same
    a=F: test_connected

Condition 5 (in _intersection_exists):
    [a] item["id"] == intersection_id
    a=T: test_same
    a=F: test_same
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import connect_road


class ConnectRoadConditionTest(unittest.TestCase):

    def test_same(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Conditions: 1: a=F; 2: a=T; 3: a=T; 4: a=T; 5: a=F; 5: a=T
        data = sample()
        # Expected: ValueError containing "two different"
        # Actual: ValueError: A road must connect two different intersections.
        with self.assertRaisesRegex(ValueError, "two different"):
            connect_road(data, "R2", "I4", "I4")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_road(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Conditions: 1: a=T
        data = sample()
        # Expected: ValueError containing "Road R8 does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "Road R8 does not exist"):
            connect_road(data, "R8", "I1", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_start(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Conditions: 2: a=F
        data = sample()
        # Expected: ValueError containing "Intersection X does not exist"
        # Actual: ValueError: Intersection X does not exist.
        with self.assertRaisesRegex(
            ValueError, "Intersection X does not exist"
        ):
            connect_road(data, "R2", "X", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_end(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Conditions: 3: a=F
        data = sample()
        # Expected: ValueError containing "Intersection Y does not exist"
        # Actual: ValueError: Intersection Y does not exist.
        with self.assertRaisesRegex(
            ValueError, "Intersection Y does not exist"
        ):
            connect_road(data, "R2", "I1", "Y")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_connected(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Conditions: 4: a=F
        data = sample()
        # Expected: result["start"] is "I4"
        # Actual: result["start"] is "I4"
        result = connect_road(data, "R2", "I4", "I5")
        self.assertEqual(result["start"], "I4")
        self.assertEqual(result["end"], "I5")


if __name__ == "__main__":
    unittest.main()
