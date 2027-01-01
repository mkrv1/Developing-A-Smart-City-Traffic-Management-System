"""White-box testing, loop testing.

Function: traffic_app.roads.connect_road
Tool: unittest, coverage.py

Loop under test: inside _intersection_exists: the search for start in the n = 5
intersections.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import connect_road


class ConnectRoadLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Passes through the loop: 0
        data = sample(intersections=[])
        # Expected: ValueError containing "I1 does not exist"
        # Actual: ValueError: Intersection I1 does not exist.
        with self.assertRaisesRegex(ValueError, "I1 does not exist"):
            connect_road(data, "R1", "I1", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample(intersections=[]))

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Passes through the loop: 1
        data = sample()
        # Expected: result["start"] is "I1"
        # Actual: result["start"] is "I1"
        result = connect_road(data, "R1", "I1", "I3")
        self.assertEqual(result["start"], "I1")

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Passes through the loop: 2
        data = sample()
        # Expected: result["start"] is "I2"
        # Actual: result["start"] is "I2"
        result = connect_road(data, "R1", "I2", "I3")
        self.assertEqual(result["start"], "I2")

    def test_passes_all_but_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Passes through the loop: n - 1 = 4
        data = sample()
        # Expected: result["start"] is "I4"
        # Actual: result["start"] is "I4"
        result = connect_road(data, "R1", "I4", "I3")
        self.assertEqual(result["start"], "I4")

    def test_passes_all(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Passes through the loop: n = 5, found last
        data = sample()
        # Expected: result["start"] is "I5"
        # Actual: result["start"] is "I5"
        result = connect_road(data, "R1", "I5", "I3")
        self.assertEqual(result["start"], "I5")

    def test_passes_all_no_match(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Passes through the loop: n = 5, not found
        data = sample()
        # Expected: ValueError containing "I9 does not exist"
        # Actual: ValueError: Intersection I9 does not exist.
        with self.assertRaisesRegex(ValueError, "I9 does not exist"):
            connect_road(data, "R1", "I9", "I3")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
