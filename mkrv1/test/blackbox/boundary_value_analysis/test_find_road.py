"""Black-box testing, boundary value analysis.

Function: traffic_app.roads.find_road
Tool: unittest, coverage.py

Range: length of the road ID, valid range 1 or more (a = 1, no upper limit).
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import find_road


class FindRoadBoundaryValueAnalysisTest(unittest.TestCase):

    def test_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Boundary value: just below a: 0 characters
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            find_road(data, "")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Boundary value: a itself: 1 character
        data = sample(roads=[road("R")])
        # Expected: result["id"] is "R"
        # Actual: result["id"] is "R"
        result = find_road(data, "R")
        self.assertEqual(result["id"], "R")

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Boundary value: just above a: 2 characters
        data = sample()
        # Expected: result["id"] is "R1"
        # Actual: result["id"] is "R1"
        result = find_road(data, "R1")
        self.assertEqual(result["id"], "R1")

    def test_high_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Boundary value: a long ID: 50 characters
        data = sample(roads=[road("R" * 50)])
        # Expected: result["id"] is "R" * 50
        # Actual: result["id"] is
        #   "RRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRR"
        result = find_road(data, "R" * 50)
        self.assertEqual(result["id"], "R" * 50)


if __name__ == "__main__":
    unittest.main()
