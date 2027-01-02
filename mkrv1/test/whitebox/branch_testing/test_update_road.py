"""White-box testing, branch testing.

Function: traffic_app.roads.update_road
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] the road does not exist
    [2] changes is not a non-empty dict
    [3] changes has an ID
    [4] changes has an unknown field
    [5] validate_road(updated road) raises

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F, 5T, 5F.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import update_road


class UpdateRoadBranchTest(unittest.TestCase):

    def test_invalid_result(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # New branches: 1F, 2F, 3F, 4F, 5T
        data = sample()
        # Expected: ValueError containing "two different"
        # Actual: ValueError: A road must connect two different intersections.
        with self.assertRaisesRegex(ValueError, "two different"):
            update_road(data, "R2", {"end": "I2"})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_road(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            update_road(data, "R8", {"distance": 2})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_bad_changes(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # New branches: 2T
        data = sample()
        # Expected: ValueError containing "non-empty dictionary"
        # Actual: ValueError: Changes must be a non-empty dictionary.
        with self.assertRaisesRegex(ValueError, "non-empty dictionary"):
            update_road(data, "R2", None)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_has_id(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # New branches: 3T
        data = sample()
        # Expected: ValueError containing "cannot be changed"
        # Actual: ValueError: A road's ID cannot be changed.
        with self.assertRaisesRegex(ValueError, "cannot be changed"):
            update_road(data, "R2", {"id": "R2"})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unknown(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # New branches: 4T
        data = sample()
        # Expected: ValueError containing "Unknown road field: lanes"
        # Actual: ValueError: Unknown road field: lanes.
        with self.assertRaisesRegex(ValueError, "Unknown road field: lanes"):
            update_road(data, "R2", {"lanes": 2})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_updated(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # New branches: 5F
        data = sample()
        # Expected: result["distance"] is 2
        # Actual: result["distance"] is 2
        result = update_road(data, "R2", {"distance": 2})
        self.assertEqual(result["distance"], 2)
        self.assertEqual(data["roads"][1]["distance"], 2)


if __name__ == "__main__":
    unittest.main()
