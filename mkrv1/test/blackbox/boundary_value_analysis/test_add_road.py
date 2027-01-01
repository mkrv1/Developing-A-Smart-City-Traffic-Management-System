"""Black-box testing, boundary value analysis.

Function: traffic_app.roads.add_road
Tool: unittest, coverage.py

Range: distance in km, valid range 0 < distance <= 100 (a = 0, b = 100).
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import add_road


class AddRoadBoundaryValueAnalysisTest(unittest.TestCase):

    def test_low_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Boundary value: random low value less than a: -37.5
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            add_road(data, "R8", "New Road", "I1", "I4", -37.5)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Boundary value: just below a: -0.01
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            add_road(data, "R8", "New Road", "I1", "I4", -0.01)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Boundary value: a itself: 0 (not allowed)
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            add_road(data, "R8", "New Road", "I1", "I4", 0)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Boundary value: just above a: 0.01
        data = sample()
        # Expected: result["distance"] is 0.01
        # Actual: result["distance"] is 0.01
        result = add_road(data, "R8", "New Road", "I1", "I4", 0.01)
        self.assertEqual(result["distance"], 0.01)

    def test_middle(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Boundary value: random value between a and b: 42.7
        data = sample()
        # Expected: result["distance"] is 42.7
        # Actual: result["distance"] is 42.7
        result = add_road(data, "R8", "New Road", "I1", "I4", 42.7)
        self.assertEqual(result["distance"], 42.7)

    def test_just_below_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Boundary value: just below b: 99.99
        data = sample()
        # Expected: result["distance"] is 99.99
        # Actual: result["distance"] is 99.99
        result = add_road(data, "R8", "New Road", "I1", "I4", 99.99)
        self.assertEqual(result["distance"], 99.99)

    def test_at_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Boundary value: b itself: 100 (allowed)
        data = sample()
        # Expected: result["distance"] is 100
        # Actual: result["distance"] is 100
        result = add_road(data, "R8", "New Road", "I1", "I4", 100)
        self.assertEqual(result["distance"], 100)

    def test_just_above_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Boundary value: just above b: 100.01
        data = sample()
        # Expected: ValueError containing "at most 100"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "at most 100"):
            add_road(data, "R8", "New Road", "I1", "I4", 100.01)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_high_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Boundary value: random high value above b: 640
        data = sample()
        # Expected: ValueError containing "at most 100"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "at most 100"):
            add_road(data, "R8", "New Road", "I1", "I4", 640)
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
