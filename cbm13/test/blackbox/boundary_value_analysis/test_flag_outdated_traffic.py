"""Black-box testing, boundary value analysis.

Function: traffic_app.traffic.flag_outdated_traffic
Tool: unittest, coverage.py

Range: maximum age in minutes, valid range more than 0 (a = 0); R1 is exactly
30 minutes old.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.traffic import flag_outdated_traffic


class FlagOutdatedTrafficBoundaryValueAnalysisTest(unittest.TestCase):

    def test_low_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Boundary value: random low value less than a: -60
        data = sample(roads=[road("R1")])
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Maximum age must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            flag_outdated_traffic(data, "2026-12-31T10:00:00", -60)
        # Nothing was changed.
        self.assertEqual(data, sample(roads=[road("R1")]))

    def test_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Boundary value: just below a: -0.1
        data = sample(roads=[road("R1")])
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Maximum age must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            flag_outdated_traffic(data, "2026-12-31T10:00:00", -0.1)
        # Nothing was changed.
        self.assertEqual(data, sample(roads=[road("R1")]))

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Boundary value: a itself: 0 (not allowed)
        data = sample(roads=[road("R1")])
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Maximum age must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            flag_outdated_traffic(data, "2026-12-31T10:00:00", 0)
        # Nothing was changed.
        self.assertEqual(data, sample(roads=[road("R1")]))

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Boundary value: just above a: 0.1
        data = sample(roads=[road("R1")])
        # Expected: ["R1"]
        # Actual: ["R1"]
        result = flag_outdated_traffic(data, "2026-12-31T10:00:00", 0.1)
        self.assertEqual(result, ["R1"])

    def test_just_below_age(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Boundary value: just below the record's age: 29.9
        data = sample(roads=[road("R1")])
        # Expected: ["R1"]
        # Actual: ["R1"]
        result = flag_outdated_traffic(data, "2026-12-31T10:00:00", 29.9)
        self.assertEqual(result, ["R1"])

    def test_at_age(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Boundary value: exactly the record's age: 30
        data = sample(roads=[road("R1")])
        # Expected: []
        # Actual: []
        result = flag_outdated_traffic(data, "2026-12-31T10:00:00", 30)
        self.assertEqual(result, [])

    def test_just_above_age(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Boundary value: just above the record's age: 30.1
        data = sample(roads=[road("R1")])
        # Expected: []
        # Actual: []
        result = flag_outdated_traffic(data, "2026-12-31T10:00:00", 30.1)
        self.assertEqual(result, [])

    def test_high_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Boundary value: random high value: 5000
        data = sample(roads=[road("R1")])
        # Expected: []
        # Actual: []
        result = flag_outdated_traffic(data, "2026-12-31T10:00:00", 5000)
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
