"""White-box testing, loop testing.

Function: traffic_app.roads.find_road
Tool: unittest, coverage.py

Loop under test: for road in roads, n = 7 roads; it stops when the ID matches.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import find_road


class FindRoadLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Passes through the loop: 0
        data = sample(roads=[])
        # Expected: None
        # Actual: None
        result = find_road(data, "R1")
        self.assertIsNone(result)

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Passes through the loop: 1
        data = sample()
        # Expected: result["id"] is "R1"
        # Actual: result["id"] is "R1"
        result = find_road(data, "R1")
        self.assertEqual(result["id"], "R1")

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Passes through the loop: 2
        data = sample()
        # Expected: result["id"] is "R2"
        # Actual: result["id"] is "R2"
        result = find_road(data, "R2")
        self.assertEqual(result["id"], "R2")

    def test_passes_some(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Passes through the loop: m = 4
        data = sample()
        # Expected: result["id"] is "R4"
        # Actual: result["id"] is "R4"
        result = find_road(data, "R4")
        self.assertEqual(result["id"], "R4")

    def test_passes_all_but_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Passes through the loop: n - 1 = 6
        data = sample()
        # Expected: result["id"] is "R6"
        # Actual: result["id"] is "R6"
        result = find_road(data, "R6")
        self.assertEqual(result["id"], "R6")

    def test_passes_all(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Passes through the loop: n = 7
        data = sample()
        # Expected: result["id"] is "R7"
        # Actual: result["id"] is "R7"
        result = find_road(data, "R7")
        self.assertEqual(result["id"], "R7")

    def test_passes_all_no_match(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Passes through the loop: n = 7, and the loop ends without a match (n
        #   + 1 passes cannot happen)
        data = sample()
        # Expected: None
        # Actual: None
        result = find_road(data, "R9")
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
