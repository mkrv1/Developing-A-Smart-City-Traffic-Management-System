"""Black-box testing, boundary value analysis.

Function: traffic_app.roads.connect_road
Tool: unittest, coverage.py

Range: intersection number, valid range I1 to I5 in the sample data (a = 1, b =
5).
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import connect_road


class ConnectRoadBoundaryValueAnalysisTest(unittest.TestCase):

    def test_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Boundary value: just below a: I0
        data = sample()
        # Expected: ValueError containing "I0 does not exist"
        # Actual: ValueError: Intersection I0 does not exist.
        with self.assertRaisesRegex(ValueError, "I0 does not exist"):
            connect_road(data, "R1", "I0", "I3")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Boundary value: a itself: I1
        data = sample()
        # Expected: result["start"] is "I1"
        # Actual: result["start"] is "I1"
        result = connect_road(data, "R2", "I1", "I3")
        self.assertEqual(result["start"], "I1")

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Boundary value: just above a: I2
        data = sample()
        # Expected: result["start"] is "I2"
        # Actual: result["start"] is "I2"
        result = connect_road(data, "R1", "I2", "I3")
        self.assertEqual(result["start"], "I2")

    def test_middle(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Boundary value: between a and b: I3
        data = sample()
        # Expected: result["start"] is "I3"
        # Actual: result["start"] is "I3"
        result = connect_road(data, "R1", "I3", "I1")
        self.assertEqual(result["start"], "I3")

    def test_just_below_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Boundary value: just below b: I4
        data = sample()
        # Expected: result["start"] is "I4"
        # Actual: result["start"] is "I4"
        result = connect_road(data, "R1", "I4", "I3")
        self.assertEqual(result["start"], "I4")

    def test_at_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Boundary value: b itself: I5
        data = sample()
        # Expected: result["start"] is "I5"
        # Actual: result["start"] is "I5"
        result = connect_road(data, "R1", "I5", "I3")
        self.assertEqual(result["start"], "I5")

    def test_just_above_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Boundary value: just above b: I6
        data = sample()
        # Expected: ValueError containing "I6 does not exist"
        # Actual: ValueError: Intersection I6 does not exist.
        with self.assertRaisesRegex(ValueError, "I6 does not exist"):
            connect_road(data, "R1", "I6", "I3")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_high_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Boundary value: random high value above b: I70
        data = sample()
        # Expected: ValueError containing "I70 does not exist"
        # Actual: ValueError: Intersection I70 does not exist.
        with self.assertRaisesRegex(ValueError, "I70 does not exist"):
            connect_road(data, "R1", "I3", "I70")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
