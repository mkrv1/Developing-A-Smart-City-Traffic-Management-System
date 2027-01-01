"""White-box testing, branch testing.

Function: traffic_app.roads.find_road
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] road_id is not non-empty text
    [2] there is a road 1
    [3] road 1 has this ID
    [4] there is a road 2
    [5] road 2 has this ID

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F, 5T, 5F.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import find_road


class FindRoadBranchTest(unittest.TestCase):

    def test_second_matches(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # New branches: 1F, 2T, 3F, 4T, 5T
        data = sample(roads=[road("R1"), road("R2")])
        # Expected: result["id"] is "R2"
        # Actual: result["id"] is "R2"
        result = find_road(data, "R2")
        self.assertEqual(result["id"], "R2")

    def test_invalid_id(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            find_road(data, "  ")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_roads(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # New branches: 2F
        data = sample(roads=[])
        # Expected: None
        # Actual: None
        result = find_road(data, "R1")
        self.assertIsNone(result)

    def test_first_matches(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # New branches: 3T
        data = sample(roads=[road("R1")])
        # Expected: result["id"] is "R1"
        # Actual: result["id"] is "R1"
        result = find_road(data, "R1")
        self.assertEqual(result["id"], "R1")

    def test_only_road_differs(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # New branches: 4F
        data = sample(roads=[road("R1")])
        # Expected: None
        # Actual: None
        result = find_road(data, "R2")
        self.assertIsNone(result)

    def test_none_of_two(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # New branches: 5F
        data = sample(roads=[road("R1"), road("R2")])
        # Expected: None
        # Actual: None
        result = find_road(data, "R3")
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
