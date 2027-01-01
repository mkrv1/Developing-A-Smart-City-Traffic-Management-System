"""Black-box testing, boundary value analysis.

Function: traffic_app.traffic.update_traffic
Tool: unittest, coverage.py

Range: new time, valid range from the latest record on: R1 is at 09:30:00 (a =
09:30:00).
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import update_traffic


class UpdateTrafficBoundaryValueAnalysisTest(unittest.TestCase):

    def test_low_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Boundary value: random low value less than a: 02:00:00
        data = sample()
        # Expected: ValueError containing "older than the latest"
        # Actual: ValueError: The new time is older than the latest record.
        with self.assertRaisesRegex(ValueError, "older than the latest"):
            update_traffic(data, "R1", "low", "2026-12-31T02:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Boundary value: just below a: 09:29:59
        data = sample()
        # Expected: ValueError containing "older than the latest"
        # Actual: ValueError: The new time is older than the latest record.
        with self.assertRaisesRegex(ValueError, "older than the latest"):
            update_traffic(data, "R1", "low", "2026-12-31T09:29:59")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Boundary value: a itself: 09:30:00
        data = sample()
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = update_traffic(data, "R1", "low", "2026-12-31T09:30:00")
        self.assertEqual(result["level"], "low")

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Boundary value: just above a: 09:30:01
        data = sample()
        # Expected: result["updated_at"] is "2026-12-31T09:30:01"
        # Actual: result["updated_at"] is "2026-12-31T09:30:01"
        result = update_traffic(data, "R1", "low", "2026-12-31T09:30:01")
        self.assertEqual(result["updated_at"], "2026-12-31T09:30:01")

    def test_high_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Boundary value: random high value: a year later
        data = sample()
        # Expected: result["updated_at"] is "2027-12-31T09:30:00"
        # Actual: result["updated_at"] is "2027-12-31T09:30:00"
        result = update_traffic(data, "R1", "low", "2027-12-31T09:30:00")
        self.assertEqual(result["updated_at"], "2027-12-31T09:30:00")


if __name__ == "__main__":
    unittest.main()
