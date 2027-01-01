"""White-box testing, loop testing.

Function: traffic_app.roads.add_road
Tool: unittest, coverage.py

Loop under test: inside validate_road, which add_road calls: the search for the
ID in the n stored roads.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import add_road


class AddRoadLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Passes through the loop: 0
        data = sample(roads=[])
        # Expected: len(data["roads"]) is 1
        # Actual: len(data["roads"]) is 1
        add_road(data, "R8", "New Road", "I1", "I4", 1.5)
        self.assertEqual(len(data["roads"]), 1)

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Passes through the loop: 1
        data = sample(roads=[road("R1")])
        # Expected: len(data["roads"]) is 2
        # Actual: len(data["roads"]) is 2
        add_road(data, "R8", "New Road", "I1", "I4", 1.5)
        self.assertEqual(len(data["roads"]), 2)

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Passes through the loop: 2
        data = sample(roads=[road("R1"), road("R2")])
        # Expected: len(data["roads"]) is 3
        # Actual: len(data["roads"]) is 3
        add_road(data, "R8", "New Road", "I1", "I4", 1.5)
        self.assertEqual(len(data["roads"]), 3)

    def test_passes_stopped_early(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Passes through the loop: m = 3 of n = 7, the ID is found
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Road R3 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            add_road(data, "R3", "New Road", "I1", "I4", 1.5)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_all(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Passes through the loop: n = 7
        data = sample()
        # Expected: len(data["roads"]) is 8
        # Actual: len(data["roads"]) is 8
        add_road(data, "R8", "New Road", "I1", "I4", 1.5)
        self.assertEqual(len(data["roads"]), 8)


if __name__ == "__main__":
    unittest.main()
