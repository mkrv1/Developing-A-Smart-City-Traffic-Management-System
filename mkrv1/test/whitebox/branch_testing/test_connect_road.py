"""White-box testing, branch testing.

Function: traffic_app.roads.connect_road
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] the road does not exist
    [2] start does not exist
    [3] end does not exist
    [4] start == end

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import connect_road


class ConnectRoadBranchTest(unittest.TestCase):

    def test_same(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # New branches: 1F, 2F, 3F, 4T
        data = sample()
        # Expected: ValueError containing "two different"
        # Actual: ValueError: A road must connect two different intersections.
        with self.assertRaisesRegex(ValueError, "two different"):
            connect_road(data, "R2", "I4", "I4")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_road(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "Road R8 does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "Road R8 does not exist"):
            connect_road(data, "R8", "I1", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_start(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # New branches: 2T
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
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # New branches: 3T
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
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # New branches: 4F
        data = sample()
        # Expected: result["start"] is "I4"
        # Actual: result["start"] is "I4"
        result = connect_road(data, "R2", "I4", "I5")
        self.assertEqual(result["start"], "I4")
        self.assertEqual(result["end"], "I5")


if __name__ == "__main__":
    unittest.main()
