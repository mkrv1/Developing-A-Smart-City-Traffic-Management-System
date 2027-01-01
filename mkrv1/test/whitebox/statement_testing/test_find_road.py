"""White-box testing, statement testing.

Function: traffic_app.roads.find_road
Tool: unittest, coverage.py

The function has 6 statements. Together the tests below execute all of them: 6
/ 6 = 100% statement coverage.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import find_road


class FindRoadStatementTest(unittest.TestCase):

    def test_first_matches(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Statements: 4 new, 4 of 6 covered so far (66%)
        data = sample(roads=[road("R1")])
        # Expected: result["id"] is "R1"
        # Actual: result["id"] is "R1"
        result = find_road(data, "R1")
        self.assertEqual(result["id"], "R1")

    def test_invalid_id(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Statements: 1 new, 5 of 6 covered so far (83%)
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            find_road(data, "  ")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_roads(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Statements: 1 new, 6 of 6 covered so far (100%)
        data = sample(roads=[])
        # Expected: None
        # Actual: None
        result = find_road(data, "R1")
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
