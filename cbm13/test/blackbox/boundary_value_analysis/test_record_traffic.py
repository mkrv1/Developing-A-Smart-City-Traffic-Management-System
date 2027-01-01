"""Black-box testing, boundary value analysis.

Function: traffic_app.traffic.record_traffic
Tool: unittest, coverage.py

Range: minute and hour of the time, valid ranges 00-59 and 00-23.
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import record_traffic


class RecordTrafficBoundaryValueAnalysisTest(unittest.TestCase):

    def test_start_of_day(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Boundary value: hour and minute at a: 00:00
        data = sample()
        # Expected: result["updated_at"] is "2026-12-31T00:00:00"
        # Actual: result["updated_at"] is "2026-12-31T00:00:00"
        result = record_traffic(data, "R1", "low", "2026-12-31T00:00:00")
        self.assertEqual(result["updated_at"], "2026-12-31T00:00:00")

    def test_minute_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Boundary value: minute just above a: 01
        data = sample()
        # Expected: result["updated_at"] is "2026-12-31T00:01:00"
        # Actual: result["updated_at"] is "2026-12-31T00:01:00"
        result = record_traffic(data, "R1", "low", "2026-12-31T00:01:00")
        self.assertEqual(result["updated_at"], "2026-12-31T00:01:00")

    def test_middle(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Boundary value: value inside the range: 12:30
        data = sample()
        # Expected: result["updated_at"] is "2026-12-31T12:30:00"
        # Actual: result["updated_at"] is "2026-12-31T12:30:00"
        result = record_traffic(data, "R1", "low", "2026-12-31T12:30:00")
        self.assertEqual(result["updated_at"], "2026-12-31T12:30:00")

    def test_end_of_day(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Boundary value: hour and minute at b: 23:59
        data = sample()
        # Expected: result["updated_at"] is "2026-12-31T23:59:00"
        # Actual: result["updated_at"] is "2026-12-31T23:59:00"
        result = record_traffic(data, "R1", "low", "2026-12-31T23:59:00")
        self.assertEqual(result["updated_at"], "2026-12-31T23:59:00")

    def test_minute_just_above_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Boundary value: minute just above b: 60
        data = sample()
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            record_traffic(data, "R1", "low", "2026-12-31T12:60:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_hour_above_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Boundary value: hour above b: 25
        data = sample()
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            record_traffic(data, "R1", "low", "2026-12-31T25:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_day_above_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Boundary value: day above the end of the month: 32
        data = sample()
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            record_traffic(data, "R1", "low", "2026-12-32T12:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
