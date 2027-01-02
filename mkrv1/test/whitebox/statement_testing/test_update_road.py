"""White-box testing, statement testing.

Function: traffic_app.roads.update_road
Tool: unittest, coverage.py

The function has 16 statements. Together the tests below execute all of them:
16 / 16 = 100% statement coverage.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import update_road


class UpdateRoadStatementTest(unittest.TestCase):

    def test_updated(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Statements: 12 new, 12 of 16 covered so far (75%)
        data = sample()
        # Expected: result["distance"] is 2
        # Actual: result["distance"] is 2
        result = update_road(data, "R2", {"distance": 2})
        self.assertEqual(result["distance"], 2)
        self.assertEqual(data["roads"][1]["distance"], 2)

    def test_no_road(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Statements: 1 new, 13 of 16 covered so far (81%)
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            update_road(data, "R8", {"distance": 2})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_bad_changes(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Statements: 1 new, 14 of 16 covered so far (87%)
        data = sample()
        # Expected: ValueError containing "non-empty dictionary"
        # Actual: ValueError: Changes must be a non-empty dictionary.
        with self.assertRaisesRegex(ValueError, "non-empty dictionary"):
            update_road(data, "R2", None)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_has_id(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Statements: 1 new, 15 of 16 covered so far (93%)
        data = sample()
        # Expected: ValueError containing "cannot be changed"
        # Actual: ValueError: A road's ID cannot be changed.
        with self.assertRaisesRegex(ValueError, "cannot be changed"):
            update_road(data, "R2", {"id": "R2"})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unknown(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Statements: 1 new, 16 of 16 covered so far (100%)
        data = sample()
        # Expected: ValueError containing "Unknown road field: lanes"
        # Actual: ValueError: Unknown road field: lanes.
        with self.assertRaisesRegex(ValueError, "Unknown road field: lanes"):
            update_road(data, "R2", {"lanes": 2})
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
